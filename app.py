import streamlit as st
import sqlite3
import pandas as pd
from datetime import datetime, timedelta
import plotly.express as px
import plotly.graph_objects as go

# Page configuration
st.set_page_config(
    page_title="Fitness Tracker",
    page_icon="💪",
    layout="wide"
)

# Custom CSS for vibrant, modern theme
st.markdown("""
    <style>
    /* Vibrant gradient background */
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 25%, #f093fb 50%, #4facfe 75%, #00f2fe 100%);
        background-size: 400% 400%;
        animation: gradient 15s ease infinite;
    }
    
    @keyframes gradient {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    /* Hide default Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Main container styling */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    
    /* Title styling */
    .main-title {
        font-size: 3rem;
        font-weight: 800;
        color: white;
        text-align: center;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        margin-bottom: 0.5rem;
        animation: fadeInDown 1s ease;
    }
    
    .subtitle {
        font-size: 1.2rem;
        color: rgba(255,255,255,0.9);
        text-align: center;
        margin-bottom: 2rem;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.2);
    }
    
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    /* Card styling with colored gradients */
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 20px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
        border: 1px solid rgba(255, 255, 255, 0.2);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        margin-bottom: 1rem;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 40px rgba(0, 0, 0, 0.3);
        background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
    }
    
    /* Form styling */
    .stForm {
        background: linear-gradient(135deg, rgba(255, 255, 255, 0.95) 0%, rgba(247, 250, 255, 0.95) 100%);
        padding: 2rem;
        border-radius: 20px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.15);
        backdrop-filter: blur(10px);
        border: 2px solid rgba(255, 255, 255, 0.5);
    }
    
    .stForm label {
        color: #2c3e50 !important;
        font-weight: 600;
    }
    
    /* Input field styling */
    .stTextInput > div > div > input,
    .stNumberInput > div > div > input,
    .stSelectbox > div > div > select,
    .stDateInput > div > div > input {
        background: rgba(255, 255, 255, 0.9);
        border-radius: 10px;
        border: 2px solid rgba(102, 126, 234, 0.3);
        transition: border 0.3s ease;
    }
    
    .stTextInput > div > div > input:focus,
    .stNumberInput > div > div > input:focus,
    .stSelectbox > div > div > select:focus {
        border: 2px solid #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 0.75rem 2rem;
        font-size: 1rem;
        font-weight: 600;
        border-radius: 50px;
        cursor: pointer;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
        width: 100%;
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.6);
        transform: translateY(-2px);
    }
    
    /* Metric styling */
    [data-testid="stMetricValue"] {
        font-size: 2.5rem;
        font-weight: 800;
        color: #ffffff !important;
        text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.2);
    }
    
    [data-testid="stMetricLabel"] {
        font-size: 1.1rem;
        color: #ffffff !important;
        font-weight: 600;
        text-shadow: 1px 1px 2px rgba(0, 0, 0, 0.2);
    }
    
    [data-testid="stMetricDelta"] {
        color: #ffffff !important;
        font-size: 0.9rem;
        opacity: 0.9;
    }
    
    /* Force white text on metric cards */
    .metric-card * {
        color: #ffffff !important;
    }
    
    .metric-card [data-testid="stMetricValue"] {
        color: #ffffff !important;
    }
    
    .metric-card [data-testid="stMetricDelta"] {
        color: #ffffff !important;
    }
    
    .metric-card svg {
        color: #ffffff !important;
    }
    
    /* Chart container */
    .chart-container {
        background: linear-gradient(135deg, rgba(240, 247, 255, 0.95) 0%, rgba(255, 240, 245, 0.95) 100%);
        padding: 1.5rem;
        border-radius: 20px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        backdrop-filter: blur(10px);
        border: 2px solid rgba(255, 255, 255, 0.5);
        margin-bottom: 1rem;
    }
    
    .chart-container h3 {
        color: #2c3e50 !important;
        text-shadow: none !important;
        font-weight: 700;
    }
    
    /* Ensure all text in white containers is dark */
    .element-container, .stMarkdown {
        color: #2c3e50;
    }
    
    /* DataFrame styling */
    .dataframe {
        background: white;
        border-radius: 10px;
    }
    
    /* Tab styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 1rem;
        background: rgba(255, 255, 255, 0.2);
        padding: 0.5rem;
        border-radius: 50px;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: rgba(255, 255, 255, 0.3);
        border-radius: 50px;
        padding: 0.5rem 1.5rem;
        color: white;
        font-weight: 600;
    }
    
    .stTabs [aria-selected="true"] {
        background: white;
        color: #667eea;
    }
    
    /* Success message */
    .stSuccess {
        background: rgba(40, 167, 69, 0.1);
        border-radius: 10px;
        padding: 1rem;
        border-left: 4px solid #28a745;
    }
    
    /* Section headers */
    h1, h2, h3 {
        color: white;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    
    /* Expander styling */
    .streamlit-expanderHeader {
        background: rgba(255, 255, 255, 0.9);
        border-radius: 10px;
        font-weight: 600;
    }
    
    /* Info boxes */
    .stAlert {
        color: #2c3e50 !important;
    }
    
    .stAlert p, .stAlert strong {
        color: #2c3e50 !important;
    }
    
    /* Make sure all markdown text in containers is visible */
    div[data-testid="stMarkdownContainer"] {
        color: #2c3e50;
    }
    
    div[data-testid="stMarkdownContainer"] h3 {
        color: #2c3e50 !important;
        text-shadow: none !important;
    }
    </style>
""", unsafe_allow_html=True)

# Database setup
def init_db():
    """Initialize SQLite database and create table if not exists"""
    conn = sqlite3.connect('fitness_tracker.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS fitness_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            steps INTEGER NOT NULL,
            workout_type TEXT NOT NULL,
            calories INTEGER NOT NULL,
            duration INTEGER NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def add_fitness_entry(date, steps, workout_type, calories, duration):
    """Add a new fitness entry to the database"""
    conn = sqlite3.connect('fitness_tracker.db')
    c = conn.cursor()
    c.execute('''
        INSERT INTO fitness_logs (date, steps, workout_type, calories, duration)
        VALUES (?, ?, ?, ?, ?)
    ''', (date, steps, workout_type, calories, duration))
    conn.commit()
    conn.close()

def get_all_entries():
    """Retrieve all fitness entries from the database"""
    conn = sqlite3.connect('fitness_tracker.db')
    df = pd.read_sql_query("SELECT * FROM fitness_logs ORDER BY date DESC", conn)
    conn.close()
    return df

def get_weekly_data():
    """Get fitness data for the last 7 days"""
    conn = sqlite3.connect('fitness_tracker.db')
    seven_days_ago = (datetime.now() - timedelta(days=7)).strftime('%Y-%m-%d')
    query = f"SELECT * FROM fitness_logs WHERE date >= '{seven_days_ago}' ORDER BY date"
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df

def get_summary_stats():
    """Calculate summary statistics"""
    conn = sqlite3.connect('fitness_tracker.db')
    c = conn.cursor()
    
    # Total steps
    c.execute("SELECT SUM(steps) FROM fitness_logs")
    total_steps = c.fetchone()[0] or 0
    
    # Total calories
    c.execute("SELECT SUM(calories) FROM fitness_logs")
    total_calories = c.fetchone()[0] or 0
    
    # Total workouts
    c.execute("SELECT COUNT(*) FROM fitness_logs")
    total_workouts = c.fetchone()[0] or 0
    
    # Average duration
    c.execute("SELECT AVG(duration) FROM fitness_logs")
    avg_duration = c.fetchone()[0] or 0
    
    conn.close()
    
    return {
        'total_steps': int(total_steps),
        'total_calories': int(total_calories),
        'total_workouts': int(total_workouts),
        'avg_duration': round(avg_duration, 1)
    }

# Initialize database
init_db()

# App header
st.markdown('<h1 class="main-title">💪 Fitness Tracker</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Track your daily fitness journey and achieve your goals!</p>', unsafe_allow_html=True)

# Create tabs
tab1, tab2, tab3 = st.tabs(["📊 Dashboard", "➕ Add Entry", "📋 View Logs"])

# TAB 1: DASHBOARD
with tab1:
    st.markdown("## 📈 Your Fitness Overview")
    
    # Get summary statistics
    stats = get_summary_stats()
    
    # Display metrics in columns
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric(
            label="🚶 Total Steps",
            value=f"{stats['total_steps']:,}",
            delta="Keep walking!"
        )
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric(
            label="🔥 Calories Burned",
            value=f"{stats['total_calories']:,}",
            delta="Great burn!"
        )
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col3:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric(
            label="💪 Total Workouts",
            value=stats['total_workouts'],
            delta="Stay consistent!"
        )
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col4:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric(
            label="⏱️ Avg Duration",
            value=f"{stats['avg_duration']} min",
            delta="Keep it up!"
        )
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Weekly progress section
    st.markdown("## 📅 Weekly Progress")
    weekly_data = get_weekly_data()
    
    if not weekly_data.empty:
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.markdown("### 👣 Steps Over Time")
            
            # Line chart for steps
            fig_steps = px.line(
                weekly_data, 
                x='date', 
                y='steps',
                markers=True,
                title='Daily Steps',
                labels={'steps': 'Steps', 'date': 'Date'}
            )
            fig_steps.update_traces(
                line_color='#667eea',
                marker=dict(size=10, color='#764ba2')
            )
            fig_steps.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#333'),
                showlegend=False,
                hovermode='x unified'
            )
            st.plotly_chart(fig_steps, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col2:
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.markdown("### 🔥 Calories Burned")
            
            # Bar chart for calories
            fig_calories = px.bar(
                weekly_data,
                x='date',
                y='calories',
                title='Daily Calories Burned',
                labels={'calories': 'Calories', 'date': 'Date'},
                color='calories',
                color_continuous_scale=['#f093fb', '#4facfe']
            )
            fig_calories.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#333'),
                showlegend=False,
                hovermode='x unified'
            )
            st.plotly_chart(fig_calories, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        # Workout type distribution
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.markdown("### 🏋️ Workout Distribution")
        
        workout_counts = weekly_data['workout_type'].value_counts()
        fig_pie = px.pie(
            values=workout_counts.values,
            names=workout_counts.index,
            title='Workout Types This Week',
            color_discrete_sequence=px.colors.sequential.RdBu
        )
        fig_pie.update_traces(textposition='inside', textinfo='percent+label')
        fig_pie.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#333')
        )
        st.plotly_chart(fig_pie, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
    else:
        st.info("📊 No data available for the past week. Start logging your fitness activities!")

# TAB 2: ADD ENTRY
with tab2:
    st.markdown("## ➕ Log Your Fitness Activity")
    
    with st.form("fitness_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        
        with col1:
            date = st.date_input(
                "📅 Date",
                value=datetime.now(),
                max_value=datetime.now()
            )
            
            steps = st.number_input(
                "👣 Steps Count",
                min_value=0,
                max_value=100000,
                value=5000,
                step=100
            )
            
            workout_type = st.selectbox(
                "🏋️ Workout Type",
                options=["Cardio", "Strength", "Yoga", "Running", "Cycling", "Swimming", "Walking", "HIIT", "Pilates", "Other"]
            )
        
        with col2:
            calories = st.number_input(
                "🔥 Calories Burned",
                min_value=0,
                max_value=10000,
                value=200,
                step=10
            )
            
            duration = st.number_input(
                "⏱️ Duration (minutes)",
                min_value=0,
                max_value=500,
                value=30,
                step=5
            )
        
        submitted = st.form_submit_button("💾 Save Activity", use_container_width=True)
        
        if submitted:
            add_fitness_entry(
                date=date.strftime('%Y-%m-%d'),
                steps=steps,
                workout_type=workout_type,
                calories=calories,
                duration=duration
            )
            st.success("✅ Fitness activity logged successfully!")
            st.balloons()

# TAB 3: VIEW LOGS
with tab3:
    st.markdown("## 📋 Your Fitness Log History")
    
    all_entries = get_all_entries()
    
    if not all_entries.empty:
        # Display summary
        col1, col2, col3 = st.columns(3)
        with col1:
            st.info(f"📊 **Total Entries:** {len(all_entries)}")
        with col2:
            latest_date = all_entries['date'].iloc[0]
            st.info(f"📅 **Latest Entry:** {latest_date}")
        with col3:
            total_days = all_entries['date'].nunique()
            st.info(f"🗓️ **Active Days:** {total_days}")
        
        st.markdown("---")
        
        # Filter options
        with st.expander("🔍 Filter Options"):
            filter_workout = st.multiselect(
                "Filter by Workout Type",
                options=all_entries['workout_type'].unique(),
                default=all_entries['workout_type'].unique()
            )
        
        # Filter dataframe
        filtered_df = all_entries[all_entries['workout_type'].isin(filter_workout)]
        
        # Display dataframe
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        
        # Format the dataframe for display
        display_df = filtered_df[['date', 'steps', 'workout_type', 'calories', 'duration']].copy()
        display_df.columns = ['Date', 'Steps', 'Workout Type', 'Calories', 'Duration (min)']
        
        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True
        )
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Download option
        csv = display_df.to_csv(index=False)
        st.download_button(
            label="📥 Download Data as CSV",
            data=csv,
            file_name=f"fitness_log_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv",
            use_container_width=True
        )
        
    else:
        st.info("📝 No fitness logs yet. Start by adding your first activity in the 'Add Entry' tab!")

# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: white; text-shadow: 1px 1px 2px rgba(0,0,0,0.3);'>
        <p>💪 Stay Fit, Stay Healthy! | Built with Streamlit for CodeAlpha Internship</p>
    </div>
    """,
    unsafe_allow_html=True
)