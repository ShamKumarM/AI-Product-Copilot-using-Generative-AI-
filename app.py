import streamlit as st
import os
from dotenv import load_dotenv
import utils

# Load environment variables
load_dotenv(override=True)

# Configure the Streamlit page
st.set_page_config(page_title="AI Product Copilot", page_icon="🚀", layout="wide")

# Custom CSS and Animated CSS Background
st.markdown("""
<style>
    /* Animated White/Light Gradient Background */
    @keyframes gradientBG {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    .stApp {
        background: linear-gradient(-45deg, #ffffff, #fdfbfb, #f3e9ff, #ffffff);
        background-size: 400% 400%;
        animation: gradientBG 15s ease infinite;
    }
    
    /* Force text colors to be deeply dark for visibility */
    .stApp, .stApp p, .stApp span, .stApp label, .stApp li, .stApp div[data-testid="stMarkdownContainer"] {
        color: #1a0b2e !important;
    }
    
    /* Glassmorphism/Mirror containers */
    .glass-container {
        background: rgba(255, 255, 255, 0.65) !important;
        border-radius: 16px;
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.1);
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        border: 1px solid rgba(255, 255, 255, 0.8);
        padding: 2rem;
        margin-bottom: 2rem;
        color: #1a0b2e !important;
    }
    
    /* Headers styling */
    h1, h2, h3, h4, h5, h6 {
        color: #4a00e0 !important;
        font-family: 'Inter', sans-serif;
    }
    
    /* Sidebar styling with glass effect */
    [data-testid="stSidebar"] {
        background: rgba(255, 255, 255, 0.7) !important;
        backdrop-filter: blur(20px) !important;
        -webkit-backdrop-filter: blur(20px) !important;
        border-right: 1px solid rgba(255, 255, 255, 0.5) !important;
    }
    
    /* Button styling */
    div.stButton > button:first-child {
        background: linear-gradient(90deg, #8e2de2 0%, #4a00e0 100%) !important;
        color: white !important;
        border: none;
        border-radius: 8px;
        padding: 0.6rem 1.2rem;
        font-weight: bold;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(74, 0, 224, 0.3);
    }
    div.stButton > button:first-child:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(74, 0, 224, 0.4);
    }
    
    /* Tabs styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: rgba(255, 255, 255, 0.5) !important;
        border-radius: 8px 8px 0px 0px;
        padding: 10px 20px;
    }
    .stTabs [aria-selected="true"] {
        background-color: rgba(255, 255, 255, 0.9) !important;
        border-bottom-color: transparent !important;
    }
</style>
""", unsafe_allow_html=True)

st.title("🚀 AI Product Copilot")
st.markdown("""
<div class='glass-container'>
    <h3 style='margin-top:0;'>Generative AI Product Requirement Generator</h3>
    <p>Turn your rough ideas into structured, professional product documents in seconds using AI.</p>
</div>
""", unsafe_allow_html=True)

# Sidebar for Inputs
with st.sidebar:
    st.header("✨ Product Details")
    idea = st.text_area("Product Idea", "Build an AI fitness coach for beginners.", height=100)
    industry = st.text_input("Industry", "Health & Fitness")
    audience = st.text_input("Target Audience", "Beginners looking to get fit at home without equipment")
    problem = st.text_area("Problem Statement", "People want to exercise but don't know where to start and can't afford a personal trainer.", height=100)
    
    st.markdown("<br>", unsafe_allow_html=True)
    generate_btn = st.button("Generate Product Docs 🪄", use_container_width=True)
    
    st.markdown("---")
    st.info("💡 Make sure your `GEMINI_API_KEY` is set in the `.env` file before generating.")

if generate_btn:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        try:
            api_key = st.secrets["GEMINI_API_KEY"]
        except Exception:
            pass
            
    if not api_key or api_key == "your_gemini_api_key_here":
        st.error("⚠️ GEMINI_API_KEY is missing or invalid. Please update the `.env` file or Streamlit Secrets.")
    else:
        with st.status("🧠 AI is analyzing your idea and generating documents...", expanded=True) as status:
            try:
                st.write("⏳ Generating Product Requirements Document (PRD)...")
                prd = utils.generate_prd(idea, industry, audience, problem)
                
                st.write("⏳ Generating User Personas...")
                personas = utils.generate_personas(idea, audience)
                
                st.write("⏳ Generating MVP Features...")
                mvp = utils.generate_mvp_features(idea, problem)
                
                st.write("⏳ Prioritizing Features (MoSCoW)...")
                prioritization = utils.generate_prioritization(mvp)
                
                st.write("⏳ Analyzing Competitors...")
                competitors = utils.generate_competitors(idea)
                
                st.write("⏳ Creating Agile Sprint Plan...")
                sprint_plan = utils.generate_sprint_plan(mvp)
                
                status.update(label="✅ All product documents generated successfully!", state="complete", expanded=False)
                
                # Display Results in Tabs
                tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
                    "📄 PRD", "👥 Personas", "⭐ MVP Features", "📊 Prioritization", "🔍 Competitors", "📅 Sprint Plan"
                ])
                
                with tab1:
                    st.markdown("<div class='glass-container'>", unsafe_allow_html=True)
                    st.markdown(prd)
                    st.markdown("</div>", unsafe_allow_html=True)
                    
                with tab2:
                    st.markdown("<div class='glass-container'>", unsafe_allow_html=True)
                    st.markdown(personas)
                    st.markdown("</div>", unsafe_allow_html=True)
                    
                with tab3:
                    st.markdown("<div class='glass-container'>", unsafe_allow_html=True)
                    st.markdown(mvp)
                    st.markdown("</div>", unsafe_allow_html=True)
                    
                with tab4:
                    st.markdown("<div class='glass-container'>", unsafe_allow_html=True)
                    st.markdown(prioritization)
                    st.markdown("</div>", unsafe_allow_html=True)
                    
                with tab5:
                    st.markdown("<div class='glass-container'>", unsafe_allow_html=True)
                    st.markdown(competitors)
                    st.markdown("</div>", unsafe_allow_html=True)
                    
                with tab6:
                    st.markdown("<div class='glass-container'>", unsafe_allow_html=True)
                    st.markdown(sprint_plan)
                    st.markdown("</div>", unsafe_allow_html=True)
                    
            except Exception as e:
                st.error(f"An error occurred while communicating with the AI: {str(e)}")
else:
    st.markdown("""
    <div style='text-align: center; margin-top: 2rem; color: #666;'>
        👈 Enter your product details in the sidebar and click <b>Generate Product Docs</b> to get started.
    </div>
    """, unsafe_allow_html=True)
