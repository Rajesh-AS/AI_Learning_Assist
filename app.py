"""
Main entry point for the AI Learning Assistant Chatbot.
Sets up the Gradio dashboard interface, event bindings, and connects UI state to the Gemini manager.
"""
import os
from pathlib import Path
import gradio as gr
from dotenv import load_dotenv

from chatbot import GeminiChatbotManager
from pdf_handler import extract_text_from_pdf
from utils import CUSTOM_CSS, SUGGESTED_PROMPTS

# Load environments & initialize Gemini manager
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")
chatbot_manager = GeminiChatbotManager()
APP_THEME = gr.themes.Soft(primary_hue="indigo", secondary_hue="blue", neutral_hue="slate")

# Default status of API connection
initial_api_status = (
    "OK: API key loaded from .env. It will be verified when you send a message."
    if chatbot_manager.api_key
    else "Missing API key. Add GEMINI_API_KEY to .env or enter it below."
)

def process_pdf_upload(file):
    """
    Extracts text from the uploaded PDF file and updates the PDF status indicator.
    """
    if file is None:
        return "", "No PDF notes active. Conversing with general AI knowledge."
        
    # file can be a string path or a Gradio file object
    file_path = file.name if hasattr(file, 'name') else file
    
    status_md = "Processing uploaded PDF..."
    yield "", status_md
    
    result = extract_text_from_pdf(file_path)
    if result["success"]:
        success_msg = f"**Loaded PDF successfully!**\n- Pages: {result['pages']}\n- Size: {result['char_count']} characters extracted.\n\n*All questions will now include this PDF as context.*"
        yield result["text"], success_msg
    else:
        error_msg = f"**PDF Load Failed**\n{result['error']}\n\n*Conversing with general AI knowledge instead.*"
        yield "", error_msg

def clear_pdf_context():
    """Resets the PDF context and status."""
    return "", "No PDF notes active. Conversing with general AI knowledge."

def handle_api_key_update(key_value):
    """Validates and updates the Gemini API key dynamically."""
    if not key_value:
        # Fall back to environment variable
        env_key = os.getenv("GEMINI_API_KEY")
        chatbot_manager.set_api_key(env_key)
    else:
        chatbot_manager.set_api_key(key_value)
        
    is_valid = chatbot_manager.validate_api_key()
    if is_valid:
        return "OK: API key updated and verified."
    else:
        return "Invalid API key. Please check the key and try again."

def add_user_message(user_message, history):
    """Appends user query to chat history and clears user text input."""
    user_message = (user_message or "").strip()
    history = history or []
    if not user_message:
        return "", history

    return "", history + [
        {"role": "user", "content": user_message},
        {"role": "assistant", "content": ""},
    ]

def generate_assistant_response(history, level, mode, pdf_text):
    """Streams the assistant response into the last chat message."""
    if not history:
        yield []
        return

    if len(history) < 2 or history[-1].get("role") != "assistant":
        yield history
        return

    user_query = history[-2].get("content", "")
    past_history = history[:-2]  # Exclude the current user/assistant placeholder pair.
    
    # Obtain generator stream
    response_stream = chatbot_manager.generate_response_stream(
        user_message=user_query,
        history=past_history,
        level=level,
        mode=mode,
        pdf_context=pdf_text
    )
    
    for partial_response in response_stream:
        history[-1]["content"] = partial_response
        yield history

def quick_suggestion_trigger(suggestion_text, history):
    """Handles the quick suggestion clicks: sets up the chat state directly."""
    history = history or []
    return history + [
        {"role": "user", "content": suggestion_text},
        {"role": "assistant", "content": ""},
    ]

# Build Gradio Interface
with gr.Blocks(title="AI Learning Assistant") as demo:
    
    # Dynamic States (Session-level storage)
    pdf_text_state = gr.State("")
    
    # 1. Custom Title Header HTML
    gr.HTML(
        """
        <div class="header-container">
            <h1 class="header-title">AI Learning Assistant</h1>
            <p class="header-subtitle">Your personalized interactive tutor for coding, AI/ML, data structures, and tech interviews</p>
        </div>
        """
    )
    
    # 2. Main Dashboard Layout (Sidebar + Chat Area)
    with gr.Row():
        
        # Left Panel (Sidebar for settings, pdf uploads, etc.)
        with gr.Column(scale=1, elem_classes="sidebar-panel"):
            gr.Markdown("### Learning Settings")
            
            level_dropdown = gr.Dropdown(
                label="Difficulty Level",
                choices=["Beginner", "Intermediate", "Interview"],
                value="Intermediate",
                interactive=True,
                info="Adapts complexity of explanations and examples."
            )
            
            mode_dropdown = gr.Dropdown(
                label="Learning Assistant Mode",
                choices=["General Study", "Code Explainer", "Code Debugger", "Mock Interviewer"],
                value="General Study",
                interactive=True,
                info="Switches chatbot behavior and response structure."
            )
            
            gr.Markdown("---")
            gr.Markdown("### Study Notes Context")
            
            pdf_uploader = gr.File(
                label="Upload Notes (PDF)",
                file_types=[".pdf"],
                file_count="single"
            )
            
            pdf_status_md = gr.Markdown(
                "No PDF notes active. Conversing with general AI knowledge.",
                elem_classes="status-success"
            )
            
            clear_pdf_btn = gr.Button("Remove PDF Context", variant="secondary", elem_classes="gr-button-secondary")
            
            gr.Markdown("---")
            gr.Markdown("### API Key Override")
            
            api_key_textbox = gr.Textbox(
                label="Custom Gemini API Key",
                placeholder="Enter Gemini API key...",
                type="password",
                value="",
                info="Overrides default .env API key."
            )
            
            api_status_md = gr.Markdown(
                initial_api_status,
                elem_id="api-status-indicator"
            )
            
            gr.Markdown("---")
            clear_chat_btn = gr.Button("Clear Conversation", variant="danger", elem_classes="gr-button-danger")
            
        # Right Panel (Chat interface and recommendations)
        with gr.Column(scale=3, elem_classes="main-chat-panel"):
            chatbot_ui = gr.Chatbot(
                label="Learning Session",
                height=520,
                buttons=["copy"],
                layout="bubble",
                elem_classes="chatbot",
                placeholder="Ask anything about coding, AI, data structures, interviews, or your uploaded PDF notes."
            )
            
            # Quick Suggestions Row
            gr.Markdown("*Quick topics to discuss:*")
            with gr.Row():
                suggestion_btns = []
                # Split suggestions into columns for better layout grid
                for i in range(0, len(SUGGESTED_PROMPTS), 2):
                    with gr.Column(scale=1):
                        btn1 = gr.Button(SUGGESTED_PROMPTS[i], elem_classes="suggestion-box")
                        suggestion_btns.append(btn1)
                        if i+1 < len(SUGGESTED_PROMPTS):
                            btn2 = gr.Button(SUGGESTED_PROMPTS[i+1], elem_classes="suggestion-box")
                            suggestion_btns.append(btn2)
            
            # Message Input Area
            with gr.Row(elem_id="input-container"):
                user_input_textbox = gr.Textbox(
                    placeholder="Ask me a question, paste code, or type 'help'...",
                    show_label=False,
                    scale=7,
                    container=False
                )
                send_btn = gr.Button("Send", variant="primary", scale=1, elem_classes="gr-button-primary")

    # 3. Footer Branding HTML
    gr.HTML(
        """
        <div class="footer-container">
            <p>AI Learning Assistant | Developed as a Modern Portfolio Showcase</p>
            <p>Powered by <a href="https://ai.google.dev/" target="_blank">Google Gemini API</a> & <a href="https://gradio.app/" target="_blank">Gradio</a></p>
        </div>
        """
    )
    
    # ==================== EVENT BINDINGS ====================
    
    # Submit message event (by hitting enter or clicking send)
    submit_event = gr.on(
        triggers=[user_input_textbox.submit, send_btn.click],
        fn=add_user_message,
        inputs=[user_input_textbox, chatbot_ui],
        outputs=[user_input_textbox, chatbot_ui],
        queue=True
    ).then(
        fn=generate_assistant_response,
        inputs=[chatbot_ui, level_dropdown, mode_dropdown, pdf_text_state],
        outputs=[chatbot_ui]
    )
    
    # Suggestion click events
    for btn in suggestion_btns:
        btn.click(
            fn=quick_suggestion_trigger,
            inputs=[btn, chatbot_ui],
            outputs=[chatbot_ui],
            queue=True
        ).then(
            fn=generate_assistant_response,
            inputs=[chatbot_ui, level_dropdown, mode_dropdown, pdf_text_state],
            outputs=[chatbot_ui]
        )
        
    # PDF File uploads and clear events
    pdf_uploader.change(
        fn=process_pdf_upload,
        inputs=[pdf_uploader],
        outputs=[pdf_text_state, pdf_status_md]
    )
    
    clear_pdf_btn.click(
        fn=clear_pdf_context,
        inputs=[],
        outputs=[pdf_text_state, pdf_status_md]
    ).then(
        fn=lambda: None,
        inputs=[],
        outputs=[pdf_uploader]
    )
    
    # API key change verification
    api_key_textbox.change(
        fn=handle_api_key_update,
        inputs=[api_key_textbox],
        outputs=[api_status_md]
    )
    
    # Clear conversation resets
    clear_chat_btn.click(
        fn=lambda: ([], ""),
        inputs=[],
        outputs=[chatbot_ui, user_input_textbox]
    )

# Expose FastAPI/ASGI app for serverless deployment (Vercel)
app = demo.app

if __name__ == "__main__":
    # Launch server (compatible with local and cloud hosting)
    server_name = os.getenv("GRADIO_SERVER_NAME", "0.0.0.0")
    server_port = int(os.getenv("PORT", 7860))
    demo.launch(
        server_name=server_name,
        server_port=server_port,
        share=False,
        theme=APP_THEME,
        css=CUSTOM_CSS
    )
