import os
import json
import gradio as gr
from google.generativeai import GenerativeModel
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = GenerativeModel("gemini-2.0-flash")
PROMPTS_DIR = "prompts"

def load_prompt(lang="en", key="prompts.startup_pitch"):
    try:
        with open(f"{PROMPTS_DIR}/{lang}.json", "r", encoding="utf-8") as f:
            data = json.load(f)
            return data.get(key, "Prompt not found")
    except Exception as e:
        return f"Error loading prompt: {str(e)}"

def run_gemini(prompt_text):
    if not prompt_text.strip():
        return "Please provide a prompt"
    
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key or api_key == "your_new_gemini_api_key_here":
        return "Please add your Gemini API key to the .env file"
    
    try:
        response = model.generate_content(
            prompt_text + " Please provide a complete, concise response in 2-3 paragraphs without using asterisks or markdown formatting.",
            generation_config={"max_output_tokens": 500, "temperature": 0.7}
        )
        # Clean up response formatting
        clean_response = response.text.strip()
        clean_response = clean_response.replace('*', '').replace('#', '').replace('**', '')
        return clean_response
    except Exception as e:
        if "API_KEY_INVALID" in str(e) or "expired" in str(e).lower():
            return "API Key Invalid - Get new key from: https://aistudio.google.com/app/apikey"
        return f"AI Error: {str(e)}"

custom_css = """
.gradio-container {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
    background: #1a1a1a !important;
    color: #e0e0e0 !important;
    min-height: 100vh;
}

.main-header {
    text-align: center;
    padding: 2rem 0;
    background: #2d2d2d;
    border-radius: 12px;
    margin-bottom: 2rem;
    border: 1px solid #404040;
}

.demo-section {
    background: #2d2d2d;
    border-radius: 12px;
    padding: 2rem;
    margin: 1rem 0;
    border: 1px solid #404040;
    color: #e0e0e0 !important;
}

.language-badge {
    display: inline-block;
    background: #404040;
    color: #e0e0e0;
    padding: 0.3rem 0.8rem;
    border-radius: 12px;
    font-size: 0.9rem;
    margin: 0.2rem;
    border: 1px solid #555555;
}

.gr-textbox, .gr-dropdown, .gr-button {
    background: #2d2d2d !important;
    border: 1px solid #404040 !important;
    color: #e0e0e0 !important;
}

.gr-button-primary {
    background: #0066cc !important;
    border: none !important;
    color: white !important;
}

.gr-button-primary:hover {
    background: #0052a3 !important;
}

.gr-tab-nav {
    background: #2d2d2d !important;
    border-bottom: 1px solid #404040 !important;
}

.gr-tab-nav button {
    background: transparent !important;
    color: #e0e0e0 !important;
    border: none !important;
}

.gr-tab-nav button.selected {
    background: #404040 !important;
    color: #ffffff !important;
}

label {
    color: #e0e0e0 !important;
}

.gr-markdown {
    color: #e0e0e0 !important;
}

.gr-markdown h1, .gr-markdown h2, .gr-markdown h3, .gr-markdown h4 {
    color: #ffffff !important;
}

.insight-box {
    background: #333333;
    color: #e0e0e0;
    padding: 2rem;
    border-radius: 12px;
    margin: 2rem 0;
    text-align: center;
    border: 1px solid #555555;
}
"""

with gr.Blocks(css=custom_css, title="BolAI - Cultural AI Assistant", theme=gr.themes.Default()) as demo:
    
    # Header
    with gr.Row(elem_classes="main-header"):
        with gr.Column():
            gr.HTML("""
                <div style="text-align: center;">
                    <h1 style="font-size: 3rem; margin: 0; color: #ffffff; font-weight: 700;">
                        BolAI
                    </h1>
                    <p style="font-size: 1.2rem; margin: 0.5rem 0; color: #cccccc;">
                        AI that understands local business culture, not just language
                    </p>
                    <div style="margin-top: 1rem;">
                        <span class="language-badge">Hindi</span>
                        <span class="language-badge">Marathi</span>
                        <span class="language-badge">Tamil</span>
                        <span class="language-badge">Bengali</span>
                        <span class="language-badge">Gujarati</span>
                        <span class="language-badge">Punjabi</span>
                        <span class="language-badge">Bhojpuri</span>
                    </div>
                </div>
            """)
    
    with gr.Tabs():
        
        # Tab 1: Custom Input
        with gr.Tab("Custom Input"):
            gr.Markdown("### Enter your own prompt and compare responses")
            
            user_input = gr.Textbox(
                label="Your Prompt",
                placeholder="Enter any business question or request...",
                lines=3
            )
            
            lang_choice = gr.Dropdown(
                choices=[
                    ("Hindi", "hi"),
                    ("Marathi", "mr"),
                    ("Tamil", "ta"),
                    ("Bengali", "bn"),
                    ("Gujarati", "gu"),
                    ("Punjabi", "pa"),
                    ("Bhojpuri", "bho")
                ],
                value="hi",
                label="Compare English with"
            )
            
            custom_btn = gr.Button("Compare Responses", variant="primary", size="lg")
            
            with gr.Row():
                with gr.Column():
                    gr.HTML("<h4 style='color: #ffffff;'>English Response</h4>")
                    custom_en_output = gr.Textbox(label="AI Response", lines=8, interactive=False)
                
                with gr.Column():
                    gr.HTML("<h4 style='color: #ffffff;'>Cultural Response</h4>")
                    custom_lang_output = gr.Textbox(label="AI Response", lines=8, interactive=False)
            
            def run_custom_comparison(prompt, lang):
                if not prompt.strip():
                    return "Please enter a prompt", "Please enter a prompt"
                
                # Create cultural context for the selected language
                cultural_contexts = {
                    "hi": "Answer in Hindi with Indian business context, mentioning local markets like Mumbai, Delhi, Bangalore.",
                    "mr": "Answer in Marathi with Maharashtra business context, mentioning Pune, Mumbai, local Marathi business culture.",
                    "ta": "Answer in Tamil with Tamil Nadu business context, mentioning Chennai, Coimbatore, local Tamil business practices.",
                    "bn": "Answer in Bengali with Bengal business context, mentioning Kolkata, local Bengali business culture.",
                    "gu": "Answer in Gujarati with Gujarat business context, mentioning Ahmedabad, Surat, Gujarati business community.",
                    "pa": "Answer in Punjabi with Punjab business context, mentioning Chandigarh, Ludhiana, Punjabi business culture.",
                    "bho": "Answer in Bhojpuri with Bihar/UP business context, mentioning Patna, local Bhojpuri business practices."
                }
                
                en_response = run_gemini(prompt)
                cultural_prompt = f"{cultural_contexts.get(lang, '')} {prompt}"
                lang_response = run_gemini(cultural_prompt)
                
                return en_response, lang_response
            
            custom_btn.click(run_custom_comparison, inputs=[user_input, lang_choice], outputs=[custom_en_output, custom_lang_output])
        
        # Tab 2: Live Demo
        with gr.Tab("Pre-built Scenarios"):
            gr.Markdown("### Compare Generic vs Cultural AI Responses")
            
            scenario_selector = gr.Dropdown(
                choices=[
                    ("Startup Pitch", "prompts.startup_pitch"),
                    ("Property Listing", "prompts.property_desc"),
                    ("App Review", "prompts.app_review"),
                    ("Food Order", "prompts.food_order"),
                    ("Course Welcome", "prompts.course_welcome")
                ],
                value="prompts.startup_pitch",
                label="Choose Business Scenario"
            )
            
            demo_btn = gr.Button("Run Comparison", variant="primary", size="lg")
            
            with gr.Row():
                with gr.Column():
                    gr.HTML("<h4 style='color: #ffffff;'>Generic English AI</h4>")
                    en_prompt = gr.Textbox(label="Input", lines=3, interactive=False)
                    en_output = gr.Textbox(label="Response", lines=8, interactive=False)
                
                with gr.Column():
                    gr.HTML("<h4 style='color: #ffffff;'>Cultural Hindi AI</h4>")
                    hi_prompt = gr.Textbox(label="Input", lines=3, interactive=False)
                    hi_output = gr.Textbox(label="Response", lines=8, interactive=False)
            
            def update_prompts(key):
                en = load_prompt("en", key)
                hi = load_prompt("hi", key)
                return en, hi, "", ""
            
            def run_comparison(key):
                en = load_prompt("en", key)
                hi = load_prompt("hi", key)
                return en, hi, run_gemini(en), run_gemini(hi)
            
            scenario_selector.change(update_prompts, inputs=scenario_selector, outputs=[en_prompt, hi_prompt, en_output, hi_output])
            demo_btn.click(run_comparison, inputs=scenario_selector, outputs=[en_prompt, hi_prompt, en_output, hi_output])
        
        # Tab 3: Multi-Language
        with gr.Tab("Multi-Language"):
            gr.Markdown("### Compare 3 Languages")
            
            comp_scenario = gr.Dropdown(
                choices=[
                    ("Startup Pitch", "prompts.startup_pitch"),
                    ("Property Description", "prompts.property_desc"),
                    ("App Review", "prompts.app_review")
                ],
                value="prompts.startup_pitch",
                label="Choose Scenario"
            )
            
            with gr.Row():
                lang1_sel = gr.Dropdown(
                    choices=[("Hindi", "hi"), ("Marathi", "mr"), ("Tamil", "ta"), ("Bengali", "bn"), ("Gujarati", "gu"), ("Punjabi", "pa"), ("Bhojpuri", "bho")],
                    value="hi", label="Language 1"
                )
                lang2_sel = gr.Dropdown(
                    choices=[("Hindi", "hi"), ("Marathi", "mr"), ("Tamil", "ta"), ("Bengali", "bn"), ("Gujarati", "gu"), ("Punjabi", "pa"), ("Bhojpuri", "bho")],
                    value="mr", label="Language 2"
                )
                lang3_sel = gr.Dropdown(
                    choices=[("Hindi", "hi"), ("Marathi", "mr"), ("Tamil", "ta"), ("Bengali", "bn"), ("Gujarati", "gu"), ("Punjabi", "pa"), ("Bhojpuri", "bho")],
                    value="ta", label="Language 3"
                )
            
            compare_btn = gr.Button("Compare 3 Languages", variant="primary", size="lg")
            
            with gr.Row():
                with gr.Column():
                    lang1_output = gr.Textbox(label="Language 1", lines=5, interactive=False)
                with gr.Column():
                    lang2_output = gr.Textbox(label="Language 2", lines=5, interactive=False)
                with gr.Column():
                    lang3_output = gr.Textbox(label="Language 3", lines=5, interactive=False)
            
            def run_three_languages(scenario, l1, l2, l3):
                r1 = run_gemini(load_prompt(l1, scenario))
                r2 = run_gemini(load_prompt(l2, scenario))
                r3 = run_gemini(load_prompt(l3, scenario))
                return r1, r2, r3
            
            compare_btn.click(run_three_languages, inputs=[comp_scenario, lang1_sel, lang2_sel, lang3_sel], outputs=[lang1_output, lang2_output, lang3_output])
    
    # Bottom insight
    gr.HTML("""
        <div class="insight-box">
            <h3 style="margin-top: 0; font-size: 1.6rem;">The BolAI Difference</h3>
            <p style="font-size: 1.1rem; margin: 1rem 0;">
                When AI hears <strong>"मुंबई में startup"</strong>, it responds with <strong>"Crawford Market"</strong> and <strong>"local funding networks"</strong> not generic Silicon Valley advice.
            </p>
            <p style="font-size: 1rem; opacity: 0.9;">
                This isn't translation. This is <strong>cultural business intelligence</strong>.
            </p>
        </div>
    """)

if __name__ == "__main__":
    demo.launch(server_name="127.0.0.1", server_port=7860, share=True, show_error=True)