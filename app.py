"""
Burn & Bite: Dark Mode
====================
A web-based application for fitness enthusiasts to input remaining
refrigerator vegetables and receive healthy, high-protein recipe
suggestions. Includes authentication and dynamic TDEE macro calculation.
"""

import streamlit as st
import mysql.connector
import pandas as pd
import os
import bcrypt
import plotly.graph_objects as go

# ─── Page Configuration ───
st.set_page_config(
    page_title="Burn & Bite 🏋️",
    page_icon="🏋️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─── Custom CSS for Premium Dark UI ───
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Outfit', sans-serif;
    }

    .main-title {
        font-size: 2.8rem;
        font-weight: 800;
        background: linear-gradient(135deg, #00FF88, #00CC6A, #00FF88);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        text-align: center;
        margin-bottom: 0;
        letter-spacing: -1px;
    }

    .sub-title {
        font-size: 1.1rem;
        color: #888;
        text-align: center;
        margin-top: 0;
        margin-bottom: 2rem;
        font-weight: 300;
    }

    /* Metric card glow styling */
    div[data-testid="stMetric"] {
        background: linear-gradient(135deg, #1A1D23 0%, #252830 100%);
        border: 1px solid #00FF8833;
        border-radius: 16px;
        padding: 20px 16px;
        box-shadow: 0 0 20px rgba(0, 255, 136, 0.08);
        transition: all 0.3s ease;
        text-align: center;
    }

    div[data-testid="stMetric"]:hover {
        border-color: #00FF8866;
        box-shadow: 0 0 30px rgba(0, 255, 136, 0.15);
        transform: translateY(-2px);
    }

    div[data-testid="stMetric"] label {
        color: #00FF88 !important;
        font-weight: 600;
        font-size: 0.9rem;
        text-transform: uppercase;
        letter-spacing: 1px;
    }

    div[data-testid="stMetric"] div[data-testid="stMetricValue"] {
        font-size: 2rem;
        font-weight: 700;
        color: #FAFAFA !important;
    }

    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, #00FF88, #00CC6A) !important;
        color: #0E1117 !important;
        font-weight: 700 !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 12px 24px !important;
        font-size: 1rem !important;
        width: 100%;
        transition: all 0.3s ease !important;
    }

    .stButton > button:hover {
        box-shadow: 0 0 24px rgba(0, 255, 136, 0.3) !important;
        transform: translateY(-1px);
    }

    /* Secondary outline button */
    .btn-secondary > button {
        background: transparent !important;
        color: #00FF88 !important;
        border: 2px solid #00FF88 !important;
    }
    .btn-secondary > button:hover {
        background: #00FF8811 !important;
    }

    /* Goal Cards */
    .goal-card {
        background: linear-gradient(135deg, #1A1D23, #22252B);
        border: 1px solid #2A2D35;
        border-radius: 16px;
        padding: 24px;
        text-align: center;
        height: 100%;
        cursor: pointer;
        transition: all 0.3s ease;
    }
    
    .goal-card:hover {
        border-color: #00FF88;
        transform: translateY(-4px);
    }
    
    .goal-icon { font-size: 3rem; margin-bottom: 12px; }
    .goal-title { color: #00FF88; font-size: 1.5rem; font-weight: 700; margin-bottom: 8px; }
    .goal-desc { color: #888; font-size: 0.9rem; }

    .neon-divider {
        height: 2px;
        background: linear-gradient(90deg, transparent, #00FF8844, transparent);
        border: none;
        margin: 24px 0;
    }
    
    .login-container {
        max-width: 400px;
        margin: 0 auto;
        padding: 40px 20px;
        background: #12141A;
        border-radius: 16px;
        border: 1px solid #2A2D35;
        box-shadow: 0 10px 40px rgba(0,0,0,0.5);
    }
    
    /* Recipe Card */
    .recipe-card {
        background: linear-gradient(135deg, #1A1D23 0%, #22252B 100%);
        border: 1px solid #2A2D35;
        border-radius: 16px;
        padding: 24px;
        margin: 12px 0;
    }
    .recipe-title {
        font-size: 1.4rem;
        font-weight: 700;
        color: #00FF88;
        margin-bottom: 8px;
    }
    .recipe-match {
        font-size: 0.85rem;
        color: #00FF88;
        background: #00FF8815;
        padding: 4px 12px;
        border-radius: 20px;
        display: inline-block;
        margin-bottom: 12px;
        font-weight: 500;
    }
    .instructions-box {
        background: #12141A;
        border-left: 3px solid #00FF88;
        border-radius: 0 12px 12px 0;
        padding: 20px;
        margin-top: 12px;
        line-height: 1.8;
        color: #CCC;
    }
</style>
""", unsafe_allow_html=True)


# ─── Session State Initialization ───
if 'current_page' not in st.session_state:
    st.session_state.current_page = 'login'
if 'user_id' not in st.session_state:
    st.session_state.user_id = None
if 'onboarding' not in st.session_state:
    st.session_state.onboarding = {}


# ─── Database & Auth Functions ───
@st.cache_resource
def get_db_connection():
    try:
        conn = mysql.connector.connect(
            host=st.secrets["mysql"]["host"],
            port=int(st.secrets["mysql"]["port"]),
            user=st.secrets["mysql"]["user"],
            password=st.secrets["mysql"]["password"],
            database=st.secrets["mysql"]["database"],
            autocommit=True
        )
        return conn
    except mysql.connector.Error as e:
        st.error(f"❌ Database Connection Failed: {e}")
        return None

def hash_password(password):
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def check_password(password, hashed):
    return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))

def login_user(conn, username, password):
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT user_id, password_hash FROM Users WHERE username = %s", (username,))
    user = cursor.fetchone()
    cursor.close()
    if user and check_password(password, user['password_hash']):
        return user['user_id']
    return None

def register_user(conn, username, password):
    cursor = conn.cursor()
    try:
        hashed = hash_password(password)
        cursor.execute("INSERT INTO Users (username, password_hash) VALUES (%s, %s)", (username, hashed))
        user_id = cursor.lastrowid
        cursor.close()
        return user_id, True
    except mysql.connector.IntegrityError:
        cursor.close()
        return None, False

def has_profile(conn, user_id):
    cursor = conn.cursor()
    cursor.execute("SELECT 1 FROM User_Profiles WHERE user_id = %s", (user_id,))
    res = cursor.fetchone()
    cursor.close()
    return bool(res)

def save_profile(conn, user_id, data):
    cursor = conn.cursor()
    query = """
        INSERT INTO User_Profiles 
        (user_id, goal, gender, age, height_cm, weight_kg, activity_level, target_calories, target_protein, target_carbs, target_fats, target_fiber)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
        goal=VALUES(goal), gender=VALUES(gender), age=VALUES(age), height_cm=VALUES(height_cm), 
        weight_kg=VALUES(weight_kg), activity_level=VALUES(activity_level), 
        target_calories=VALUES(target_calories), target_protein=VALUES(target_protein),
        target_carbs=VALUES(target_carbs), target_fats=VALUES(target_fats), target_fiber=VALUES(target_fiber)
    """
    cursor.execute(query, (
        user_id, data['goal'], data['gender'], data['age'], data['height_cm'], data['weight_kg'], 
        data['activity_level'], data['target_calories'], data['target_protein'], 
        data['target_carbs'], data['target_fats'], data['target_fiber']
    ))
    cursor.close()


# ─── Navigation Logic ───
def change_page(page_name):
    st.session_state.current_page = page_name


# ─── Page 1: The Gateway (Login) ───
def render_login(conn):
    st.markdown('<h1 class="main-title">🏋️ Burn & Bite</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-title">Your AI-Powered Fitness Kitchen Companion</p>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown('<div class="login-container">', unsafe_allow_html=True)
        st.markdown("<h2 style='text-align: center; color: #FAFAFA;'>Welcome Back, Warrior</h2>", unsafe_allow_html=True)
        
        tab1, tab2 = st.tabs(["Login", "Sign Up"])
        
        with tab1:
            l_user = st.text_input("Username", key="login_user")
            l_pass = st.text_input("Password", type="password", key="login_pass")
            
            if st.button("Login"):
                if l_user and l_pass:
                    uid = login_user(conn, l_user, l_pass)
                    if uid:
                        st.session_state.user_id = uid
                        st.success("Access Granted.")
                        if has_profile(conn, uid):
                            change_page('main_app')
                        else:
                            change_page('goals')
                        st.rerun()
                    else:
                        st.error("Invalid credentials.")
                else:
                    st.warning("Please fill all fields.")
            
            st.markdown("<div style='text-align:center; margin-top:15px;'><a href='#' style='color:#00FF88; text-decoration:none;'>Forgot Password?</a></div>", unsafe_allow_html=True)

        with tab2:
            r_user = st.text_input("Choose Username", key="reg_user")
            r_pass = st.text_input("Choose Password", type="password", key="reg_pass")
            
            st.markdown('<div class="btn-secondary">', unsafe_allow_html=True)
            if st.button("Sign Up"):
                if r_user and r_pass:
                    uid, success = register_user(conn, r_user, r_pass)
                    if success:
                        st.session_state.user_id = uid
                        st.success("Account created successfully!")
                        change_page('goals')
                        st.rerun()
                    else:
                        st.error("Username already taken.")
                else:
                    st.warning("Please fill all fields.")
            st.markdown('</div>', unsafe_allow_html=True)
            
        st.markdown('</div>', unsafe_allow_html=True)


# ─── Page 2: Goal Selection ───
def render_goals():
    st.markdown('<h1 class="main-title">What is your objective?</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-title">Select your primary fitness goal to continue.</p>', unsafe_allow_html=True)
    
    st.markdown('<div class="neon-divider"></div>', unsafe_allow_html=True)
    
    c1, c2, c3, c4 = st.columns(4)
    
    goals = [
        {"col": c1, "icon": "🦍", "title": "Bulk", "desc": "Muscle gain, high caloric surplus (+500 kcal)"},
        {"col": c2, "icon": "🏃‍♂️", "title": "Lean Bulk", "desc": "Controlled gain, minimal fat (+250 kcal)"},
        {"col": c3, "icon": "📉", "title": "Lose Weight", "desc": "Fat loss, caloric deficit (-500 kcal)"},
        {"col": c4, "icon": "🧘‍♂️", "title": "Stay Fit", "desc": "Maintenance, overall health (TDEE)"}
    ]
    
    for g in goals:
        with g["col"]:
            st.markdown(f"""
            <div class="goal-card">
                <div class="goal-icon">{g['icon']}</div>
                <div class="goal-title">{g['title']}</div>
                <div class="goal-desc">{g['desc']}</div>
            </div>
            """, unsafe_allow_html=True)
            if st.button(f"Select {g['title']}", key=f"btn_{g['title']}", use_container_width=True):
                st.session_state.onboarding['goal'] = g['title']
                change_page('metrics')
                st.rerun()


# ─── Page 3: Body Metrics ───
def render_metrics():
    st.markdown('<h1 class="main-title">Let\'s get the math right.</h1>', unsafe_allow_html=True)
    st.markdown(f'<p class="sub-title">Goal Selected: <b>{st.session_state.onboarding.get("goal", "")}</b></p>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        with st.container(border=True):
            st.markdown("### Your Raw Data")
            gender = st.selectbox("Biological Sex (For BMR Equation)", ["Male", "Female"])
            age = st.number_input("Age", min_value=12, max_value=120, value=25)
            
            c_h, c_w = st.columns(2)
            with c_h:
                height_cm = st.number_input("Height (cm)", min_value=100.0, max_value=250.0, value=175.0)
            with c_w:
                weight_kg = st.number_input("Current Weight (kg)", min_value=30.0, max_value=250.0, value=70.0)
                
            activity_level = st.selectbox("Activity Level", [
                "Sedentary (Little to no exercise)",
                "Lightly Active (Exercise 1-3 days/week)",
                "Moderately Active (Exercise 3-5 days/week)",
                "Very Active (Hard exercise 6-7 days/week)"
            ])
            
            if st.button("Calculate My Macros"):
                st.session_state.onboarding.update({
                    'gender': gender,
                    'age': age,
                    'height_cm': float(height_cm),
                    'weight_kg': float(weight_kg),
                    'activity_level': activity_level
                })
                change_page('results')
                st.rerun()


# ─── Page 4: Your Daily Blueprint ───
def render_results(conn):
    st.markdown('<h1 class="main-title">Your Daily Blueprint</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-title">Math calculated. Here are your targets.</p>', unsafe_allow_html=True)
    
    data = st.session_state.onboarding
    
    # 1. BMR Calculation (Mifflin-St Jeor)
    bmr = (10 * data['weight_kg']) + (6.25 * data['height_cm']) - (5 * data['age'])
    bmr = bmr + 5 if data['gender'] == "Male" else bmr - 161
    
    # 2. TDEE Calculation
    act_multipliers = {
        "Sedentary (Little to no exercise)": 1.2,
        "Lightly Active (Exercise 1-3 days/week)": 1.375,
        "Moderately Active (Exercise 3-5 days/week)": 1.55,
        "Very Active (Hard exercise 6-7 days/week)": 1.725
    }
    tdee = bmr * act_multipliers[data['activity_level']]
    
    # 3. Goal Adjustments
    goal = data['goal']
    if goal == "Bulk":
        target_cal = tdee + 500
        protein_g_per_kg = 2.0
    elif goal == "Lean Bulk":
        target_cal = tdee + 250
        protein_g_per_kg = 2.2
    elif goal == "Lose Weight":
        target_cal = tdee - 500
        protein_g_per_kg = 2.2
    else: # Stay Fit
        target_cal = tdee
        protein_g_per_kg = 1.6
        
    target_cal = int(target_cal)
    
    # 4. Macros Calculation
    protein_g = int(data['weight_kg'] * protein_g_per_kg)
    fats_g = int((target_cal * 0.25) / 9) # 25% of calories from fat
    carbs_g = int((target_cal - (protein_g * 4) - (fats_g * 9)) / 4)
    fiber_g = 30
    
    # Update state for saving
    data.update({
        'target_calories': target_cal,
        'target_protein': protein_g,
        'target_carbs': carbs_g,
        'target_fats': fats_g,
        'target_fiber': fiber_g
    })
    
    # ─── Display ───
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("🔥 TARGET CALORIES", f"{target_cal} kcal", f"BMR: {int(bmr)} kcal")
    c2.metric("💪 PROTEIN", f"{protein_g} g", "Building blocks")
    c3.metric("🌾 CARBS", f"{carbs_g} g", "Energy source")
    c4.metric("🥑 FATS", f"{fats_g} g", "Hormonal health")
    
    st.markdown('<div class="neon-divider"></div>', unsafe_allow_html=True)
    
    chart_col, info_col = st.columns([1, 1])
    
    with chart_col:
        # Plotly Donut Chart
        labels = ['Protein', 'Carbs', 'Fats']
        values = [protein_g * 4, carbs_g * 4, fats_g * 9]
        colors = ['#00FF88', '#00CC6A', '#1A1D23']
        
        fig = go.Figure(data=[go.Pie(labels=labels, values=values, hole=.6)])
        fig.update_traces(marker=dict(colors=colors, line=dict(color='#0E1117', width=2)),
                          textinfo='label+percent', textfont_size=14, textfont_color="#FAFAFA")
        fig.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            margin=dict(t=0, b=0, l=0, r=0),
            showlegend=False
        )
        st.plotly_chart(fig, use_container_width=True)
        
    with info_col:
        st.markdown("### Nutrition Summary")
        st.info(f"**Goal:** {goal}")
        st.info(f"**TDEE (Maintenance):** {int(tdee)} kcal/day")
        st.info(f"**Daily Fiber Target:** {fiber_g}g")
        
        st.markdown("<br><br>", unsafe_allow_html=True)
        if st.button("💾 Save Profile & Go to Fridge", use_container_width=True):
            save_profile(conn, st.session_state.user_id, data)
            st.success("Profile saved!")
            change_page('main_app')
            st.rerun()
            
        st.markdown('<div class="btn-secondary">', unsafe_allow_html=True)
        if st.button("🔙 Recalculate"):
            change_page('metrics')
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)


# ─── Page 5: Main App (Fridge Scanner) ───
@st.cache_data(ttl=300)
def fetch_all_ingredients(_conn):
    cursor = _conn.cursor(dictionary=True)
    cursor.execute("SELECT ingredient_id, name FROM Ingredients ORDER BY name")
    results = cursor.fetchall()
    cursor.close()
    return results

def find_matching_recipes(conn, selected_ingredient_ids):
    if not selected_ingredient_ids: return []
    cursor = conn.cursor(dictionary=True)
    placeholders = ", ".join(["%s"] * len(selected_ingredient_ids))
    query = f"""
        SELECT r.*,
            COUNT(rm.ingredient_id) AS match_count,
            (SELECT COUNT(*) FROM Recipe_Mapping rm2 WHERE rm2.recipe_id = r.recipe_id) AS total_ingredients
        FROM Recipes r
        JOIN Recipe_Mapping rm ON r.recipe_id = rm.recipe_id
        WHERE rm.ingredient_id IN ({placeholders})
        GROUP BY r.recipe_id
        ORDER BY match_count DESC, r.title ASC
    """
    cursor.execute(query, selected_ingredient_ids)
    results = cursor.fetchall()
    cursor.close()
    return results

def get_recipe_ingredients(conn, recipe_id):
    cursor = conn.cursor(dictionary=True)
    query = """
        SELECT i.name, rm.quantity
        FROM Recipe_Mapping rm
        JOIN Ingredients i ON rm.ingredient_id = i.ingredient_id
        WHERE rm.recipe_id = %s ORDER BY i.name
    """
    cursor.execute(query, (recipe_id,))
    results = cursor.fetchall()
    cursor.close()
    return results

def render_main_app(conn):
    # Sidebar
    with st.sidebar:
        st.markdown('<div class="sidebar-brand"><h1>🏋️ FitFridge</h1></div>', unsafe_allow_html=True)
        st.markdown('<div class="neon-divider"></div>', unsafe_allow_html=True)
        
        stickman_path = os.path.join(os.path.dirname(__file__), "assets", "workout_stickman.png")
        if os.path.exists(stickman_path):
            st.image(stickman_path, use_container_width=True)
            
        st.markdown('<div class="neon-divider"></div>', unsafe_allow_html=True)
        
        ingredients = fetch_all_ingredients(conn)
        ingredient_names = [ing["name"] for ing in ingredients]
        ingredient_map = {ing["name"]: ing["ingredient_id"] for ing in ingredients}

        st.markdown("### 🥬 Fridge Inventory")
        selected_ingredients = st.multiselect("Pick ingredients", options=ingredient_names, default=None, label_visibility="collapsed")
        
        find_btn = st.button("🔍 Find Recipes", use_container_width=True)
        
        st.markdown('<div class="neon-divider"></div>', unsafe_allow_html=True)
        if st.button("🚪 Logout", key="logout"):
            st.session_state.clear()
            st.rerun()

    # Main Area
    st.markdown('<h1 class="main-title">🏋️ FitFridge</h1>', unsafe_allow_html=True)
    
    # Fetch User Profile Targets to compare
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM User_Profiles WHERE user_id = %s", (st.session_state.user_id,))
    profile = cursor.fetchone()
    cursor.close()

    if profile:
        st.markdown(f'<p class="sub-title">Goal: {profile["goal"]} | Target: {profile["target_calories"]} kcal</p>', unsafe_allow_html=True)
    else:
        st.markdown('<p class="sub-title">Select ingredients to find your next meal.</p>', unsafe_allow_html=True)

    if not find_btn or not selected_ingredients:
        # Hero
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if os.path.exists(stickman_path):
                st.image(stickman_path, use_container_width=True)
        st.markdown("""
            <div style="text-align:center; padding: 20px;">
                <h2>Fuel Your Gains 💪</h2>
                <p style="color:#888;">Select the vegetables left in your fridge from the sidebar, and FitFridge will find
                the best high-protein recipes to hit your macros.</p>
            </div>
        """, unsafe_allow_html=True)
    else:
        # Results
        selected_ids = [ingredient_map[name] for name in selected_ingredients]
        recipes = find_matching_recipes(conn, selected_ids)

        if not recipes:
            st.warning("😅 No matching recipes found. Try adding more ingredients.")
        else:
            st.markdown(f"### 🍽️ Found **{len(recipes)}** matching recipes")
            st.markdown('<div class="neon-divider"></div>', unsafe_allow_html=True)

            for recipe in recipes:
                match_pct = int((recipe["match_count"] / recipe["total_ingredients"]) * 100)

                with st.container(border=True):
                    h_col1, h_col2 = st.columns([3, 1])
                    with h_col1:
                        st.markdown(f'<div class="recipe-title">🍳 {recipe["title"]}</div>', unsafe_allow_html=True)
                        st.markdown(f'<span class="recipe-match">✅ {recipe["match_count"]}/{recipe["total_ingredients"]} ingredients ({match_pct}%)</span>', unsafe_allow_html=True)
                    with h_col2:
                        st.markdown(f'<div style="text-align:right; font-size:2rem; font-weight:800; color:#00FF88;">{match_pct}%</div>', unsafe_allow_html=True)

                    st.markdown("")
                    cal_col, prot_col, carb_col, fiber_col = st.columns(4)
                    
                    # Highlight if fits profile
                    cal_delta = ""
                    if profile:
                        if recipe['calories'] > profile['target_calories'] * 0.4:
                            cal_delta = "High Calorie"
                        
                    with cal_col: st.metric("🔥 CALORIES", f"{recipe['calories']:.0f} kcal", cal_delta)
                    with prot_col: st.metric("💪 PROTEIN", f"{recipe['protein_grams']:.1f} g")
                    with carb_col: st.metric("🌾 CARBS", f"{recipe['carb_grams']:.1f} g")
                    with fiber_col: st.metric("🥦 FIBER", f"{recipe['fiber_grams']:.1f} g")

                    recipe_ingredients = get_recipe_ingredients(conn, recipe["recipe_id"])
                    with st.expander("📝 Ingredients & Instructions"):
                        ing_col, inst_col = st.columns([1, 2])
                        with ing_col:
                            for ing in recipe_ingredients:
                                icon = "✅" if ing["name"] in selected_ingredients else "❌"
                                st.markdown(f"- {icon} **{ing['name']}** — {ing['quantity']}")
                        with inst_col:
                            st.markdown(f'<div class="instructions-box">{recipe["instructions"].replace(chr(10), "<br>")}</div>', unsafe_allow_html=True)


# ─── App Runner ───
def main():
    conn = get_db_connection()
    if not conn:
        st.stop()
        
    page = st.session_state.current_page
    
    # Hide sidebar for onboarding
    if page in ['login', 'goals', 'metrics', 'results']:
        st.markdown("""
            <style>
                [data-testid="collapsedControl"] { display: none; }
                section[data-testid="stSidebar"] { display: none !important; }
            </style>
        """, unsafe_allow_html=True)
        
    if page == 'login':
        render_login(conn)
    elif page == 'goals':
        render_goals()
    elif page == 'metrics':
        render_metrics()
    elif page == 'results':
        render_results(conn)
    elif page == 'main_app':
        # Show sidebar
        st.markdown("""
            <style>
                [data-testid="collapsedControl"] { display: block; }
                section[data-testid="stSidebar"] { display: block !important; }
            </style>
        """, unsafe_allow_html=True)
        render_main_app(conn)

if __name__ == "__main__":
    main()
