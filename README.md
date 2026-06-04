# AI Learning Assistant Chatbot

An AI-powered, interactive learning assistant designed to help students master programming, computer science, artificial intelligence, machine learning, data structures, algorithms, and technical interview preparation. Built using **Python**, **Gradio Blocks**, **Google Gemini API**, and **PyPDF2**.

---

## ðŸ—ï¸ Project Architecture

The diagram below details the data flow, states, and system integration within the application:

```mermaid
graph TD
    User([Student/User]) <--> |1. Enters Message / Clicks Suggestion| UI[Gradio Blocks Web UI]
    User --> |2. Uploads Notes| PDF[PDF File Uploader]
    
    subgraph Local Backend
        PDF --> |Extracts Raw Text| PH[PDF Handler - PyPDF2]
        PH --> |Updates State| ST_PDF[(PDF Context State)]
        
        UI --> |3. Submits Prompt + State| CM[Chatbot Manager - chatbot.py]
        ST_PDF -.-> |Read Context| CM
        
        ST_L[(Learning Level State)] -.-> |Read Level| CM
        ST_M[(Learning Mode State)] -.-> |Read Mode| CM
        
        UI --> |Changes dropdowns| ST_L
        UI --> |Changes dropdowns| ST_M
    end
    
    subgraph Env Configuration
        ENV[.env File / OS Environment] --> |Load API Key| CM
    end
    
    subgraph External Cloud Services
        CM <--> |4. Streams Conversation + Prompts| GEMINI[[Google Gemini API gemini-2.5-flash]]
    end
    
    GEMINI -.-> |5. Returns Tokens| CM
    CM --> |6. Yields Real-time Stream| UI
```

---

## âœ¨ Features

1. **Interactive UI (Dashboard Layout)**:
   - Modern dark dashboard themed with glassmorphism and clean typography.
   - Built-in suggested topic cards that start a chat instantly.
   - Separate sidebar for configuration toggles, keeping the workspace neat.
2. **Dynamic Learning Styles**:
   - **Beginner**: Simplifies responses, uses clear real-world analogies, and avoids complex terminology.
   - **Intermediate**: Covers technical mechanics, basic code examples, and explains operations under the hood.
   - **Interview / Advanced**: Focuses on performance optimization, Big-O complexity analysis, and edge cases.
3. **Dedicated Core Operations**:
   - **General Study**: Standard conversational teaching style with practice questions.
   - **Code Explainer**: Details code line-by-line.
   - **Code Debugger**: Detects syntax/runtime bugs and provides optimized, corrected snippets.
   - **Mock Interviewer**: Acts as a technical interviewer, prompting candidates with coding challenges and assessing code quality.
4. **PDF Context Integration**:
   - Upload slide decks or notes PDF directly to the sidebar.
   - Processes files using PyPDF2, converting notes to a localized context store.
   - The AI uses notes context as the primary source of truth, citing text sections when answering.
5. **Robust Session Memory**:
   - Remembers conversation context naturally.
   - Allows users to switch levels/modes or load PDFs mid-session without wiping conversation logs.
6. **Error & API Management**:
   - Automatically loads API key from `.env`.
   - Allows students to override API keys directly in the sidebar for easy demonstrations.
   - Displays real-time API connection status indicators.

---

## ðŸ› ï¸ Project Structure

```text
AI_Learning_Assistant/
â”‚
â”œâ”€â”€ app.py              # Main dashboard entrypoint containing Gradio Blocks layout & events
â”œâ”€â”€ chatbot.py          # Chatbot logic wrapper for Gemini connection, memory & prompts
â”œâ”€â”€ pdf_handler.py      # Core module for parsing, cleaning and limiting PDF text inputs
â”œâ”€â”€ utils.py            # Custom CSS scripts, level/mode prompt templates & configurations
â”œâ”€â”€ requirements.txt    # Python library dependencies
â”œâ”€â”€ .env                # Local active environment variables (Pre-configured)
â”œâ”€â”€ .env.example        # Environment variable template
â””â”€â”€ README.md           # Project documentation and architecture guide
```

---

## ðŸš€ Installation & Local Setup

### Prerequisites
- **Python 3.12** installed on your system.

### Step-by-Step Setup
1. **Navigate to the Project Directory**
   Ensure you are in the workspace root:
   ```bash
   cd c:\Users\rajesh\OneDrive\Desktop\chatbot
   ```

2. **Create a Virtual Environment (Recommended)**
   ```bash
   python -m venv venv
   ```
   Activate the environment:
   * **Windows (PowerShell)**:
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```
   * **macOS / Linux**:
     ```bash
     source venv/bin/activate
     ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Verify Environment Variables**
   The `.env` file contains your Google Gemini API key and selected model. Ensure it is configured correctly:
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   GEMINI_MODEL=gemini-2.5-flash
   ```

5. **Run the Application**
   ```bash
   python app.py
   ```
   Open your browser and navigate to `http://127.0.0.1:7860` to access the interface.

---

## â˜ï¸ Deployment Guide

### Option 1: Hugging Face Spaces (Quickest & Free)
Hugging Face Spaces natively supports Gradio apps, making it the perfect platform for deploying this portfolio project.

1. **Create Space**:
   - Go to [Hugging Face Spaces](https://huggingface.co/spaces) and click **Create new Space**.
   - Name your space (e.g. `ai-learning-assistant`).
   - Select **Gradio** as the SDK.
   - Choose the **Free CPU Basic** hardware tier.
2. **Upload Files**:
   - Upload the following files to your space repository:
     - `app.py`
     - `chatbot.py`
     - `pdf_handler.py`
     - `utils.py`
     - `requirements.txt`
3. **Configure Environment Secrets**:
   - In your Hugging Face Space, navigate to **Settings** -> **Variables and secrets**.
   - Click **New Secret** and add:
     - **Key**: `GEMINI_API_KEY`
     - **Value**: `[Your Gemini API Key]`
4. **Build and Launch**:
   - Hugging Face will automatically detect `requirements.txt`, install packages, and boot up `app.py`. Your space will be live in a few minutes!

---

### Option 2: Render (Python Web Service)
Render is an excellent option for running the Gradio application as a standard web service.

1. **Push to GitHub**:
   - Create a Git repository containing your application files. Make sure to **exclude the `.env` file** from git by adding it to `.gitignore`.
2. **Deploy on Render**:
   - Go to [Render Dashboard](https://dashboard.render.com/) and click **New** -> **Web Service**.
   - Connect your GitHub repository.
3. **Configure Build Settings**:
   - **Environment**: `Python`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python app.py`
4. **Set Environment Variables**:
   - Under **Environment**, add the following key-value pairs:
     - `GEMINI_API_KEY`: `[Your Gemini API Key]`
     - `PORT`: `10000` (Render will bind Gradio to this port automatically)
5. **Deploy**:
   - Click **Deploy Web Service**. Once Render installs the requirements and binds to the specified port, your application URL will be live.

