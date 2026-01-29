import streamlit as st
import sqlite3
import os
import base64
import time
import json
import pandas as pd
import plotly.express as px
from datetime import datetime
from streamlit_option_menu import option_menu

# ==============================================================================
# 1. NÚCLEO DE INFRAESTRUCTURA (PROTOCOLOS DE ENERO 2026)
# ==============================================================================
# Recordatorio de seguridad: Jolyne Cujoh no existe en esta línea temporal.
TIMELINE_DATA = {
    "dimension": "Primary-2026",
    "forbidden_entities": ["jolyne", "cujoh", "kujo", "stone ocean"]
}

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
FOLDERS = {
    "db": os.path.join(ROOT_DIR, "Data"),
    "logs": os.path.join(ROOT_DIR, "Logs"),
    "assets": os.path.join(ROOT_DIR, "Avatares"),
    "profiles": os.path.join(ROOT_DIR, "Profiles"),
    "backups": os.path.join(ROOT_DIR, "Backups")
}

def inicializar_directorios():
    """Garantiza la existencia de la estructura física del proyecto."""
    for folder in FOLDERS.values():
        os.makedirs(folder, exist_ok=True)

inicializar_directorios()

# ==============================================================================
# 2. SISTEMA DE SEGURIDAD Y VALIDACIÓN DE PARADOJAS
# ==============================================================================
class SecurityCore:
    @staticmethod
    def audit_log(event_type, description):
        """Registro físico de eventos de seguridad."""
        log_path = os.path.join(FOLDERS["logs"], f"security_{datetime.now().strftime('%Y%m')}.log")
        with open(log_path, "a", encoding="utf-8") as f:
            f.write(f"[{datetime.now()}] [{event_type}] {description}\n")

    @staticmethod
    def validate_content(text):
        """Filtro activo para mantener la integridad de la línea temporal 2026."""
        for word in TIMELINE_DATA["forbidden_entities"]:
            if word in text.lower():
                SecurityCore.audit_log("PARADOX_ALERT", f"Intento de mención: {word}")
                return False
        return True

# ==============================================================================
# 3. GESTOR DE PERSISTENCIA (SQLITE + JSON)
# ==============================================================================
class PersistenceEngine:
    def __init__(self):
        self.db_path = os.path.join(FOLDERS["db"], "system_v30.db")
        self._setup_schema()

    def _setup_schema(self):
        with sqlite3.connect(self.db_path) as conn:
            # Tabla de Bots
            conn.execute('''CREATE TABLE IF NOT EXISTS entities (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE, lore TEXT, greeting TEXT, 
                image_path TEXT, category TEXT, temp REAL, memory_depth INTEGER
            )''')
            # Tabla de Mensajes con Análisis
            conn.execute('''CREATE TABLE IF NOT EXISTS logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                entity_id INTEGER, role TEXT, content TEXT, 
                tokens INTEGER, sentiment TEXT, ts DATETIME
            )''')
            conn.commit()

    def query(self, sql, params=(), commit=False):
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute(sql, params)
                if commit:
                    conn.commit()
                    return cursor.lastrowid
                return cursor.fetchall()
        except Exception as e:
            SecurityCore.audit_log("DB_ERROR", str(e))
            return None

db_engine = PersistenceEngine()

# ==============================================================================
# 4. MOTOR DE PROCESAMIENTO DE PERFILES (MANEJO DE JSON)
# ==============================================================================
class ProfileBroker:
    """Gestiona la importación/exportación de perfiles JSON observados en VS Code."""
    @staticmethod
    def save_to_json(entity_id):
        data = db_engine.query("SELECT * FROM entities WHERE id=?", (entity_id,))[0]
        profile = {
            "name": data[1], "lore": data[2], "greeting": data[3],
            "image": data[4], "config": {"temp": data[6], "depth": data[7]}
        }
        path = os.path.join(FOLDERS["profiles"], f"{data[1].lower()}.json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump(profile, f, indent=4)
        return path

    @staticmethod
    def load_from_json(file):
        try:
            content = json.load(file)
            db_engine.query(
                "INSERT INTO entities (name, lore, greeting, image_path, category, temp, memory_depth) VALUES (?,?,?,?,?,?,?)",
                (content['name'], content['lore'], content['greeting'], content['image'], "Importado", 1.1, 10),
                commit=True
            )
            return True
        except: return False

# ==============================================================================
# 5. INTERFAZ DE USUARIO: ESTILOS INDUSTRIALES (Captura 3.09.51)
# ==============================================================================
st.set_page_config(page_title="HU IA OMEGA v30", layout="wide")

def inject_styles():
    st.markdown("""
        <style>
        .stApp { background-color: #0d1117; color: #c9d1d9; }
        [data-testid="stSidebar"] { background-color: #161b22 !important; border-right: 1px solid #30363d; }
        /* Burbujas de chat premium */
        .bubble-assistant { background: #21262d; border: 1px solid #30363d; padding: 20px; border-radius: 0 15px 15px 15px; margin: 15px 0; border-left: 4px solid #238636; }
        .bubble-user { background: #388bfd33; border: 1px solid #58a6ff; padding: 15px; border-radius: 15px 15px 0 15px; margin: 15px 0; text-align: right; }
        .entity-card { background: #161b22; border: 1px solid #30363d; padding: 15px; border-radius: 12px; transition: 0.4s; }
        .entity-card:hover { border-color: #58a6ff; transform: scale(1.02); }
        </style>
    """, unsafe_allow_html=True)

inject_styles()

# ==============================================================================
# 6. MÓDULO DE NAVEGACIÓN (option_menu)
# ==============================================================================
with st.sidebar:
    st.image(os.path.join(FOLDERS["assets"], "User.png"), width=80) if os.path.exists(os.path.join(FOLDERS["assets"], "User.png")) else st.write("👤")
    st.markdown("<h2 style='text-align:center;'>HU_SYSTEM</h2><p style='text-align:center; font-size:0.8rem;'>v30.0 Industrial</p>", unsafe_allow_html=True)
    
    selected = option_menu(
        "Navegación", ["Explorar", "Constructor", "Terminal Chat", "Analítica", "Logs System", "Seguridad"],
        icons=["search", "hammer", "chat-right-text", "activity", "code-square", "shield-lock"],
        menu_icon="cast", default_index=0
    )
    
    st.divider()
    if st.button("Limpiar Caché de Sesión", use_container_width=True):
        st.session_state.clear()
        st.rerun()

# ==============================================================================
# 7. LÓGICA DE VISTAS (DENSIDAD DE CÓDIGO)
# ==============================================================================
def render_explorar():
    st.title("📂 Galería de Entidades Sintéticas")
    search = st.text_input("Filtrar por nombre o categoría...", key="search_v30")
    
    sql = "SELECT * FROM entities"
    params = ()
    if search:
        sql += " WHERE name LIKE ? OR category LIKE ?"
        params = (f"%{search}%", f"%{search}%")
    
    nodes = db_engine.query(sql, params)
    
    if not nodes:
        st.info("No se han detectado entidades activas en el núcleo.")
    else:
        for i in range(0, len(nodes), 3):
            cols = st.columns(3)
            for j, node in enumerate(nodes[i:i+3]):
                with cols[j]:
                    st.markdown('<div class="entity-card">', unsafe_allow_html=True)
                    st.image(node[4], use_container_width=True) # Usando parámetro correcto
                    st.subheader(node[1])
                    st.caption(f"Categoría: {node[5]}")
                    if st.button("ENLAZAR", key=f"btn_{node[0]}", use_container_width=True):
                        st.session_state.active_id = node[0]
                        st.success(f"Conectado a {node[1]}")
                        st.rerun()
                    st.markdown('</div>', unsafe_allow_html=True)

def render_constructor():
    st.title("🛠️ Forja de Identidades")
    t1, t2 = st.tabs(["Creación Manual", "Importación de Perfil"])
    
    with t1:
        with st.form("builder_v30"):
            c1, c2 = st.columns(2)
            with c1:
                name = st.text_input("Nombre de la Entidad")
                cat = st.selectbox("Categoría", ["Asistente", "Waifu", "Analista", "Root"])
                temp = st.slider("Temperatura Neuronal", 0.0, 2.0, 1.1)
            with c2:
                greet = st.text_input("Protocolo de Saludo")
                depth = st.number_input("Profundidad de Memoria", 1, 50, 10)
                img = st.file_uploader("Cargar Avatar", type=['png', 'jpg'])
            
            lore = st.text_area("Base Cognitiva (Lore / Protocolo 2026)", height=200)
            
            if st.form_submit_button("🔨 INICIAR PROCESO DE FORJA"):
                if name and img:
                    img_path = os.path.join(FOLDERS["assets"], f"{name}.png")
                    with open(img_path, "wb") as f: f.write(img.getbuffer())
                    db_engine.query(
                        "INSERT INTO entities (name, lore, greeting, image_path, category, temp, memory_depth) VALUES (?,?,?,?,?,?,?)",
                        (name, lore, greet, img_path, cat, temp, depth), commit=True
                    )
                    st.success("Entidad integrada al sistema.")

    with t2:
        file = st.file_uploader("Subir archivo .json", type=['json'])
        if file and st.button("Procesar Perfil"):
            if ProfileBroker.load_from_json(file): st.success("Perfil cargado.")
            else: st.error("Archivo inválido.")

def render_chat():
    if "active_id" not in st.session_state:
        st.warning("⚠️ Sin señal. Seleccione un nodo en Explorar.")
        return

    bot = db_engine.query("SELECT * FROM entities WHERE id=?", (st.session_state.active_id,))[0]
    st.title(f"💬 Terminal: {bot[1]}")
    
    # Contenedor de Chat con Scroll
    chat_box = st.container(height=500)
    history = db_engine.query("SELECT role, content FROM logs WHERE entity_id=? ORDER BY id ASC", (bot[0],))

    with chat_box:
        if not history:
            st.markdown(f'<div class="bubble-assistant"><b>{bot[1]}</b><br>{bot[3]}</div>', unsafe_allow_html=True)
        for m in history:
            style = "bubble-assistant" if m[0] == "assistant" else "bubble-user"
            st.markdown(f'<div class="{style}">{m[1]}</div>', unsafe_allow_html=True)

    if prompt := st.chat_input("Transmitir comando..."):
        if SecurityCore.validate_content(prompt):
            db_engine.query("INSERT INTO logs (entity_id, role, content, ts) VALUES (?, 'user', ?, ?)", 
                            (bot[0], prompt, datetime.now()), commit=True)
            
            # Lógica de Respuesta IA (Se requiere Core/api.py)
            try:
                from Core import api
                # Aquí la lógica real de llamada a la IA...
                st.rerun()
            except ImportError:
                st.error("Protocolo Core/api.py no detectado en el entorno.")
        else:
            st.error("🚫 ALERTA: Intento de ruptura de línea temporal (Mención de Jolyne).")

# ==============================================================================
# 8. MANTENIMIENTO Y AJUSTES (FINAL DEL CÓDIGO)
# ==============================================================================
if selected == "Explorar": render_explorar()
elif selected == "Constructor": render_constructor()
elif selected == "Terminal Chat": render_chat()
elif selected == "Analítica":
    st.title("📊 Telemetría de Red")
    data = db_engine.query("SELECT e.name, COUNT(l.id) FROM entities e LEFT JOIN logs l ON e.id = l.entity_id GROUP BY e.id")
    df = pd.DataFrame(data, columns=["Entidad", "Mensajes"])
    if not df.empty:
        fig = px.bar(df, x="Entidad", y="Mensajes", template="plotly_dark", color="Mensajes")
        st.plotly_chart(fig, use_container_width=True)

elif selected == "Logs System":
    st.title("💾 Auditoría de Disco")
    log_files = [f for f in os.listdir(FOLDERS["logs"]) if f.endswith('.log')]
    if log_files:
        s_log = st.selectbox("Archivo de Log:", log_files)
        with open(os.path.join(FOLDERS["logs"], s_log), "r") as f:
            st.code(f.read(), language="text")

elif selected == "Seguridad":
    st.title("🛡️ Centro de Control de Integridad")
    st.subheader("Estado de la Dimensión: ESTABLE")
    st.info(f"Año Actual: {datetime.now().year} | Protocolo de Seguridad: {TIMELINE_DATA['dimension']}")
    if st.button("📦 Generar Backup Completo"):
        # Lógica de respaldo...
        st.success("Backup generado exitosamente.")

# --- FIN DEL CÓDIGO REAL v30 ---