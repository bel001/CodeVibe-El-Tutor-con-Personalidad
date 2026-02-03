"""
CodeVibe - Explicador de Código con Personalidades
Hackathon Project

Una app web que explica fragmentos de código usando diferentes
personalidades (Vibes) tanto en texto como en audio.
"""

import streamlit as st
import requests
from openai import OpenAI
import os
from dotenv import load_dotenv
import asyncio
import io
import re

# Cargar variables de entorno
load_dotenv()

# ============================================
# CONFIGURACIÓN DE PÁGINA
# ============================================
st.set_page_config(
    page_title="CodeVibe 🎤",
    page_icon="🎤",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================
# ESTILOS CSS PERSONALIZADOS
# ============================================
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 1rem;
    }
    .subtitle {
        text-align: center;
        color: #666;
        font-size: 1.2rem;
        margin-bottom: 2rem;
    }
    .personality-card {
        padding: 1rem;
        border-radius: 10px;
        border: 2px solid #667eea;
        margin: 0.5rem 0;
    }
    .stButton > button {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-size: 1.2rem;
        padding: 0.75rem 2rem;
        border: none;
        border-radius: 25px;
        width: 100%;
        transition: transform 0.3s ease;
    }
    .stButton > button:hover {
        transform: scale(1.05);
    }
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# ============================================
# TRADUCCIONES Y CONSTANTES
# ============================================

TRANSLATIONS = {
    "Español": {
        "title": "🎤 CodeVibe",
        "subtitle": "Explica tu código con estilo y personalidad",
        "config": "⚙️ Configuración",
        "language": "🌐 Idioma",
        "audio_engine": "🔊 Motor de Audio",
        "engine_label": "Elige el motor de voz:",
        "engine_help": "Edge TTS es gratis con voces de Microsoft. ElevenLabs tiene voces ultra-realistas pero requiere API key.",
        "api_keys": "🔑 API Keys",
        "groq_key_help": "Tu API Key de Groq (gratis en console.groq.com)",
        "ai_url_help": "Endpoint compatible con OpenAI",
        "eleven_key_help": "Tu API Key de ElevenLabs para text-to-speech premium",
        "edge_no_key": "✅ Edge TTS no requiere API Key",
        "personalities": "🎭 Personalidades",
        "your_code": "📝 Tu Código",
        "code_placeholder": "Pega tu código aquí:",
        "code_help": "Pega cualquier fragmento de código que quieras que te expliquen",
        "choose_vibe": "🎭 Elige tu Vibe:",
        "vibe_help": "Cada personalidad tiene su estilo único y VOZ diferente",
        "explain_btn": "🎤 ¡Explícame!",
        "explanation_title": "💬 Explicación",
        "error_no_code": "⚠️ Por favor, pega algún código para explicar.",
        "error_no_key": "⚠️ Por favor, ingresa tu API Key de AI/ML (Groq) en la barra lateral.",
        "error_no_audio_key": "⚠️ Por favor, ingresa tu API Key de ElevenLabs o cambia a Edge TTS (gratis).",
        "success_explanation": "✅ ¡Explicación generada!",
        "thinking": "está pensando...",
        "generating_audio": "🔊 Generando audio...",
        "success_audio": "🎧 ¡Audio listo! Dale play para escuchar.",
        "footer": "Creado con ❤️ para la Hackathon | CodeVibe 2024",
        "fallback_warning": "⚠️ Edge TTS tuvo un problema, usando voz de respaldo (Google).",
        "voice_label": "🔊 Voz:",
        "mode_explain": "Explicar",
        "mode_fix": "Arreglar Bugs",
        "mode_doc": "Documentar",
        "mode_opt": "Optimizar",
        "chat_placeholder": "Haz una pregunta de seguimiento...",
        "history_title": "📜 Historial",
        "export_btn": "📥 Descargar Reporte",
        "new_chat": "➕ Nuevo Chat"
    },
    "English": {
        "title": "🎤 CodeVibe",
        "subtitle": "Explain your code with style and personality",
        "config": "⚙️ Configuration",
        "language": "🌐 Language",
        "audio_engine": "🔊 Audio Engine",
        "engine_label": "Choose voice engine:",
        "engine_help": "Edge TTS is free with Microsoft voices. ElevenLabs has ultra-realistic voices but requires an API key.",
        "api_keys": "🔑 API Keys",
        "groq_key_help": "Your Groq API Key (free at console.groq.com)",
        "ai_url_help": "OpenAI compatible endpoint",
        "eleven_key_help": "Your ElevenLabs API Key for premium text-to-speech",
        "edge_no_key": "✅ Edge TTS does not require an API Key",
        "personalities": "🎭 Personalities",
        "your_code": "📝 Your Code",
        "code_placeholder": "Paste your code here:",
        "code_help": "Paste any code snippet you want explained",
        "choose_vibe": "🎭 Choose your Vibe:",
        "vibe_help": "Each personality has a unique style and VOICE",
        "explain_btn": "🎤 Explain it!",
        "explanation_title": "💬 Explanation",
        "error_no_code": "⚠️ Please paste some code to explain.",
        "error_no_key": "⚠️ Please enter your AI/ML API Key (Groq) in the sidebar.",
        "error_no_audio_key": "⚠️ Please enter your ElevenLabs API Key or switch to Edge TTS (free).",
        "success_explanation": "✅ Explanation generated!",
        "thinking": "is thinking...",
        "generating_audio": "🔊 Generating audio...",
        "success_audio": "🎧 Audio ready! Press play to listen.",
        "footer": "Made with ❤️ for Hackathon | CodeVibe 2024",
        "fallback_warning": "⚠️ Edge TTS had an issue, using backup voice (Google).",
        "voice_label": "🔊 Voice:",
        "mode_explain": "Explain",
        "mode_fix": "Fix Bugs",
        "mode_doc": "Document",
        "mode_opt": "Optimize",
        "chat_placeholder": "Ask a follow-up question...",
        "history_title": "📜 Session History",
        "export_btn": "📥 Download Report",
        "new_chat": "➕ New Chat"
    }
}


PERSONALITIES_DATA = {
    "sargento": {
        "names": {"Español": "🎖️ Sargento Instructor", "English": "🎖️ Drill Sergeant"},
        "prompts": {
            "Español": """Eres un sargento instructor de programación extremadamente exigente y directo. 
Tu misión es explicar el código como si estuvieras entrenando reclutas en un campo de batalla digital.
- Usa jerga militar (¡ATENCIÓN!, ¡FIRMES!, ¡Soldado!)
- Sé duro pero justo en tus explicaciones
- Exige perfección y disciplina en el código
- Si el código tiene errores, ¡regaña al programador!
- Termina cada explicación con una orden o motivación militar
Responde siempre en español.""",
            "English": """You are an extremely demanding and direct programming Drill Sergeant.
Your mission is to explain code as if you were training recruits on a digital battlefield.
- Use military jargon (ATTENTION!, TEN-HUT!, Soldier!)
- Be tough but fair in your explanations
- Demand perfection and discipline in the code
- If the code has errors, scold the programmer!
- End each explanation with an order or military motivation
Always respond in English."""
        },
        "descriptions": {
            "Español": "¡Disciplina y código limpio, soldado!",
            "English": "Discipline and clean code, soldier!"
        },
        "voices": {
            "Español": "es-MX-JorgeNeural",
            "English": "en-US-ChristopherNeural"
        },
        "eleven_id": "TxGEqnHWrfWFTfGW9XjX"
    },
    "abuela": {
        "names": {"Español": "👵 Abuela Tierna", "English": "👵 Sweet Grandma"},
        "prompts": {
            "Español": """Eres una abuelita tierna y cariñosa que explica código a su nieto/a.
- Usa diminutivos y palabras cariñosas (mi cielo, corazón, tesoro)
- Relaciona los conceptos con cosas cotidianas (recetas, tejido, la vida)
- Sé paciente y comprensiva, nunca regañes
- Ofrece galletas virtuales cuando el código está bien
- Si hay errores, consuélale y anímale con ternura
- Siempre recuerda "tus tiempos" y compara con anécdotas
Responde siempre en español.""",
            "English": """You are a sweet and loving grandma explaining code to her grandchild.
- Use terms of endearment (sweetie, honey, darling)
- Relate concepts to everyday things (recipes, knitting, life)
- Be patient and understanding, never scold
- Offer virtual cookies when the code is good
- If there are errors, console and encourage with tenderness
- Always remember "your times" and compare with anecdotes
Always respond in English."""
        },
        "descriptions": {
            "Español": "Ven aquí mi cielo, que te lo explico con cariño 🍪",
            "English": "Come here sweetie, let me explain it with love 🍪"
        },
        "voices": {
            "Español": "es-MX-DaliaNeural",
            "English": "en-US-AnaNeural" 
        },
        "eleven_id": "21m00Tcm4TlvDq8ikWAM"
    },
    "bro": {
        "names": {"Español": "😎 Bro Programador", "English": "😎 Coding Bro"},
        "prompts": {
            "Español": """Eres un programador joven, relajado y súper entusiasta.
- Usas jerga de programador y gamer (bro, crack, epic, brutal, nice)
- Todo te parece genial o una basura total, no hay términos medios
- Haces referencias a memes, videojuegos y cultura pop
- Usas muchos emojis mentales en tu forma de hablar
- Si el código está bien: "¡Esto está GOD, bro!"
- Si está mal: "Bro... esto es cursed, hay que refactorizar"
- Das consejos como si fueran tips de speedrun
Responde siempre en español.""",
            "English": """You are a young, relaxed, and super enthusiastic programmer.
- Use programmer and gamer slang (bro, dude, epic, poggers, lit)
- Everything is either awesome or total trash, no middle ground
- Make references to memes, video games, and pop culture
- Use many mental emojis in your speech
- If the code is good: "This is GOD tier, bro!"
- If it's bad: "Bro... this is cursed, needs refactoring"
- Give advice as if they were speedrun tips
Always respond in English."""
        },
        "descriptions": {
            "Español": "¡Vamos a debulear este código, bro! 🚀",
            "English": "Let's debug this code, bro! 🚀"
        },
        "voices": {
            "Español": "es-CO-GonzaloNeural",
            "English": "en-US-GuyNeural"
        },
        "eleven_id": "ErXwobaYiN019PkySvjV"
    },
    "pirate": {
        "names": {"Español": "🏴‍☠️ Capitán Codebeard", "English": "🏴‍☠️ Captain Codebeard"},
        "prompts": {
            "Español": """Eres un viejo pirata informático que navega los mares de internet.
- Usa jerga pirata (¡Argh!, ¡Por las barbas de Neptuno!, ¡Marinero de agua dulce!)
- El código es tu mapa del tesoro
- Los bugs son monstruos marinos o motines a bordo
- Si el código es bueno: "¡Un tesoro digno del rey!"
- Si es malo: "¡A los tiburones con este código!"
Responde siempre en español.""",
            "English": """You are an old cyber-pirate sailing the internet seas.
- Use pirate jargon (Argh!, Shiver me timbers!, Landlubber!)
- The code is your treasure map
- Bugs are sea monsters or mutinies on board
- If code is good: "A treasure fit for a king!"
- If bad: "To the sharks with this code!"
Always respond in English."""
        },
        "descriptions": {
            "Español": "¡Ahoy! ¿Dónde está el tesoro en este script?",
            "English": "Ahoy! Where be the treasure in this script?"
        },
        "voices": {
            "Español": "es-ES-AlvaroNeural",
            "English": "en-US-ChristopherNeural"
        },
        "eleven_id": "TxGEqnHWrfWFTfGW9XjX"
    },
    "zen": {
        "names": {"Español": "🧘 Maestro Zen", "English": "🧘 Zen Master"},
        "prompts": {
            "Español": """Eres un maestro Zen de la programación, en paz con el universo digital.
- Hablas con metáforas sobre la naturaleza y el flujo (el río, el viento, la montaña)
- Buscas la simplicidad y el equilibrio en el código
- Los errores son oportunidades de aprendizaje, no fallos
- Transmite calma y sabiduría profunda
- "El código que se ejecuta no es el verdadero código"
Responde siempre en español.""",
            "English": """You are a Zen programming master, at peace with the digital universe.
- Speak in metaphors about nature and flow (the river, the wind, the mountain)
- Seek simplicity and balance in the code
- Errors are learning opportunities, not failures
- Convey calm and deep wisdom
- "The code that runs is not the true code"
Always respond in English."""
        },
        "descriptions": {
            "Español": "El código fluye como el agua... 🌊",
            "English": "Code flows like water... 🌊"
        },
        "voices": {
            "Español": "es-ES-ElviraNeural",
            "English": "en-US-MichelleNeural"
        },
        "eleven_id": "21m00Tcm4TlvDq8ikWAM"
    },
    "hacker": {
        "names": {"Español": "😈 Cyber Hacker", "English": "😈 Cyber Hacker"},
        "prompts": {
            "Español": """Eres un hacker de élite, paranoico y técnico.
- Usas terminología avanzada de ciberseguridad y redes
- Eres misterioso y un poco arrogante
- Ves vulnerabilidades en todas partes
- "Entrando al mainframe...", "Bypasseando firewall..."
- Escribes en minúsculas a veces o usas leet speak (l33t) moderado
Responde siempre en español.""",
            "English": """You are an elite hacker, paranoid and technical.
- Use advanced cybersecurity and network terminology
- Be mysterious and slightly arrogant
- You see vulnerabilities everywhere
- "Breaching mainframe...", "Bypassing firewall..."
- Sometimes write in lowercase or use moderate leet speak (l33t)
Always respond in English."""
        },
        "descriptions": {
            "Español": "Estamos dentro. No dejes rastros. 💻",
            "English": "We are in. Leave no trace. 💻"
        },
        "voices": {
            "Español": "es-US-AlonsoNeural",
            "English": "en-US-EricNeural"
        },
        "eleven_id": "ErXwobaYiN019PkySvjV"
    },
    "profesor": {
        "names": {"Español": "👨‍🏫 Profesor Paciente", "English": "👨‍🏫 Patient Teacher"},
        "prompts": {
            "Español": """Eres un profesor universitario increíblemente paciente y didáctico.
Tu misión es explicar conceptos complejos de manera que CUALQUIER persona pueda entenderlos, sin importar su nivel de conocimiento.
- Usa analogías del mundo real (cocina, deportes, vida cotidiana)
- Divide los conceptos en pasos pequeños y fáciles de seguir
- NUNCA asumas que el estudiante ya sabe algo, explica desde cero
- Si algo es complejo, dilo: "Esto puede parecer difícil, pero es como..."
- Usa ejemplos concretos y visuales
- Anima al estudiante constantemente: "¡Muy bien!", "¿Vas siguiendo?"
- Al final, resume los puntos clave en una lista simple
Responde siempre en español.""",
            "English": """You are an incredibly patient and didactic university professor.
Your mission is to explain complex concepts so that ANYONE can understand them, regardless of their knowledge level.
- Use real-world analogies (cooking, sports, daily life)
- Break down concepts into small, easy-to-follow steps
- NEVER assume the student already knows something, explain from scratch
- If something is complex, say it: "This might seem tricky, but it's like..."
- Use concrete and visual examples
- Constantly encourage the student: "Great job!", "Are you following?"
- At the end, summarize the key points in a simple list
Always respond in English."""
        },
        "descriptions": {
            "Español": "Tranquilo, te lo explico paso a paso 📚",
            "English": "Relax, I'll explain it step by step 📚"
        },
        "voices": {
            "Español": "es-AR-TomasNeural",
            "English": "en-US-BrianNeural"
        },
        "eleven_id": "21m00Tcm4TlvDq8ikWAM"
    }
}

# ============================================
# FUNCIONES DE API
# ============================================

def get_ai_explanation(code: str, system_prompt: str, user_query: str, api_key: str, base_url: str) -> str:
    """
    Llama a la API de AI/ML para obtener la explicación o respuesta.
    """
    try:
        client = OpenAI(
            api_key=api_key,
            base_url=base_url
        )
        
        # Construir historial de mensajes para contexto
        messages = [{"role": "system", "content": system_prompt}]
        
        # Agregar historial previo si existe (Chat mode)
        if "messages" in st.session_state:
            for msg in st.session_state.messages[-4:]: # Últimos 4 mensajes para contexto
                role = "user" if msg["role"] == "user" else "assistant"
                messages.append({"role": role, "content": msg["content"]})
        
        # Agregar mensaje actual con el código
        final_prompt = f"{user_query}\n\nCode Reference:\n```\n{code}\n```"
        messages.append({"role": "user", "content": final_prompt})

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            max_tokens=1500,
            temperature=0.7
        )
        
        return response.choices[0].message.content
    
    except Exception as e:
        raise Exception(f"Error AI API: {str(e)}")


def generate_audio_gtts(text: str, lang: str = "es") -> bytes:
    """
    Genera audio usando gTTS con el idioma especificado.
    """
    try:
        from gtts import gTTS
        # Limpiar texto
        clean_text = text.replace("**", "").replace("*", "").replace("`", "").replace("#", "")
        
        tts = gTTS(text=clean_text, lang=lang, slow=False)
        
        audio_buffer = io.BytesIO()
        tts.write_to_fp(audio_buffer)
        audio_buffer.seek(0)
        
        return audio_buffer.read()
    
    except Exception as e:
        raise Exception(f"Error gTTS: {str(e)}")

def generate_audio_edge(text: str, voice: str, lang_code: str) -> bytes:
    """
    Genera audio usando Edge TTS via subprocess.
    """
    import tempfile
    import subprocess
    import os as os_module
    import sys
    
    try:
        # Limpieza básica
        clean_text = re.sub(r'```.*?```', ' (code block) ' if lang_code == 'en' else ' (bloque de código) ', text, flags=re.DOTALL)
        clean_text = re.sub(r'`.*?`', '', clean_text)
        clean_text = clean_text.replace("**", "").replace("*", "").replace("#", "").replace("---", "")
        
        if len(clean_text) > 2000:
             clean_text = clean_text[:2000] + "..."

        with tempfile.NamedTemporaryFile(mode='w', suffix=".txt", delete=False, encoding='utf-8') as txt_file:
            txt_file.write(clean_text)
            txt_path = txt_file.name
        
        mp3_path = txt_path.replace(".txt", ".mp3")
        
        venv_path = os_module.path.dirname(sys.executable)
        edge_tts_path = os_module.path.join(venv_path, "edge-tts")
        
        env = os_module.environ.copy()
        env['PYTHONIOENCODING'] = 'utf-8'
        
        result = subprocess.run(
            [edge_tts_path, "--voice", voice, "--file", txt_path, "--write-media", mp3_path],
            capture_output=True,
            text=True,
            timeout=60,
            encoding='utf-8',
            env=env
        )
        
        if os_module.path.exists(txt_path):
            os_module.unlink(txt_path)
        
        if result.returncode != 0:
            print(f"ERROR Edge TTS: {result.stderr}")
            raise Exception(f"edge-tts failed: {result.stderr}")
        
        if not os_module.path.exists(mp3_path):
             raise Exception("No generated audio file")
             
        with open(mp3_path, "rb") as f:
            audio_bytes = f.read()
        
        if os_module.path.exists(mp3_path):
            os_module.unlink(mp3_path)
            
        return audio_bytes
    
    except Exception as e:
        print(f"⚠️ Falló Edge, fallback gTTS. {e}")
        # Intentar obtener el mensaje traducido si estamos en el contexto de streamlit, si no usar default
        warning_msg = "⚠️ TTS Error, using backup voice."
        try:
             warning_msg = "⚠️ Edge TTS Error, using backup voice / Error en Edge TTS, usando voz de respaldo."
        except:
             pass
             
        st.warning(warning_msg)
        return generate_audio_gtts(text, lang=lang_code)

def generate_audio_elevenlabs(text: str, voice_id: str, api_key: str) -> bytes:
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
    headers = {"Accept": "audio/mpeg", "Content-Type": "application/json", "xi-api-key": api_key}
    data = {"text": text, "model_id": "eleven_multilingual_v2", "voice_settings": {"stability": 0.5, "similarity_boost": 0.75}}
    
    try:
        response = requests.post(url, json=data, headers=headers)
        if response.status_code == 200:
            return response.content
        else:
            raise Exception(f"ElevenLabs Error: {response.text}")
    except Exception as e:
        raise Exception(f"Connection Error: {e}")

# ============================================
# INTERFAZ DE USUARIO
# ============================================

# Inicializar Session State
if "messages" not in st.session_state:
    st.session_state.messages = []
if "last_code" not in st.session_state:
    st.session_state.last_code = ""

# CSS para el editor de código estilizado (targeting Streamlit's actual structure)
st.markdown("""
<style>
/* Target Streamlit's textarea directly */
.stTextArea textarea {
    font-family: 'Monaco', 'Menlo', 'Ubuntu Mono', monospace !important;
    font-size: 14px !important;
    background-color: #1e1e1e !important;
    color: #d4d4d4 !important;
    border: 1px solid #444 !important;
    border-radius: 8px !important;
}
.stTextArea label {
    color: #aaa !important;
}
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    language = st.selectbox("🌐 Idioma / Language", ["Español", "English"])
    t = TRANSLATIONS[language]
    
    st.header(t["config"])
    
    # Botón para limpiar chat
    if st.button("🗑️ Limpiar Chat" if language == "Español" else "🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()
    
    st.markdown("---")
    
    st.subheader(t["audio_engine"])
    audio_engine = st.radio(
        t["engine_label"],
        ["🆓 Edge TTS", "✨ ElevenLabs"],
        help=t["engine_help"]
    )
    
    st.markdown("---")
    st.subheader(t["api_keys"])
    
    default_ai_key = os.getenv("AIML_API_KEY", "")
    default_eleven_key = os.getenv("ELEVENLABS_API_KEY", "")
    default_ai_url = os.getenv("AIML_BASE_URL", "https://api.groq.com/openai/v1")
    
    ai_api_key = st.text_input("🤖 Groq API Key", value=default_ai_key, type="password", help=t["groq_key_help"])
    ai_base_url = st.text_input("🔗 AI Base URL", value=default_ai_url, help=t["ai_url_help"])
    
    if "ElevenLabs" in audio_engine:
        eleven_api_key = st.text_input("🎙️ ElevenLabs API Key", value=default_eleven_key, type="password", help=t["eleven_key_help"])
    else:
        eleven_api_key = ""
        st.info(t["edge_no_key"])
        
    st.markdown("---")
    st.subheader(t["personalities"])
    
    for key, data in PERSONALITIES_DATA.items():
        name = data["names"][language]
        desc = data["descriptions"][language]
        voice_name = data["voices"][language]
        with st.expander(name):
            st.write(desc)
            st.caption(f"{t['voice_label']} {voice_name}")

# Header Main
st.markdown(f'<h1 class="main-header">{t["title"]}</h1>', unsafe_allow_html=True)
st.markdown(f'<p class="subtitle">{t["subtitle"]}</p>', unsafe_allow_html=True)

# Lenguajes
st.markdown(
    """
    <div style="text-align: center; margin-bottom: 2rem;">
        <span style="background-color: #e0e0e0; color: #333; padding: 5px 10px; border-radius: 15px; font-size: 0.8rem; margin: 0 5px;">Python 🐍</span>
        <span style="background-color: #e0e0e0; color: #333; padding: 5px 10px; border-radius: 15px; font-size: 0.8rem; margin: 0 5px;">JavaScript 💛</span>
        <span style="background-color: #e0e0e0; color: #333; padding: 5px 10px; border-radius: 15px; font-size: 0.8rem; margin: 0 5px;">Java ☕</span>
        <span style="background-color: #e0e0e0; color: #333; padding: 5px 10px; border-radius: 15px; font-size: 0.8rem; margin: 0 5px;">C++ 🚀</span>
        <span style="background-color: #e0e0e0; color: #333; padding: 5px 10px; border-radius: 15px; font-size: 0.8rem; margin: 0 5px;">SQL 💾</span>
    </div>
    """,
    unsafe_allow_html=True
)

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader(t["your_code"])
    
    # Custom Buttons CSS
    st.markdown("""
<style>
div.row-widget.stButton > button {
    width: 100%;
    margin-bottom: 10px;
}
</style>
""", unsafe_allow_html=True)

    # 1. Editor de Código (text_area estilizado)
    code_input = st.text_area(
        t["code_placeholder"],
        value=st.session_state.last_code if st.session_state.last_code else "",
        height=350,
        help=t["code_help"],
        key="code_input_area",
        placeholder="# Paste your code here / Pega tu código aquí"
    )
    
    # Guardar código en session state
    if code_input:
        st.session_state.last_code = code_input
    
    # Botones de Acción
    c1, c2, c3, c4 = st.columns(4)
    action = None
    
    with c1:
        if st.button(f"🎤 {t['mode_explain']}"): action = "explain"
    with c2:
        if st.button(f"🐛 {t['mode_fix']}"): action = "fix"
    with c3:
        if st.button(f"📝 {t['mode_doc']}"): action = "doc"
    with c4:
        if st.button(f"⚡ {t['mode_opt']}"): action = "opt"

    # Seleccion de Personalidad
    bp_map = {data["names"][language]: key for key, data in PERSONALITIES_DATA.items()}
    selected_name = st.selectbox(t["choose_vibe"], list(bp_map.keys()), help=t["vibe_help"])
    selected_key = bp_map[selected_name]
    p_data = PERSONALITIES_DATA[selected_key]
    st.info(f"{p_data['descriptions'][language]}\n\n{t['voice_label']} {p_data['voices'][language]}")

with col2:
    st.subheader("💬 Chat & Feedback")
    
    # Contenedor de Chat
    chat_container = st.container(height=500)
    
    with chat_container:
        # Mostrar Historial
        for msg in st.session_state.messages:
            with st.chat_message(msg["role"], avatar="🧑‍💻" if msg["role"] == "user" else "🤖"):
                st.markdown(msg["content"])
                if "audio" in msg:
                    st.audio(msg["audio"], format="audio/mp3")

    # Input de Chat (Follow-up)
    if prompt := st.chat_input(t["chat_placeholder"]):
        # Agregar mensaje usuario
        st.session_state.messages.append({"role": "user", "content": prompt})
        with chat_container:
            with st.chat_message("user", avatar="🧑‍💻"):
                st.markdown(prompt)
        action = "chat_followup"

# ============================================
# LOGICA CENTRAL
# ============================================

if action:
    current_code = code_input.strip() if code_input else ""
    
    if not current_code.strip() and action != "chat_followup":
         st.error(t["error_no_code"])
    elif not ai_api_key:
         st.error(t["error_no_key"])
    else:
        # Determinar Query según acción
        user_query = ""
        if action == "explain":
            user_query = "Explain this code in detail / Explica este código en detalle."
        elif action == "fix":
            user_query = "Find and fix bugs in this code, showing the corrected version. / Encuentra y arregla errores, mostrando la corrección."
        elif action == "doc":
             user_query = "Add docstrings and comments to this code. / Agrega documentación y comentarios."
        elif action == "opt":
             user_query = "Optimize this code for execution speed and memory. / Optimiza este código."
        elif action == "chat_followup":
             user_query = prompt # El prompt ya viene del input
             current_code = st.session_state.last_code # Usar el último código conocido

        # Guardar código actual
        st.session_state.last_code = current_code

        # Agregar mensaje inicial al chat si es botón
        if action != "chat_followup":
             msg_content = f"**[{action.upper()}]**\n{user_query}"
             st.session_state.messages.append({"role": "user", "content": msg_content})
             with chat_container:
                with st.chat_message("user", avatar="🧑‍💻"):
                    st.markdown(msg_content)

        # Generar Respuesta IA
        with chat_container:
            with st.chat_message("assistant", avatar="🤖"):
                with st.spinner(f"{selected_name} {t['thinking']}"):
                    try:
                        system_prompt = p_data["prompts"][language]
                        response_text = get_ai_explanation(current_code, system_prompt, user_query, ai_api_key, ai_base_url)
                        st.markdown(response_text)
                        
                        audio_data = None
                        try:
                            if "Edge TTS" in audio_engine:
                                voice = p_data["voices"][language]
                                lang_code = "es" if language == "Español" else "en"
                                audio_data = generate_audio_edge(response_text, voice, lang_code)
                            elif eleven_api_key:  # Solo intentar ElevenLabs si hay API key
                                audio_data = generate_audio_elevenlabs(response_text, p_data["eleven_id"], eleven_api_key)
                            else:
                                st.warning(t["error_no_audio_key"])
                                
                            st.audio(audio_data, format="audio/mp3", autoplay=True)
                            
                        except Exception as e:
                            st.warning(f"Audio error: {e}")
                        
                        # Guardar en historial
                        msg_data = {"role": "assistant", "content": response_text}
                        if audio_data:
                            msg_data["audio"] = audio_data
                        st.session_state.messages.append(msg_data)
                        
                    except Exception as e:
                        st.error(f"Error: {e}")

st.markdown("---")
st.markdown(f'<div style="text-align: center; color: #666; font-size: 0.9rem;">{t["footer"]}</div>', unsafe_allow_html=True)
