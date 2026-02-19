import streamlit as st
import os
from google import genai
from google.genai import types
from PIL import Image
import json


# Configuración de la página
st.set_page_config(
    page_title="RetailGenius AI",
    page_icon="🛍️",
    layout="wide"
)

# --- CUSTOM CSS (Tailwind-like Design) ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    /* Títulos y Encabezados */
    h1, h2, h3 {
        font-weight: 800 !important;
        color: #1F2937; /* Gray 900 */
    }
    
    /* Botones Principales */
    .stButton > button {
        background: linear-gradient(to right, #FF4B4B, #FF914D);
        color: white !important;
        border: none;
        border-radius: 12px;
        padding: 0.75rem 1.5rem;
        font-weight: 600;
        box-shadow: 0 4px 6px -1px rgba(255, 75, 75, 0.2);
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 15px -3px rgba(255, 75, 75, 0.3);
    }
    
    /* Inputs y Text Areas */
    .stTextInput > div > div > input, .stTextArea > div > div > textarea {
        border-radius: 10px;
        border: 1px solid #E5E7EB; /* Gray 200 */
        padding: 10px;
        transition: border 0.3s;
    }
    
    .stTextInput > div > div > input:focus, .stTextArea > div > div > textarea:focus {
        border-color: #FF4B4B;
        box-shadow: 0 0 0 2px rgba(255, 75, 75, 0.1);
    }
    
    /* Cards / Contenedores */
    [data-testid="stVerticalBlock"] > [style*="flex-direction: column;"] > [data-testid="stVerticalBlock"] {
        background-color: white;
        padding: 1.5rem;
        border-radius: 16px;
        border: 1px solid #F3F4F6;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
    }
    
    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #F9FAFB; /* Gray 50 */
        border-right: 1px solid #E5E7EB;
    }
    
    /* Pestañas */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px;
        padding: 8px 16px;
        background-color: white;
        border: 1px solid #E5E7EB;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: #FFF1F2 !important; /* Rose 50 */
        border-color: #FF4B4B !important;
        color: #FF4B4B !important;
    }
    
</style>
""", unsafe_allow_html=True)

# --- SIDEBAR NAVIGATION ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3081/3081559.png", width=100)
    st.title("RetailGenius AI")
    
    selected_tool = st.radio(
        "Herramientas",
        ["📸 Generador de Contenido", "🗓️ Planificador de Campañas", "⭐ Gestor de Reseñas", "🕵️ El Espía (Viral Analyzer)"]
    )
    
    st.markdown("---")
    st.subheader("Configuración")
    api_key_input = st.text_input("Google API Key", type="password", help="Introduce tu API Key de Google Gemini")
    
    if not api_key_input:
        st.warning("⚠️ Introduce tu API Key para usar la app.")
        
    # Variables globales de configuración (solo si aplica a todas las herramientas)
    store_location = "Global"
    if selected_tool == "📸 Generador de Contenido":
        st.subheader("Detalles del Negocio")
        store_location = st.text_input("Ubicación de la Tienda", value="Andorra", help="Ej: Andorra, Madrid, Online.")

    st.markdown("---")
    st.markdown("### Acerca de")
    st.markdown("RetailGenius: Tu experto en marketing con IA.")

# --- CLIENTE GEMINI ---
if not api_key_input:
    st.info("👈 Por favor, configura tu API Key en el menú lateral para empezar.")
    st.stop()

try:
    client = genai.Client(api_key=api_key_input)
except Exception as e:
    st.error(f"Error al inicializar la API: {e}")
    st.stop()

# --- 1. GENERADOR DE CONTENIDO (ORIGINAL) ---
if selected_tool == "📸 Generador de Contenido":
    st.title("🛍️ Generador de Contenido")
    st.subheader("Crea posts para redes sociales a partir de una foto")
    
    # Subida de imagen
    uploaded_file = st.file_uploader("Sube una foto de tu producto", type=["png", "jpg", "jpeg"])

    # Selección de estilo
    col1, col2 = st.columns(2)
    with col1:
        post_style = st.selectbox(
            "Estilo del Post",
            ["Aventurero/Outdoor", "Elegante/Lujo", "Oferta Urgente", "Casual/Diario"]
        )
    with col2:
        content_type = st.radio(
            "Tipo de Contenido",
            ["Post para Redes (Imagen)", "Guion de Video (Reels/TikTok)"],
            index=0,
            horizontal=True
        )

    # Detalles clave
    key_details = st.text_area(
        "Detalles Clave (Opcional)",
        placeholder="Ej: 50% de descuento solo hoy, Nueva Colección de Invierno...",
        help="Añade información específica que quieras resaltar."
    )

    # Botón de generación
    generate_btn = st.button("✨ Generar Contenido", type="primary")

    if generate_btn:
        if not uploaded_file:
             st.warning("⚠️ Por favor, sube una imagen primero.")
        else:
            try:
                with st.spinner("🤖 Analizando imagen con Gemini 2.0 Flash..."):
                    image = Image.open(uploaded_file)
                    
                    # Prompt del Sistema
                    prompt_text = f"""
                    Eres un experto copywriter de moda. Analiza la imagen y crea contenido de marketing.
                    
                    Detalles del Contexto:
                    - Estilo: {post_style}
                    - Tipo de Contenido: {content_type}
                    - Detalles Clave a incluir: {key_details if key_details else "Resalta las cualidades visuales del producto"}
                    - Ubicación de la tienda: {store_location}
                    
                    Instrucciones Específicas:
                    {{
                    f'''
                    Genera un Post para Redes Sociales:
                    1) Título corto llamativo (Hook)
                    2) Texto para Instagram (con emojis, espacios y saltos de línea)
                    3) 5 Hashtags relevantes
                    ''' if content_type == "Post para Redes (Imagen)" else 
                    f'''
                    Genera un Guion de Video Corto (TikTok/Reels/Shorts):
                    1) Título (Hook visual/texto en pantalla)
                    2) Guion paso a paso (Descripción visual + Audio)
                    3) Caption para publicar (Texto del post + Hashtags)
                    '''
                    }}
                    
                    Debes generar esta salida 4 veces, una para cada idioma: Español, Catalán, Francés e Inglés.
                    
                    IMPORTANTE: Responde ÚNICAMENTE con un objeto JSON válido con las claves 'es', 'ca', 'fr', 'en'.
                    Cada idioma debe tener un objeto con las claves: 'title', 'text', 'hashtags'.
                    
                    Ejemplo de formato:
                    {{
                        "es": {{
                            "title": "¡Oferta Exclusiva!",
                            "text": "Descubre nuestra nueva colección...\\n\\n¡Te encantará!",
                            "hashtags": ["#Moda", "#Oferta"]
                        }},
                        ...
                    }}
                    """
                    
                    response = client.models.generate_content(
                        model='gemini-2.0-flash',
                        contents=[prompt_text, image],
                        config=types.GenerateContentConfig(
                            response_mime_type='application/json'
                        )
                    )
                    
                    text_response = response.text
                    content_dict = json.loads(text_response)
                    
                    st.success("¡Contenido generado con éxito! 🎉")
                    st.markdown("---")
                    
                    tab_es, tab_ca, tab_fr, tab_en = st.tabs(["🇪🇸 Español", "🇦🇩 Català", "🇫🇷 Français", "🇺🇸 English"])
                    
                    def show_social_card(lang_key, flag_icon):
                        data = content_dict.get(lang_key, {})
                        if not data:
                            st.error(f"No se pudo generar contenido para {lang_key}")
                            return
                            
                        title = data.get('title', 'Sin título')
                        text = data.get('text', 'Sin texto')
                        hashtags = data.get('hashtags', [])
                        
                        # Formatear hashtags
                        hashtags_str = " ".join(hashtags) if isinstance(hashtags, list) else str(hashtags)
                        
                        # Contenedor estilo "Tarjeta"
                        with st.container(border=True):
                            col_img, col_txt = st.columns([1, 2])
                            
                            with col_img:
                                if uploaded_file:
                                    st.image(uploaded_file, use_container_width=True)
                                else:
                                    st.caption("Sin imagen")
                            
                            with col_txt:
                                st.subheader(f"{flag_icon} {title}")
                                st.write(text)
                                st.markdown(f"**{hashtags_str}**")
                        
                        # Botón de copiar limpio
                        full_copy_text = f"{title}\n\n{text}\n\n{hashtags_str}"
                        st.code(full_copy_text, language="text")
                        st.caption("👆 Haz clic en el icono de copiar arriba a la derecha del cuadro de texto.")

                    with tab_es: show_social_card("es", "🇪🇸")
                    with tab_ca: show_social_card("ca", "🇦🇩")
                    with tab_fr: show_social_card("fr", "🇫🇷")
                    with tab_en: show_social_card("en", "🇺🇸")
                        
            except Exception as e:
                if "429" in str(e):
                    st.error("❌ Cuota excedida (Error 429). Espera un minuto.")
                else:
                    st.error(f"Error: {e}")

# --- 2. PLANIFICADOR DE CAMPAÑAS ---
elif selected_tool == "🗓️ Planificador de Campañas":
    st.title("🗓️ Planificador de Campañas (Omnicanal)")
    st.subheader("Planifica tu lanzamiento 360º")
    
    col_input1, col_input2 = st.columns(2)
    with col_input1:
        campaign_goal = st.text_input("Objetivo de la Campaña", placeholder="Ej: Rebajas de Enero, Lanzamiento Nueva Colección...")
    with col_input2:
        campaign_duration = st.text_input("Duración / Fechas", placeholder="Ej: Del 1 al 7 de Enero")
    
    if st.button("🚀 Generar Estrategia Omnicanal"):
        if not campaign_goal:
            st.warning("⚠️ Por favor, define un objetivo para la campaña.")
        else:
            try:
                with st.spinner("🤖 Diseñando estrategia 360º (Feed, Stories, Email, Ads)..."):
                    prompt_text = f"""
                    Eres un Director de Marketing Digital experto. Crea una campaña completa (Omnicanal) para el siguiente objetivo: '{campaign_goal}'.
                    Duración: {campaign_duration}.
                    Ubicación: {store_location}.
                    
                    Debes generar contenido para 3 FASES:
                    1. TEASER (Intriga)
                    2. LANZAMIENTO (Impacto)
                    3. URGENCIA (Cierre)
                    
                    Para CADA fase, necesito:
                    - FEED: Copy para Instagram/Facebook (Título, Texto, Idea Visual).
                    - STORIES: 2 ideas de Stories interactivas.
                    - EMAIL: Asunto y Cuerpo del correo para newsletter.
                    - ADS: Headline y Texto Principal para Facebook Ads.
                    
                    Formato de salida: JSON estrictamente estructurado así:
                    {{
                        "teaser": {{
                             "feed": {{"title": "...", "text": "...", "visual": "..."}},
                             "stories": ["Idea 1...", "Idea 2..."],
                             "email": {{"subject": "...", "body": "..."}},
                             "ads": {{"headline": "...", "primary_text": "..."}}
                        }},
                        "launch": {{ ...igual structure... }},
                        "urgency": {{ ...igual structure... }}
                    }}
                    Idioma: Español (adaptado a Andorra/España).
                    IMPORTANTE: Devuelve UN SOLO objeto JSON válido.
                    """
                    
                    response = client.models.generate_content(
                        model='gemini-2.0-flash',
                        contents=prompt_text,
                        config=types.GenerateContentConfig(
                            response_mime_type='application/json'
                        )
                    )
                    
                    campaign_data = json.loads(response.text)
                    
                    st.success("¡Estrategia Omnicanal Generada! 🚀")
                    st.markdown("---")
                    
                    # Usamos Tabs para las fases por limpieza visual
                    tab_teaser, tab_launch, tab_urgency = st.tabs(["🫣 FASE 1: TEASER", "🚀 FASE 2: LANZAMIENTO", "⏳ FASE 3: URGENCIA"])
                    
                    def show_phase_content(phase_key, data):
                        phase_data = data.get(phase_key, {})
                        
                        col_social, col_direct = st.columns(2)
                        
                        with col_social:
                            st.subheader("📱 Redes Sociales")
                            
                            # Feed
                            with st.expander("📸 Post del Feed / Reel", expanded=True):
                                feed = phase_data.get('feed', {})
                                st.info(f"💡 Visual: {feed.get('visual', '')}")
                                st.markdown(f"**{feed.get('title', '')}**")
                                st.write(feed.get('text', ''))
                            
                            # Stories
                            with st.expander("🤳 Stories (2 Ideas)"):
                                for story in phase_data.get('stories', []):
                                    st.write(f"- {story}")

                        with col_direct:
                            st.subheader("📧 Email & Ads")
                            
                            # Email
                            with st.expander("📩 Newsletter"):
                                email = phase_data.get('email', {})
                                st.markdown(f"**Asunto:** {email.get('subject', '')}")
                                st.text_area("Cuerpo del Email", email.get('body', ''), height=150, key=f"email_{phase_key}")
                            
                            # Ads
                            with st.expander("📢 Facebook/Instagram Ads"):
                                ads = phase_data.get('ads', {})
                                st.markdown(f"**Headline:** {ads.get('headline', '')}")
                                st.write(f"**Texto:** {ads.get('primary_text', '')}")

                    with tab_teaser: show_phase_content("teaser", campaign_data)
                    with tab_launch: show_phase_content("launch", campaign_data)
                    with tab_urgency: show_phase_content("urgency", campaign_data)

            except Exception as e:
                st.error(f"Error: {e}")

# --- 3. GESTOR DE RESEÑAS ---
elif selected_tool == "⭐ Gestor de Reseñas":
    st.title("⭐ Gestor de Reseñas")
    st.subheader("Responde a tus clientes como un profesional")
    
    review_text = st.text_area("Pega aquí la reseña del cliente", height=100)
    
    if st.button("✍️ Generar Respuesta"):
        if not review_text:
            st.warning("⚠️ Por favor, pega una reseña primero.")
        else:
            try:
                with st.spinner("🧠 Analizando sentimiento y redactando..."):
                    prompt_text = f"""
                    Actúa como un responsable de atención al cliente experto y empático.
                    Analiza la siguiente reseña de un cliente para una tienda en {store_location}:
                    "{review_text}"
                    
                    Tu tarea:
                    1. Identificar el sentimiento (Positivo, Negativo o Neutral).
                    2. Redactar una respuesta profesional, agradecida y personalizada.
                    3. Si la reseña es negativa, ofrece una solución o invitación a contactar en privado.
                    4. Genera la respuesta en el idioma original de la reseña Y en Inglés.
                    
                    Formato de salida: JSON con claves 'sentiment', 'response_original', 'response_english'.
                    """
                    
                    response = client.models.generate_content(
                        model='gemini-2.0-flash',
                        contents=prompt_text,
                        config=types.GenerateContentConfig(
                            response_mime_type='application/json'
                        )
                    )
                    
                    review_data = json.loads(response.text)
                    
                    # Mostrar Sentimiento
                    sentiment_emoji = "😐"
                    if "Positivo" in review_data['sentiment']: sentiment_emoji = "😊"
                    elif "Negativo" in review_data['sentiment']: sentiment_emoji = "😟"
                    
                    st.markdown(f"**Sentimiento detectado:** {sentiment_emoji} {review_data['sentiment']}")
                    
                    st.subheader("Tu Respuesta Sugerida")
                    st.text_area("Respuesta (Idioma Original)", review_data['response_original'], height=150)
                    st.text_area("Respuesta (Inglés)", review_data['response_english'], height=150)

            except Exception as e:
                st.error(f"Error: {e}")

# --- 4. EL ESPÍA ---
elif selected_tool == "🕵️ El Espía (Viral Analyzer)":
    st.title("🕵️ El Espía (Viral Analyzer)")
    st.subheader("Copia el estilo de los mejores")
    
    st.info("Sube una captura de un post viral o de tu competencia que te guste. La IA te dirá por qué funciona y cómo copiarlo.")
    
    ref_file = st.file_uploader("Sube la imagen de referencia", type=["png", "jpg", "jpeg"])
    
    if st.button("🕵️ Analizar Estilo") and ref_file:
         with st.spinner("🕵️ Espiando estrategias..."):
            try:
                ref_image = Image.open(ref_file)
                
                prompt_text = f"""
                Eres un consultor de redes sociales experto en ingeniería inversa de contenido viral.
                Analiza esta imagen (un post exitoso de la competencia).
                
                Tu tarea:
                1. Deconstruir el estilo visual (colores, composición, tipo de foto).
                2. Analizar el "Gancho" psicológico (¿Por qué la gente para de hacer scroll?).
                3. Crear instrucciones para que una tienda en {store_location} replique este estilo con sus propios productos.
                
                Formato de salida: Markdown claro y estructurado.
                """
                
                response = client.models.generate_content(
                    model='gemini-2.0-flash',
                    contents=[prompt_text, ref_image]
                )
                
                st.markdown("### 🔬 Análisis del Éxito")
                st.markdown(response.text)
                
            except Exception as e:
                st.error(f"Error: {e}")
