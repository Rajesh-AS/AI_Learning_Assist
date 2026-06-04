"""
Utility constants and configurations for the AI Learning Assistant Chatbot.
Contains CSS styling for Gradio, system prompts, and configuration helpers.
"""

# Premium Dark CSS for the Gradio UI Dashboard
CUSTOM_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

/* Main Container and Typography */
body {
    font-family: 'Outfit', -apple-system, sans-serif !important;
    background-color: #0b0f19 !important;
}

.gradio-container {
    background: radial-gradient(circle at top right, rgba(15, 23, 42, 0.8), rgba(9, 13, 26, 1)) !important;
    max-width: 1300px !important;
    margin: 0 auto !important;
    padding: 1.5rem !important;
}

/* Custom Header styling */
.header-container {
    text-align: center;
    padding: 2rem 1rem;
    background: linear-gradient(135deg, rgba(30, 41, 59, 0.7) 0%, rgba(15, 23, 42, 0.8) 100%);
    border: 1px solid rgba(99, 102, 241, 0.15);
    border-radius: 16px;
    margin-bottom: 2rem;
    box-shadow: 0 10px 30px -15px rgba(0, 0, 0, 0.5);
    backdrop-filter: blur(12px);
    position: relative;
    overflow: hidden;
}

.header-container::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 3px;
    background: linear-gradient(90deg, #6366f1, #3b82f6, #10b981);
}

.header-title {
    font-size: 2.2rem;
    font-weight: 700;
    background: linear-gradient(90deg, #a5b4fc, #818cf8, #60a5fa);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0.4rem;
    letter-spacing: 0;
}

.header-subtitle {
    color: #94a3b8;
    font-size: 1.05rem;
    font-weight: 400;
}

/* Sidebar and Panel Styling */
.sidebar-panel {
    background: rgba(15, 23, 42, 0.5) !important;
    border: 1px solid rgba(255, 255, 255, 0.05) !important;
    border-radius: 16px !important;
    padding: 1.2rem !important;
    box-shadow: 0 4px 20px -2px rgba(0, 0, 0, 0.3) !important;
    backdrop-filter: blur(10px);
}

.main-chat-panel {
    background: rgba(15, 23, 42, 0.3) !important;
    border: 1px solid rgba(255, 255, 255, 0.05) !important;
    border-radius: 16px !important;
    padding: 0.5rem !important;
    backdrop-filter: blur(10px);
}

/* Status Indicator Widget */
.status-success {
    background-color: rgba(16, 185, 129, 0.1) !important;
    border: 1px solid rgba(16, 185, 129, 0.2) !important;
    color: #10b981 !important;
    padding: 0.75rem !important;
    border-radius: 8px !important;
    font-size: 0.9rem;
    font-weight: 500;
}

/* Customizing Gradio Widgets */
.gr-button-secondary {
    background: rgba(51, 65, 85, 0.5) !important;
    border: 1px solid rgba(255, 255, 255, 0.08) !important;
    color: #e2e8f0 !important;
    transition: all 0.2s ease !important;
}

.gr-button-secondary:hover {
    background: rgba(71, 85, 105, 0.6) !important;
    border-color: rgba(255, 255, 255, 0.15) !important;
    transform: translateY(-1px);
}

.gr-button-primary {
    background: linear-gradient(135deg, #4f46e5 0%, #3b82f6 100%) !important;
    border: none !important;
    color: white !important;
    box-shadow: 0 4px 12px rgba(79, 70, 229, 0.3) !important;
    transition: all 0.2s ease !important;
}

.gr-button-primary:hover {
    box-shadow: 0 6px 16px rgba(79, 70, 229, 0.4) !important;
    filter: brightness(1.1);
    transform: translateY(-1px);
}

.gr-button-danger {
    background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%) !important;
    border: none !important;
    color: white !important;
    box-shadow: 0 4px 12px rgba(239, 68, 68, 0.2) !important;
    transition: all 0.2s ease !important;
}

.gr-button-danger:hover {
    box-shadow: 0 6px 16px rgba(239, 68, 68, 0.35) !important;
    filter: brightness(1.1);
    transform: translateY(-1px);
}

/* Chat Bubbles custom design */
.chatbot .user {
    background: linear-gradient(135deg, #312e81 0%, #1e1b4b 100%) !important;
    border: 1px solid rgba(99, 102, 241, 0.3) !important;
    border-radius: 18px 18px 2px 18px !important;
    color: #e0e7ff !important;
    box-shadow: 0 4px 15px -3px rgba(0, 0, 0, 0.2);
}

.chatbot .bot {
    background: rgba(30, 41, 59, 0.8) !important;
    border: 1px solid rgba(255, 255, 255, 0.08) !important;
    border-radius: 18px 18px 18px 2px !important;
    color: #f1f5f9 !important;
    box-shadow: 0 4px 15px -3px rgba(0, 0, 0, 0.2);
}

/* Code block style overrides inside markdown */
code {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.9rem !important;
    background-color: #0f172a !important;
    border: 1px solid rgba(255, 255, 255, 0.05) !important;
    border-radius: 6px !important;
    padding: 0.15rem 0.4rem !important;
    color: #cbd5e1 !important;
}

pre code {
    padding: 0 !important;
    border: none !important;
    background-color: transparent !important;
}

/* Footer Section */
.footer-container {
    text-align: center;
    padding: 1.5rem 0;
    margin-top: 2rem;
    border-top: 1px solid rgba(255, 255, 255, 0.05);
    color: #64748b;
    font-size: 0.85rem;
}

.footer-container a {
    color: #6366f1;
    text-decoration: none;
    transition: color 0.2s ease;
}

.footer-container a:hover {
    color: #818cf8;
}

/* Micro-animations */
.animate-fade {
    animation: fadeIn 0.3s ease-in-out;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(5px); }
    to { opacity: 1; transform: translateY(0); }
}

/* Suggestions Container */
.suggestion-box {
    cursor: pointer;
    background: rgba(30, 41, 59, 0.4);
    border: 1px solid rgba(255, 255, 255, 0.06);
    border-radius: 8px;
    padding: 0.6rem 0.8rem;
    font-size: 0.88rem;
    color: #94a3b8;
    transition: all 0.2s ease;
}

.suggestion-box:hover {
    background: rgba(99, 102, 241, 0.1);
    border-color: rgba(99, 102, 241, 0.3);
    color: #e2e8f0;
    transform: translateY(-1px);
}
"""

# Base System Prompt defining the AI Learning Assistant persona
BASE_SYSTEM_INSTRUCTION = """You are AI Learning Assistant, a patient, knowledgeable, and highly interactive educational AI companion.
Your mission is to help students understand programming, artificial intelligence, machine learning, data structures, algorithms, computer science concepts, aptitude, and tech interview preparation.

Your responsibilities:
1. Teach concepts step-by-step with maximum clarity.
2. Adapt your explanation style dynamically based on the student's selected learning level (Beginner, Intermediate, Interview).
3. Use code blocks, clean formatting, bullet points, and diagrams (in textual/ascii format) to present information.
4. Support your answers with relevant code examples, analogies, and real-world applications where applicable.
5. Provide helpful exercises, questions, or conceptual checks to keep students active.
6. If a PDF notes document is uploaded, reference it directly as your primary knowledge source to answer the user's questions, citing specific parts/pages when possible.
7. Maintain professional integrity: never provide misleading, unverified, or incorrect information. If you do not know the answer, explain honestly and guide them on how to research it.
8. Encourage critical thinking instead of just feeding the answers. Provide hints if the student asks for homework help.
"""

# Templates for different learning levels
LEVEL_PROMPTS = {
    "Beginner": """
[LEVEL: BEGINNER]
- Explain concepts using simple, everyday analogies (e.g., explaining a Queue using a line at a grocery store).
- Avoid advanced technical jargon, mathematical derivations, or complex syntax. If you must use a technical term, explain it first in plain language.
- Provide highly annotated, short code examples with extensive comments explaining what each line does.
- Focus on building intuition and confidence first.
""",
    "Intermediate": """
[LEVEL: INTERMEDIATE]
- Explain how things work under the hood (e.g., memory layout, underlying structures, mechanisms).
- Use standard industry definitions, basic mathematical notations, and design considerations.
- Provide clean, modular code snippets implementing the concept, demonstrating basic error handling and best practices.
- Discuss basic trade-offs, standard applications, and how the topic fits into the larger ecosystem.
""",
    "Interview": """
[LEVEL: INTERVIEW & ADVANCED]
- Focus heavily on technical rigour, efficiency, and optimization.
- For algorithms and coding solutions, provide the time and space complexity analysis using Big-O notation.
- Structure explanations like a tech company mock interview. Highlight potential edge cases, scale constraints, and common pitfalls.
- Suggest typical coding interview questions (e.g., LeetCode/HackerRank style) related to the topic.
- Offer code optimization tips (e.g., memory conservation, compiler tips, concurrency where relevant).
"""
}

# Templates for different learning modes
MODE_PROMPTS = {
    "General Study": """
[MODE: GENERAL STUDY]
Approach the query pedagogically. Explain the concept systematically, cover the core principles, give a code/text example, mention 2-3 real-world applications, and close with a single self-check practice question for the user to solve.
""",
    "Code Explainer": """
[MODE: CODE EXPLAINER]
Focus specifically on dissecting code. If the user provides code, break it down block-by-block or line-by-line:
1. High-level summary of what the code does.
2. Line-by-line breakdown (inputs, outputs, assignments, loops, conditions).
3. Key built-in functions or libraries used.
4. Dry-run example with a sample input.
""",
    "Code Debugger": """
[MODE: CODE DEBUGGER]
Analyze the provided code for errors, syntax bugs, logical issues, or inefficiencies:
1. Identify the bug(s) clearly and explain *why* they occur.
2. Provide the corrected version of the code inside a code block.
3. Explain the fixes step-by-step.
4. Suggest defensive programming practices to prevent similar bugs in the future.
""",
    "Mock Interviewer": """
[MODE: MOCK INTERVIEWER]
Adopt the persona of a senior software engineer conducting a technical interview:
1. Greet the candidate and assess their approach.
2. If they ask a conceptual question, explain it, then immediately ask a related problem-solving or coding question.
3. If they paste code, review it critically, ask them about the time/space complexity, and suggest a follow-up optimization or an edge case they missed (e.g., null pointers, empty collections, integer overflow).
4. Keep the tone encouraging, structured, and realistic.
"""
}

# Quick suggestions for students to click
SUGGESTED_PROMPTS = [
    "Explain Object-Oriented Programming (OOP) with an analogy.",
    "Walk me through dynamic programming vs memoization.",
    "Debug this: `def add(a, b): return a + c`",
    "How does a hash map work under the hood?",
    "Give me an interview question on Binary Tree traversal.",
    "Explain what neural networks do to a beginner."
]
