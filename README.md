# 🎤 CodeVibe - The Tutor with Personality

<div align="center">

![CodeVibe Banner](https://img.shields.io/badge/CodeVibe-Hackathon%202026-blueviolet?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.12+-blue?style=flat-square&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.0+-red?style=flat-square&logo=streamlit)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

**An AI-powered code explainer with unique personalities and voice synthesis**

[English](#english) | [Español](#español)

</div>

---

# English

## 📖 What is CodeVibe?

CodeVibe is an interactive web application that explains code using different AI personalities, each with its own unique voice and style. Whether you want a strict drill sergeant yelling at your code, a sweet grandma explaining with love, or a zen master finding balance in your algorithms, CodeVibe has you covered.
<img width="1920" height="970" alt="GIthub" src="https://github.com/user-attachments/assets/7499edaf-4ffb-4bb8-8683-9ca83cdff56e" />

## ✨ Features

### 🎭 7 Unique Personalities
| Personality | Description |
|:------------|:------------|
| 🎖️ **Drill Sergeant** | Strict military instructor demanding clean code |
| 👵 **Sweet Grandma** | Patient and loving explanations with virtual cookies |
| 😎 **Coding Bro** | Relaxed gamer slang with meme references |
| 🏴‍☠️ **Captain Codebeard** | Pirate jargon treating code as treasure maps |
| 🧘 **Zen Master** | Calm metaphors about nature and code flow |
| 😈 **Cyber Hacker** | Paranoid elite hacker with leet speak |
| 👨‍🏫 **Patient Teacher** | Step-by-step explanations for beginners |

### 🛠️ Multiple Actions
- **🎤 Explain**: Get a detailed explanation of your code
- **🐛 Fix Bugs**: Identify and fix errors automatically
- **📝 Document**: Add docstrings and comments
- **⚡ Optimize**: Improve speed and memory usage
<img width="1920" height="975" alt="2" src="https://github.com/user-attachments/assets/2013b792-d3e3-4544-ba15-08c51fdfa657" />

### 💬 Interactive Chat
- Follow-up questions maintaining personality context
- Conversation history with audio playback
- Clear chat button to start fresh

### 🔊 Voice Synthesis
- **Edge TTS** (Free): Microsoft neural voices, no API key required
- **ElevenLabs** (Premium): Ultra-realistic voices with API key

### 🌐 Bilingual Support
- Full Spanish and English UI
- Personalities respond in the selected language
- Language-specific voices for each personality

## 🚀 Installation

### Prerequisites
- Python 3.12 or higher
- pip (Python package manager)
- Git

### Step 1: Clone the Repository
```bash
git clone https://github.com/bel001/CodeVibe-El-Tutor-con-Personalidad.git
cd CodeVibe-El-Tutor-con-Personalidad
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# OR
venv\Scripts\activate     # Windows
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables
Create a `.env` file in the root directory:
```env
AIML_API_KEY=your_groq_api_key_here
ELEVENLABS_API_KEY=your_elevenlabs_key_here  # Optional
AIML_BASE_URL=https://api.groq.com/openai/v1
```

**Get your free Groq API Key**: https://console.groq.com

### Step 5: Run the Application
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## 📝 How to Use

1. **Select Language**: Choose Spanish or English from the sidebar
2. **Paste Your Code**: Enter any code snippet in the text area
3. **Choose a Personality**: Select from the 7 available vibes
4. **Select an Action**: Click Explain, Fix, Document, or Optimize
5. **Listen & Learn**: The AI will explain with voice and text
6. **Ask Follow-ups**: Use the chat input for additional questions

## 🎧 Audio Configuration

### Edge TTS (Recommended - Free)
- No configuration needed
- High-quality Microsoft neural voices
- Works out of the box

### ElevenLabs (Premium)
1. Get API key from https://elevenlabs.io
2. Enter key in the sidebar
3. Select "ElevenLabs" as audio engine

## 🔧 Supported Languages

CodeVibe supports explaining code in:
- Python 🐍
- JavaScript 💛
- Java ☕
- C++ 🚀
- SQL 💾
- And many more...

## 📂 Project Structure

```
CodeVibe/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── .env               # Environment variables (create this)
└── README.md          # This file
```

## 🐛 Troubleshooting

| Issue | Solution |
|:------|:---------|
| "No API Key" error | Add your Groq API key to .env or sidebar |
| Edge TTS not working | Check internet connection; falls back to Google TTS |
| Audio not playing | Refresh the page; check browser audio permissions |

---

# Español

## 📖 ¿Qué es CodeVibe?

CodeVibe es una aplicación web interactiva que explica código usando diferentes personalidades de IA, cada una con su propia voz y estilo único. Ya sea que quieras un sargento instructor estricto gritándole a tu código, una abuelita tierna explicando con amor, o un maestro zen encontrando equilibrio en tus algoritmos, CodeVibe lo tiene todo.
<img width="1920" height="970" alt="GIthub" src="https://github.com/user-attachments/assets/ab0877bd-7a74-4ffa-ab3f-f899aa57d912" />

## ✨ Características

### 🎭 7 Personalidades Únicas
| Personalidad | Descripción |
|:-------------|:------------|
| 🎖️ **Sargento Instructor** | Instructor militar exigiendo código limpio |
| 👵 **Abuela Tierna** | Explicaciones pacientes y amorosas con galletas virtuales |
| 😎 **Bro Programador** | Jerga gamer relajada con referencias a memes |
| 🏴‍☠️ **Capitán Codebeard** | Jerga pirata tratando el código como mapas del tesoro |
| 🧘 **Maestro Zen** | Metáforas calmadas sobre la naturaleza y el flujo del código |
| 😈 **Cyber Hacker** | Hacker élite paranoico con leet speak |
| 👨‍🏫 **Profesor Paciente** | Explicaciones paso a paso para principiantes |

### 🛠️ Múltiples Acciones
- **🎤 Explicar**: Obtén una explicación detallada de tu código
- **🐛 Arreglar Bugs**: Identifica y corrige errores automáticamente
- **📝 Documentar**: Agrega docstrings y comentarios
- **⚡ Optimizar**: Mejora la velocidad y uso de memoria
<img width="1920" height="975" alt="2" src="https://github.com/user-attachments/assets/9c677da2-2c07-47b6-92cc-c2d47ea5f083" />

### 💬 Chat Interactivo
- Preguntas de seguimiento manteniendo el contexto de la personalidad
- Historial de conversación con reproducción de audio
- Botón para limpiar el chat y comenzar de nuevo

### 🔊 Síntesis de Voz
- **Edge TTS** (Gratis): Voces neurales de Microsoft, sin API key requerida
- **ElevenLabs** (Premium): Voces ultra-realistas con API key

### 🌐 Soporte Bilingüe
- Interfaz completa en Español e Inglés
- Las personalidades responden en el idioma seleccionado
- Voces específicas para cada idioma y personalidad

## 🚀 Instalación

### Requisitos Previos
- Python 3.12 o superior
- pip (gestor de paquetes de Python)
- Git

### Paso 1: Clonar el Repositorio
```bash
git clone https://github.com/bel001/CodeVibe-El-Tutor-con-Personalidad.git
cd CodeVibe-El-Tutor-con-Personalidad
```

### Paso 2: Crear Entorno Virtual
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# O
venv\Scripts\activate     # Windows
```

### Paso 3: Instalar Dependencias
```bash
pip install -r requirements.txt
```

### Paso 4: Configurar Variables de Entorno
Crea un archivo `.env` en el directorio raíz:
```env
AIML_API_KEY=tu_api_key_de_groq_aqui
ELEVENLABS_API_KEY=tu_api_key_de_elevenlabs_aqui  # Opcional
AIML_BASE_URL=https://api.groq.com/openai/v1
```

**Obtén tu API Key de Groq gratis**: https://console.groq.com

### Paso 5: Ejecutar la Aplicación
```bash
streamlit run app.py
```

La app se abrirá en tu navegador en `http://localhost:8501`

## 📝 Cómo Usar

1. **Selecciona el Idioma**: Elige Español o Inglés desde la barra lateral
2. **Pega tu Código**: Ingresa cualquier fragmento de código en el área de texto
3. **Elige una Personalidad**: Selecciona entre las 7 vibes disponibles
4. **Selecciona una Acción**: Haz clic en Explicar, Arreglar, Documentar u Optimizar
5. **Escucha y Aprende**: La IA explicará con voz y texto
6. **Haz Preguntas de Seguimiento**: Usa el input de chat para preguntas adicionales

## 🎧 Configuración de Audio

### Edge TTS (Recomendado - Gratis)
- No requiere configuración
- Voces neurales de Microsoft de alta calidad
- Funciona sin configuración adicional

### ElevenLabs (Premium)
1. Obtén tu API key en https://elevenlabs.io
2. Ingresa la key en la barra lateral
3. Selecciona "ElevenLabs" como motor de audio

## 🔧 Lenguajes Soportados

CodeVibe soporta explicar código en:
- Python 🐍
- JavaScript 💛
- Java ☕
- C++ 🚀
- SQL 💾
- Y muchos más...

## 📂 Estructura del Proyecto

```
CodeVibe/
├── app.py              # Aplicación principal de Streamlit
├── requirements.txt    # Dependencias de Python
├── .env               # Variables de entorno (crear este archivo)
└── README.md          # Este archivo
```

## 🐛 Solución de Problemas

| Problema | Solución |
|:---------|:---------|
| Error "Sin API Key" | Agrega tu API key de Groq al .env o barra lateral |
| Edge TTS no funciona | Verifica conexión a internet; usa Google TTS como respaldo |
| Audio no reproduce | Refresca la página; verifica permisos de audio del navegador |

---

<div align="center">

**Made with ❤️ for Hackathon 2026**

**Hecho con ❤️ para el Hackathon 2026**

</div>
