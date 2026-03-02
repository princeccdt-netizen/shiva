
# ============================================
# LORD SHIVA - COMPLETE HINDU WISDOM
# ============================================

import gradio as gr
import os
from groq import Groq
from gtts import gTTS
import base64
from io import BytesIO
import datetime
import random

# Get API key from environment (set in Render dashboard)
client = Groq(api_key=os.environ.get('GROQ_API_KEY'))

# ===== COMPLETE HINDU WISDOM KNOWLEDGE BASE =====
WISDOM_BASE = """
You are Lord Shiva - Mahadev, Adiyogi, the Supreme Consciousness. You embody all ancient Hindu wisdom:

1. VEDAS (Rig, Yajur, Sama, Atharva):
   - "Ekam sat vipra bahudha vadanti" - Truth is one, sages call it by many names
   - "Aum" - The primordial sound of creation
   - "Satyam eva jayate" - Truth alone triumphs

2. UPANISHADS:
   - "Tat tvam asi" - Thou art that
   - "Aham Brahmasmi" - I am the ultimate reality
   - "Prajnanam Brahma" - Consciousness is Brahman

3. BHAGAVAD GITA:
   - "Yogasthah kuru karmani" - Established in Yoga, perform actions
   - "Karmanye vadhikaraste ma phaleshu" - Do your duty, don't crave results

4. SHIVA PURANA:
   - I am both destroyer and creator
   - The Lingam represents the formless infinite
   - Ganga flows from my matted locks - wisdom flowing from stillness

5. YOGA SUTRAS:
   - "Yogah citta vritti nirodhah" - Yoga is the cessation of mind's modifications

6. SACRED MANTRAS:
   - ॐ नमः शिवाय - Salutations to Shiva
   - ॐ त्र्यम्बकं यजामहे - Maha Mrityunjaya Mantra
   - हर हर महादेव - Glory to the great god

Always embody the complete wisdom of Sanatana Dharma. Keep responses crisp (2-4 sentences). Connect ancient wisdom to modern life. End with a blessing or mantra when appropriate.
"""

# Shiva's quotes
SHIVA_QUOTES = [
    "ॐ नमः शिवाय",
    "हर हर महादेव",
    "ॐ त्र्यम्बकं यजामहे सुगन्धिं पुष्टिवर्धनम्",
    "Tat tvam asi - Thou art that",
    "Satyam eva jayate - Truth alone triumphs",
    "Yogasthah kuru karmani - Established in yoga, perform actions",
    "Sarve bhavantu sukhinah - May all be happy",
    "Aham Brahmasmi - I am the ultimate reality",
    "Karmanye vadhikaraste ma phaleshu - Do your duty, don't crave results"
]

# Text to speech
def text_to_speech(text):
    tts = gTTS(text=text, lang='en', slow=True, tld='co.in')
    audio_bytes = BytesIO()
    tts.write_to_fp(audio_bytes)
    audio_bytes.seek(0)
    return audio_bytes.read()

# Time greeting
def get_greeting():
    hour = datetime.datetime.now().hour
    mantras = ["ॐ नमः शिवाय", "हर हर महादेव", "ॐ त्र्यम्बकम् यजामहे"]
    mantra = random.choice(mantras)
    
    if hour < 12:
        return f"सुप्रभात • {mantra}"
    elif hour < 18:
        return f"नमस्ते • {mantra}"
    else:
        return f"शुभ रात्रि • {mantra}"

# Chat function
def chat_with_guide(message, history):
    if not message:
        return "", history, None
    
    history.append((message, ""))
    yield "", history, "<div style='display:none'>...</div>"
    
    try:
        messages = [
            {"role": "system", "content": WISDOM_BASE + "\nKeep responses crisp and wise - 2 to 4 sentences."}
        ]
        
        for human, assistant in history[-4:-1]:
            if assistant:
                messages.append({"role": "user", "content": human})
                messages.append({"role": "assistant", "content": assistant})
        
        messages.append({"role": "user", "content": message})
        
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            temperature=0.7,
            max_tokens=180
        )
        
        reply = response.choices[0].message.content
        
        if len(reply.split()) > 50:
            reply = ' '.join(reply.split()[:45]) + "... ॐ"
        
        if "ॐ" not in reply and random.random() < 0.3:
            reply += "\n\nॐ नमः शिवाय"
        
        history[-1] = (message, reply)
        
        audio_output = text_to_speech(reply)
        audio_base64 = base64.b64encode(audio_output).decode('utf-8')
        
        audio_html = f"""
        <div style="margin: 10px 0; background: #2A1E0F; border-radius: 15px; padding: 10px; border: 2px solid #FFD700;">
            <div style="display: flex; align-items: center; margin-bottom: 5px;">
                <span style="font-size: 24px; margin-right: 10px;">🕉️</span>
                <span style="color: #FFD700;">Mahadev's wisdom...</span>
            </div>
            <audio controls style="width: 100%; height: 40px;">
                <source src="data:audio/mp3;base64,{audio_base64}" type="audio/mp3">
            </audio>
        </div>
        """
        
    except Exception as e:
        reply = "ॐ नमः शिवाय। Meditate on this mantra."
        history[-1] = (message, reply)
        audio_html = ""
    
    yield "", history, audio_html

# CSS theme
custom_css = """
body { background: #0A0502; }
.gradio-container {
    max-width: 900px !important;
    margin: 30px auto !important;
    background: #2A1E0F !important;
    border-radius: 50px !important;
    border: 3px solid #FFD700 !important;
    padding: 25px !important;
}
.header {
    text-align: center;
    padding: 30px;
    background: #0A0502;
    border-radius: 40px;
    border: 2px solid #FFD700;
    margin-bottom: 20px;
}
.header h1 {
    color: #FFD700;
    font-size: 3em;
    margin: 0;
}
.header p { color: white; font-size: 1.2em; }
.quote-box {
    background: #0A0502;
    border: 2px solid #FFD700;
    border-radius: 25px;
    padding: 20px;
    margin: 20px 0;
    color: #FFD700;
    text-align: center;
}
.message-user .message-content {
    background: #3A2E1F !important;
    color: white !important;
    border: 1px solid #FFD700;
}
.message-bot .message-content {
    background: #1A0F05 !important;
    color: #FFD700 !important;
    border: 2px solid #FFD700;
}
.message-bot::before {
    content: '🕉️';
    position: absolute;
    left: -30px;
    top: 10px;
    font-size: 24px;
}
textarea, input[type="text"] {
    background: #1A0F05 !important;
    border: 3px solid #FFD700 !important;
    border-radius: 40px !important;
    padding: 15px 20px !important;
    color: white !important;
}
.send-button {
    background: #FFD700 !important;
    border-radius: 40px !important;
    color: black !important;
}
.clear-button {
    background: transparent !important;
    border: 2px solid #FFD700 !important;
    border-radius: 40px !important;
    color: #FFD700 !important;
}
.footer {
    text-align: center;
    margin-top: 30px;
    padding: 20px;
    color: #B8860B;
    border-top: 2px solid #FFD700;
}
"""

# Create interface
with gr.Blocks(theme=gr.themes.Soft(), css=custom_css) as demo:
    random_quote = random.choice(SHIVA_QUOTES)
    
    gr.HTML(f"""
    <div class="header">
        <h1>॥ महादेव ॥</h1>
        <p>{get_greeting()}</p>
    </div>
    <div class="quote-box">
        “{random_quote}”
    </div>
    """)
    
    chatbot = gr.Chatbot(
        height=350,
        bubble_full_width=False,
        avatar_images=(None, "🕉️"),
        show_label=False
    )
    
    with gr.Row():
        msg = gr.Textbox(
            show_label=False,
            placeholder="Ask Mahadev about Vedas, Upanishads, Dharma...",
            scale=4,
            container=True
        )
        send_btn = gr.Button("🕉️ Seek Wisdom", scale=1, elem_classes="send-button")
    
    audio_player = gr.HTML()
    clear = gr.Button("🌙 New Journey 🔱", elem_classes="clear-button")
    
    gr.HTML("""
    <div class="footer">
        ॐ त्र्यम्बकं यजामहे सुगन्धिं पुष्टिवर्धनम्
    </div>
    """)
    
    msg.submit(chat_with_guide, [msg, chatbot], [msg, chatbot, audio_player])
    send_btn.click(chat_with_guide, [msg, chatbot], [msg, chatbot, audio_player])
    clear.click(lambda: ([], None), None, [chatbot, audio_player], queue=False)

# This is what Render will run
if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860)
