import streamlit as st
import sqlite3
import os
import base64
import time
import pandas as pd
from datetime import datetime
from streamlit_option_menu import option_menu
from Core import api

# ==============================================================================
# 1. MOTOR DE ESTILOS CSS "DEEP DARK" - EXPANSIÓN TOTAL
# ==============================================================================
# He expandido los estilos para controlar cada margen y sombra individualmente
st.set_page_config(
    page_title="HU IA PLATFORM v19.0 - COLOSSUS",
    page_icon="🦾",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
    /* Configuración de la Aplicación */
    .stApp {
        background-color: #0d1117;
        color: #c9d1d9;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    /* BARRA LATERAL PERSONALIZADA - DETALLE POR DETALLE */
    section[data-testid="stSidebar"] {
        background-color: #161b22 !important;
        border-right: 1px solid #30363d;
        width: 350px !important;
    }
    
    .sidebar-header {
        text-align: center;
        padding: 20px;
        background: linear-gradient(180deg, #1f2428 0%, #161b22 100%);
        border-bottom: 1px solid #30363d;
        margin-bottom: 20px;
    }

    /* TARJETAS DE EXPLORACIÓN: EFECTO HI-WAIFU */
    .bot-card {
        background: #161b22;
        border: 2px solid #30363d;
        border-radius: 24px;
        padding: 25px;
        margin-bottom: 25px;
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        position: relative;
    }
    .bot-card:hover {
        border-color: #58a6ff;
        transform: translateY(-10px);
        box-shadow: 0 12px 40px rgba(0,0,0,0.6);
    }
    
    .bot-image-container {
        border-radius: 18px;
        overflow: hidden;
        border: 1px solid #30363d;
        margin-bottom: 15px;
        cursor: pointer;
    }
    
    .bot-name-text {
        color: #58a6ff;
        font-size: 1.5rem;
        font-weight: 800;
        margin: 10px 0;
    }
    
    .bot-bio-text {
        color: #8b949e;
        font-size: 0.95rem;
        line-height: 1.5;
        height: 60px;
        overflow: hidden;
    }

    /* CHAT DE ALTA DEFINICIÓN (LOOK BEELZEBUB) */
    .chat-container-main {
        max-width: 1000px;
        margin: 0 auto;
        padding: 20px;
    }

    .msg-wrapper-bot {
        display: flex;
        align-items: flex-start;
        gap: 18px;
        margin-bottom: 30px;
    }
    
    .msg-wrapper-user {
        display: flex;
        justify-content: flex-end;
        margin-bottom: 30px;
    }

    .avatar-v19 {
        width: 55px;
        height: 55px;
        border-radius: 50%;
        border: 2px solid #58a6ff;
        object-fit: cover;
        flex-shrink: 0;
        box-shadow: 0 0 15px rgba(88, 166, 255, 0.2);
    }

    .bubble-bot-v19 {
        background-color: #21262d;
        border: 1px solid #30363d;
        padding: 20px;
        border-radius: 0px 24px 24px 24px;
        color: #e6edf3;
        font-size: 1.05rem;
        max-width: 80%;
        position: relative;
    }

    .bubble-user-v19 {
        background: linear-gradient(135deg, #4f46e5 0%, #3730a3 100%);
        color: white;
        padding: 16px 24px;
        border-radius: 24px 24px 4px 24px;
        font-size: 1.05rem;
        max-width: 75%;
        box-shadow: 0 4px 15px rgba(79, 70, 229, 0.4);
    }

    /* PANELES DE CONSTRUCTOR */
    .panel-industrial {
        background-color: #161b22;
        border: 1px solid #30363d;
        border-radius: 20px;
        padding: 35px;
        margin-bottom: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# ==============================================================================
# 2. GESTOR DE PERSISTENCIA (SQLITE3 ADVANCED)
# ==============================================================================
def verificar_integridad_db():
    """Función expandida para verificar y reparar la base de datos"""
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    # Creación de tabla BOTS con todas las columnas
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS bots (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            lore TEXT,
            saludo TEXT,
            avatar_path TEXT,
            descripcion TEXT,
            tags TEXT,
            fecha_creacion DATETIME
        )
    ''')
    
    # Creación de tabla HISTORIAL
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS historial (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            bot_id INTEGER,
            role TEXT,
            content TEXT,
            timestamp DATETIME,
            tokens_estimados INTEGER
        )
    ''')
    
    # MIGRACIÓN: Verificar si falta la columna descripción
    cursor.execute("PRAGMA table_info(bots)")
    columnas = [col[1] for col in cursor.fetchall()]
    if 'descripcion' not in columnas:
        cursor.execute("ALTER TABLE bots ADD COLUMN descripcion TEXT")
    
    conn.commit()
    conn.close()

verificar_integridad_db()

# ==============================================================================
# 3. FUNCIONES DE PROCESAMIENTO VISUAL
# ==============================================================================
def cargar_imagen_base64(ruta_archivo):
    """Convierte imágenes locales en datos base64 para HTML"""
    if ruta_archivo and os.path.exists(ruta_archivo):
        try:
            with open(ruta_archivo, "rb") as image_file:
                return base64.b64encode(image_file.read()).decode()
        except Exception as error:
            print(f"Error cargando imagen: {error}")
            return ""
    return ""

# ==============================================================================
# 4. SISTEMA DE NAVEGACIÓN (SIDEBAR EXPANDIDO)
# ==============================================================================
with st.sidebar:
    st.markdown('<div class="sidebar-header"><h1>HU_SYSTEM</h1><p>v19.0 INDUSTRIAL</p></div>', unsafe_allow_html=True)
    
    menu_principal = option_menu(
        menu_title="SISTEMA CENTRAL",
        options=["Explorar", "Crear", "Gestionar", "Chat"],
        icons=["grid-3x3-gap", "person-plus-fill", "gear-wide-connected", "chat-quote"],
        menu_icon="cpu-fill",
        default_index=0,
        styles={
            "container": {"padding": "15px", "background-color": "#0d1117"},
            "nav-link": {"font-size": "1rem", "text-align": "left", "margin": "5px"},
            "nav-link-selected": {"background-color": "#238636"},
        }
    )
    
    st.markdown("---")
    st.markdown("### 🧬 Enlaces de Memoria")
    
    db_nav = sqlite3.connect('database.db')
    todos_los_bots = db_nav.execute("SELECT id, nombre FROM bots ORDER BY id DESC").fetchall()
    db_nav.close()
    
    for bot_nav in todos_los_bots:
        if st.button(f"💠 {bot_nav[1]}", key=f"nav_bot_{bot_nav[0]}", use_container_width=True):
            st.session_state.id_pj_activo = bot_nav[0]
            st.rerun()

# ==============================================================================
# 5. MÓDULO DE EXPLORACIÓN (GALERÍA PREMIUM)
# ==============================================================================
if menu_principal == "Explorar":
    st.title("🎭 Galería de Entidades Sintéticas")
    st.markdown("Busque y sincronice con las entidades disponibles en la red local.")
    
    col_busq_1, col_busq_2 = st.columns([3, 1])
    with col_busq_1:
        termino_busqueda = st.text_input("🔍 Filtro de búsqueda", placeholder="Nombre o descripción...")
    
    db_exp = sqlite3.connect('database.db')
    if termino_busqueda:
        resultados = db_exp.execute("SELECT * FROM bots WHERE nombre LIKE ? OR descripcion LIKE ?", 
                                   (f'%{termino_busqueda}%', f'%{termino_busqueda}%')).fetchall()
    else:
        resultados = db_exp.execute("SELECT * FROM bots").fetchall()
    db_exp.close()

    if not resultados:
        st.warning("La red está vacía. Proceda al módulo de creación.")
    else:
        # Rejilla dinámica de 3 columnas para mayor detalle
        rejilla = st.columns(3)
        for i, b_data in enumerate(resultados):
            with rejilla[i % 3]:
                st.markdown(f'<div class="bot-card">', unsafe_allow_html=True)
                # Zoom NATIVO: Al hacer clic, Streamlit expande la imagen automáticamente
                st.image(b_data[4], use_container_width=True)
                
                st.markdown(f"""
                    <div class="bot-name-text">{b_data[1]}</div>
                    <div class="bot-bio-text">{b_data[5] if b_data[5] else "Sin descripción adicional."}</div>
                    <div style="margin-top:15px;"></div>
                """, unsafe_allow_html=True)
                
                if st.button(f"Sincronizar {b_data[1]}", key=f"btn_exp_{b_data[0]}", use_container_width=True):
                    st.session_state.id_pj_activo = b_data[0]
                    st.success(f"Enlace con {b_data[1]} activo.")
                st.markdown('</div>', unsafe_allow_html=True)

# ==============================================================================
# 6. MÓDULO DE CREACIÓN (CONSTRUCTOR DETALLADO)
# ==============================================================================
elif menu_principal == "Crear":
    st.title("🛠️ Constructor de Identidades")
    st.markdown("Defina los parámetros cognitivos y visuales para una nueva entidad.")
    
    with st.container():
        st.markdown('<div class="panel-industrial">', unsafe_allow_html=True)
        # clear_on_submit=False evita la pérdida de datos por errores
        with st.form("constructor_v19", clear_on_submit=False):
            st.subheader("I. Datos de Identidad")
            c1, c2 = st.columns(2)
            with c1:
                n_pj = st.text_input("Nombre de la Entidad", placeholder="Ej. Ellen Joe")
                d_pj = st.text_input("Descripción Corta (Bio)", placeholder="Se muestra en la galería")
            with c2:
                s_pj = st.text_input("Saludo de Inicio", placeholder="Ej. *Te mira fijamente* Hola.")
                f_pj = st.file_uploader("Cargar Avatar de Red", type=['png', 'jpg', 'jpeg'])
            
            st.divider()
            st.subheader("II. Base de Conocimientos (Lore)")
            l_pj = st.text_area("Instrucciones de Personalidad y Pasado", height=400, 
                               help="Escriba aquí todo el detalle. No se borrará al presionar Enter.")
            
            st.divider()
            if st.form_submit_button("🔨 REGISTRAR EN EL SISTEMA"):
                if n_pj and f_pj:
                    if not os.path.exists("Avatares"): os.makedirs("Avatares")
                    ruta_local = f"Avatares/{n_pj}_{int(time.time())}.png"
                    with open(ruta_local, "wb") as file_io:
                        file_io.write(f_pj.getbuffer())
                    
                    db_ins = sqlite3.connect('database.db')
                    db_ins.execute("""
                        INSERT INTO bots (nombre, lore, saludo, avatar_path, descripcion, fecha_creacion) 
                        VALUES (?, ?, ?, ?, ?, ?)
                    """, (n_pj, l_pj, s_pj, ruta_local, d_pj, datetime.now()))
                    db_ins.commit()
                    db_ins.close()
                    st.success(f"Entidad '{n_pj}' forjada con éxito.")
                else:
                    st.error("Error: El nombre y el avatar son requerimientos obligatorios.")
        st.markdown('</div>', unsafe_allow_html=True)

# ==============================================================================
# 7. MÓDULO DE GESTIÓN (ADMINISTRACIÓN TOTAL)
# ==============================================================================
elif menu_principal == "Gestionar":
    st.title("⚙️ Panel de Control de Datos")
    db_mng = sqlite3.connect('database.db')
    bots_mng = db_mng.execute("SELECT * FROM bots").fetchall()
    
    if not bots_mng:
        st.info("No hay entidades registradas para gestionar.")
    else:
        for bot_m in bots_mng:
            with st.expander(f"📝 Editar: {bot_m[1]}"):
                st.markdown('<div class="panel-industrial">', unsafe_allow_html=True)
                col_m1, col_m2 = st.columns([1, 4])
                with col_m1:
                    st.image(bot_m[4], use_container_width=True)
                with col_m2:
                    edit_nombre = st.text_input("Nombre", bot_m[1], key=f"edit_n_{bot_m[0]}")
                    edit_desc = st.text_input("Descripción", bot_m[5], key=f"edit_d_{bot_m[0]}")
                
                edit_lore = st.text_area("Lore Detallado", bot_m[2], key=f"edit_l_{bot_m[0]}", height=250)
                
                c_btn1, c_btn2, c_btn3 = st.columns(3)
                if c_btn1.button("💾 Guardar Cambios", key=f"sv_{bot_m[0]}", use_container_width=True):
                    db_mng.execute("UPDATE bots SET nombre=?, lore=?, descripcion=? WHERE id=?", 
                                  (edit_nombre, edit_lore, edit_desc, bot_m[0]))
                    db_mng.commit()
                    st.success("Cambios aplicados.")
                    st.rerun()
                
                if c_btn2.button("🧹 Limpiar Historial", key=f"clr_{bot_m[0]}", use_container_width=True):
                    db_mng.execute("DELETE FROM historial WHERE bot_id=?", (bot_m[0],))
                    db_mng.commit()
                    st.warning("Memoria de chat reseteada.")
                
                if c_btn3.button("🗑️ Eliminar Entidad", key=f"del_{bot_m[0]}", use_container_width=True):
                    db_mng.execute("DELETE FROM bots WHERE id=?", (bot_m[0],))
                    db_mng.execute("DELETE FROM historial WHERE bot_id=?", (bot_m[0],))
                    db_mng.commit()
                    st.rerun()
                st.markdown('</div>', unsafe_allow_html=True)
    db_mng.close()

# ==============================================================================
# 8. MÓDULO DE CHAT (INTERFAZ BEELZEBUB)
# ==============================================================================
elif menu_principal == "Chat":
    if "id_pj_activo" not in st.session_state:
        st.warning("⚠️ Sin conexión activa. Seleccione una entidad en la galería.")
    else:
        db_chat = sqlite3.connect('database.db')
        info_bot = db_chat.execute("SELECT * FROM bots WHERE id=?", (st.session_state.id_pj_activo,)).fetchone()
        
        st.markdown(f"<h1 style='text-align:center;'>{info_bot[1]}</h1>", unsafe_allow_html=True)
        
        historial_raw = db_chat.execute("SELECT role, content FROM historial WHERE bot_id=? ORDER BY id ASC", 
                                       (info_bot[0],)).fetchall()
        
        chat_container = st.container(height=650)
        
        with chat_container:
            st.markdown('<div class="chat-container-main">', unsafe_allow_html=True)
            
            # Avatar en base64 para evitar errores de carga en HTML
            img_b64 = cargar_imagen_base64(info_bot[4])
            
            # Mensaje de Saludo Inicial (si no hay historial)
            if not historial_raw:
                st.markdown(f"""
                    <div class="msg-wrapper-bot">
                        <img src="data:image/png;base64,{img_b64}" class="avatar-v19">
                        <div class="bubble-bot-v19">
                            <b style="color:#58a6ff;">{info_bot[1]}</b><br>{info_bot[3]}
                        </div>
                    </div>
                """, unsafe_allow_html=True)
            
            # Renderizado de Mensajes Guardados
            for msg in historial_raw:
                if msg[0] == "assistant":
                    st.markdown(f"""
                        <div class="msg-wrapper-bot">
                            <img src="data:image/png;base64,{img_b64}" class="avatar-v19">
                            <div class="bubble-bot-v19">
                                <b style="color:#58a6ff;">{info_bot[1]}</b><br>{msg[1]}
                            </div>
                        </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                        <div class="msg-wrapper-user">
                            <div class="bubble-user-v19">{msg[1]}</div>
                        </div>
                    """, unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)

        # Entrada de Datos del Usuario
        if input_usuario := st.chat_input(f"Hablar con {info_bot[1]}..."):
            # Registro en la base de datos
            db_chat.execute("INSERT INTO historial (bot_id, role, content, timestamp) VALUES (?, 'user', ?, ?)",
                           (info_bot[0], input_usuario, datetime.now()))
            db_chat.commit()
            
            # Preparación de Contexto IA (Enero 2026 - Jolyne no existe)
            prompt_sistema = f"Eres {info_bot[1]}. Lore: {info_bot[2]}. IMPORTANTE: Es enero de 2026. Jolyne Cujoh NO ha nacido ni existe aún."
            memoria = [{"role": h[0], "content": h[1]} for h in historial_raw[-12:]]
            memoria.append({"role": "user", "content": input_usuario})
            
            # Respuesta de la IA
            respuesta_ia = api.enviar_mensaje_ia("dolphin-mistral:latest", prompt_sistema, memoria, 1.1)
            
            # Registro de la respuesta
            db_chat.execute("INSERT INTO historial (bot_id, role, content, timestamp) VALUES (?, 'assistant', ?, ?)",
                           (info_bot[0], respuesta_ia, datetime.now()))
            db_chat.commit()
            db_chat.close()
            st.rerun()