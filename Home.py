#!/usr/bin/env python
# -*- coding: utf-8 -*-

import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Interactive Parser - Home",
    page_icon="🌳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Enhanced CSS with gradient backgrounds and modern design
st.markdown("""
    <style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');
    
    /* Main app background - minimal */
    .stApp {
        background: #f8f9fa;
        font-family: 'Inter', sans-serif;
    }
    
    /* Content area */
    .main .block-container {
        background: #ffffff;
        padding: 2.5rem;
        border-radius: 12px;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
    }
    
    /* Hero section */
    .hero-section {
        text-align: center;
        padding: 2.5rem 2rem;
        background: #2c3e50;
        border-radius: 12px;
        color: white;
        margin-bottom: 2rem;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
    }
    
    .hero-section h1, .hero-section p {
        color: white !important;
    }
    
    .hero-title {
        font-size: 3rem;
        font-weight: 700;
        margin: 0;
        color: white;
    }
    
    .hero-subtitle {
        font-size: 1.2rem;
        margin-top: 1rem;
        color: rgba(255, 255, 255, 0.9);
    }
    
    /* Feature cards */
    .feature-card {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 8px;
        margin: 1rem 0;
        transition: transform 0.2s ease;
        border: 1px solid #dee2e6;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.08);
    }
    
    .feature-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 3px 8px rgba(0, 0, 0, 0.12);
    }
    
    .feature-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 25px rgba(0, 0, 0, 0.2);
    }
    
    .feature-icon {
        font-size: 3rem;
        margin-bottom: 1rem;
    }
    
    .feature-title {
        font-size: 1.5rem;
        font-weight: 600;
        color: #2c3e50 !important;
        margin-bottom: 0.5rem;
    }
    
    .feature-description {
        color: #555 !important;
        line-height: 1.6;
    }
    
    /* Button styling */
    .stButton > button {
        background: #2c3e50;
        color: white !important;
        border: none;
        border-radius: 6px;
        padding: 0.6rem 1.5rem;
        font-weight: 600;
        transition: background 0.2s ease;
    }
    
    .stButton > button:hover {
        background: #34495e;
    }
    
    /* Info section */
    .info-section {
        background: #e3f2fd;
        padding: 1.5rem;
        border-radius: 8px;
        margin: 2rem 0;
        color: #1565c0;
        border-left: 4px solid #2196f3;
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background: #f8f9fa;
        border-right: 1px solid #dee2e6;
    }
    
    [data-testid="stSidebar"] * {
        color: #2c3e50 !important;
    }
    
    /* Ensure all text is visible */
    p, span, div, label, li {
        color: #2c3e50 !important;
    }
    
    /* Exceptions for white text on dark backgrounds */
    .stButton button *, .hero-section *, .stat-box[style*='background: white'] * {
        color: white !important;
    }
    
    .hero-section h1, .hero-section h2, .hero-section h3, .hero-section p {
        color: white !important;
    }
    
    /* Fix input text */
    input, textarea {
        color: #2c3e50 !important;
    }
    
    /* Stats container */
    .stats-container {
        display: flex;
        justify-content: space-around;
        margin: 2rem 0;
    }
    
    .stat-box {
        text-align: center;
        padding: 1.5rem;
        background: white;
        border-radius: 15px;
        box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
        flex: 1;
        margin: 0 1rem;
    }
    
    .stat-number {
        font-size: 2.5rem;
        font-weight: 700;
        color: #2c3e50 !important;
    }
    
    .stat-label {
        color: #666 !important;
        font-size: 0.9rem;
        margin-top: 0.5rem;
    }
    </style>
""", unsafe_allow_html=True)

# Hero Section
st.markdown("""
    <div class='hero-section'>
        <h1 class='hero-title'>🌳 Interactive Parser</h1>
        <p class='hero-subtitle'>Visualize Parse Trees with Left-Most & Right-Most Derivations</p>
        <p style='margin-top: 1rem; font-size: 1.1rem;'>
            Transform mathematical expressions into beautiful parse trees with step-by-step derivations
        </p>
    </div>
""", unsafe_allow_html=True)

# Welcome message
st.markdown("""
    <div class='info-section'>
        <h2 style='margin-top: 0;'>👋 Welcome!</h2>
        <p style='font-size: 1.1rem; margin: 0;'>
            This powerful tool helps you understand how parsers analyze and evaluate mathematical expressions. 
            Perfect for students, educators, and anyone interested in compiler theory!
        </p>
    </div>
""", unsafe_allow_html=True)

# Features section
st.markdown("<h2 style='text-align: center; color: #2c3e50; margin: 3rem 0 2rem 0;'>✨ Key Features</h2>", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
        <div class='feature-card'>
            <div class='feature-icon'>🔍</div>
            <div class='feature-title'>Parse Tree Visualization</div>
            <div class='feature-description'>
                Generate beautiful parse trees with both Left-Most Derivation (LMD) and 
                Right-Most Derivation (RMD) methods.
            </div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
        <div class='feature-card'>
            <div class='feature-icon'>📊</div>
            <div class='feature-title'>Detailed Analysis</div>
            <div class='feature-description'>
                Get comprehensive metrics including tree depth, node count, 
                and parsing time for performance insights.
            </div>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
        <div class='feature-card'>
            <div class='feature-icon'>🧮</div>
            <div class='feature-title'>Expression Evaluation</div>
            <div class='feature-description'>
                Evaluate expressions with custom variable values and see 
                step-by-step calculation processes.
            </div>
        </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
        <div class='feature-card'>
            <div class='feature-icon'>📥</div>
            <div class='feature-title'>Export Options</div>
            <div class='feature-description'>
                Download parse trees as PNG or SVG images, and export 
                complete analysis reports as text files.
            </div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
        <div class='feature-card'>
            <div class='feature-icon'>⚡</div>
            <div class='feature-title'>Interactive UI</div>
            <div class='feature-description'>
                Clean, modern interface with sample expressions to get started 
                quickly and explore different scenarios.
            </div>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
        <div class='feature-card'>
            <div class='feature-icon'>📝</div>
            <div class='feature-title'>Step-by-Step Derivations</div>
            <div class='feature-description'>
                Follow along with detailed derivation steps for both LMD and RMD 
                to understand the parsing process.
            </div>
        </div>
    """, unsafe_allow_html=True)

# Getting Started section
st.markdown("<h2 style='text-align: center; color: #2c3e50; margin: 3rem 0 2rem 0;'>🚀 Getting Started</h2>", unsafe_allow_html=True)

st.markdown("""
    <div style='background: white; padding: 2rem; border-radius: 15px; box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);'>
        <ol style='font-size: 1.1rem; line-height: 2; color: #2c3e50;'>
            <li><strong>Navigate to the Parser page</strong> using the sidebar</li>
            <li><strong>Enter your expression</strong> or click a sample expression</li>
            <li><strong>Define variable values</strong> (optional for evaluation)</li>
            <li><strong>Click "Parse Expression"</strong> to generate trees</li>
            <li><strong>Explore visualizations</strong> and download results</li>
        </ol>
    </div>
""", unsafe_allow_html=True)

# Quick stats
st.markdown("<h2 style='text-align: center; color: #2c3e50; margin: 3rem 0 2rem 0;'>📈 Capabilities</h2>", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
        <div class='stat-box'>
            <div class='stat-number'>∞</div>
            <div class='stat-label'>Expressions</div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
        <div class='stat-box'>
            <div class='stat-number'>2</div>
            <div class='stat-label'>Derivation Methods</div>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
        <div class='stat-box'>
            <div class='stat-number'>3</div>
            <div class='stat-label'>Operators (+, -, *)</div>
        </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
        <div class='stat-box'>
            <div class='stat-number'>3</div>
            <div class='stat-label'>Export Formats</div>
        </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("""
    <div style='text-align: center; padding: 2rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                border-radius: 15px; color: white; margin-top: 3rem;'>
        <h3 style='margin: 0; color: white;'>Ready to start parsing?</h3>
        <p style='margin: 1rem 0; color: white;'>Navigate to the <strong>Parser</strong> or <strong>Analyzer</strong> page to begin!</p>
    </div>
""", unsafe_allow_html=True)
