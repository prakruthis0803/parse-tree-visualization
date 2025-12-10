#!/usr/bin/env python
# -*- coding: utf-8 -*-

import streamlit as st
import time
from parser_engine import parse_code, tree_to_graphviz, get_lmd_steps, get_rmd_steps
from evaluator import ExpressionEvaluator
from metrics import ParserMetrics

# Page configuration
st.set_page_config(
    page_title="Parser - Interactive Parser",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Enhanced CSS with gradient backgrounds
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');
    
    .stApp {
        background: #f8f9fa;
        font-family: 'Inter', sans-serif;
    }
    
    .main .block-container {
        background: #ffffff;
        padding: 2.5rem;
        border-radius: 12px;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
    }
    
    .page-header {
        background: #2c3e50;
        padding: 2rem;
        border-radius: 8px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    .page-header h1, .page-header p {
        color: white !important;
    }
    
    .section-header {
        background: #34495e;
        padding: 1rem;
        border-radius: 6px;
        color: white;
        text-align: center;
        margin: 2rem 0 1.5rem 0;
    }
    
    .section-header h2 {
        color: white !important;
    }
    
    .info-box {
        background: #e3f2fd;
        padding: 1rem;
        border-radius: 6px;
        margin: 1rem 0;
        border-left: 4px solid #2196f3;
        color: #1565c0;
    }
    
    .success-box {
        background: #e8f5e9;
        padding: 1rem;
        border-radius: 6px;
        border-left: 4px solid #4caf50;
        margin: 1.5rem 0;
        color: #2e7d32;
    }
    
    .stButton > button {
        background: #2c3e50;
        color: white !important;
        border: none;
        border-radius: 6px;
        padding: 0.7rem 1.5rem;
        font-weight: 600;
        transition: background 0.2s ease;
    }
    
    .stButton > button:hover {
        background: #34495e;
    }
    
    .stDownloadButton > button {
        background: #27ae60;
        color: white !important;
        border: none;
        border-radius: 6px;
        padding: 0.6rem 1.2rem;
        font-weight: 600;
        transition: background 0.2s ease;
    }
    
    .stDownloadButton > button:hover {
        background: #229954;
    }
    
    .stTextArea textarea {
        border: 2px solid #e0e0e0;
        border-radius: 12px;
        font-family: 'Inter', monospace;
        font-size: 1rem;
        padding: 1rem;
        transition: all 0.3s ease;
        color: #2c3e50 !important;
        background: white !important;
    }
    
    .stTextArea textarea:focus {
        border-color: #2c3e50;
        box-shadow: 0 0 0 3px rgba(44, 62, 80, 0.1);
    }
    
    [data-testid="stMetricValue"] {
        font-size: 2.5rem;
        font-weight: 700;
        color: #2c3e50 !important;
    }
    
    [data-testid="stMetricLabel"] {
        color: #666 !important;
    }
    
    code {
        background: #f5f5f5 !important;
        color: #2c3e50 !important;
        padding: 0.5rem 1rem !important;
        border-radius: 8px !important;
        border-left: 4px solid #2c3e50 !important;
    }
    
    pre {
        background: #f5f5f5 !important;
        color: #2c3e50 !important;
        border-left: 4px solid #2c3e50 !important;
    }
    
    pre code {
        color: #2c3e50 !important;
    }
    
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
    .stButton button *, .page-header *, .section-header *, .stDownloadButton button * {
        color: white !important;
    }
    
    /* Fix input text */
    input, textarea {
        color: #2c3e50 !important;
    }
    
    h1, h2, h3, h4, h5, h6 {
        color: #2c3e50 !important;
    }
    
    /* Exception for headers in dark sections */
    .page-header h1, .page-header h2, .page-header h3, .page-header p,
    .section-header h1, .section-header h2, .section-header h3, .section-header p {
        color: white !important;
    }
    
    .sample-btn {
        background: rgba(255, 255, 255, 0.2);
        backdrop-filter: blur(10px);
        border-radius: 10px;
        padding: 0.8rem;
        margin: 0.5rem 0;
        transition: all 0.3s ease;
    }
    
    .sample-btn:hover {
        background: rgba(255, 255, 255, 0.3);
        transform: translateX(5px);
    }
    </style>
""", unsafe_allow_html=True)

# Page header
st.markdown("""
    <div class='page-header'>
        <h1 style='margin: 0; font-size: 2.5rem;'>🔍 Expression Parser</h1>
        <p style='margin: 0.5rem 0 0 0; font-size: 1.2rem; opacity: 0.9;'>
            Parse and visualize mathematical expressions
        </p>
    </div>
""", unsafe_allow_html=True)

# Initialize session state
if 'expression_input' not in st.session_state:
    st.session_state.expression_input = ''
if 'variables_input' not in st.session_state:
    st.session_state.variables_input = ''
if 'parse_result' not in st.session_state:
    st.session_state.parse_result = None
if 'parsing_time' not in st.session_state:
    st.session_state.parsing_time = 0

# Initialize components
evaluator = ExpressionEvaluator()
metrics_analyzer = ParserMetrics()

# Sidebar
with st.sidebar:
    st.markdown("## 📚 Sample Expressions")
    st.markdown("Click to try:")
    
    if st.button("🔹 Simple: a + b", use_container_width=True):
        st.session_state.expression_input = "a + b"
        st.session_state.variables_input = "a=5\nb=3"
        st.rerun()
    if st.button("🔸 With Multiply: a + b * c", use_container_width=True):
        st.session_state.expression_input = "a + b * c"
        st.session_state.variables_input = "a=2\nb=3\nc=4"
        st.rerun()
    if st.button("🔹 With Parentheses: (a + b) * c", use_container_width=True):
        st.session_state.expression_input = "(a + b) * c"
        st.session_state.variables_input = "a=1\nb=2\nc=3"
        st.rerun()
    if st.button("🔸 Complex: a + b * (c + d)", use_container_width=True):
        st.session_state.expression_input = "a + b * (c + d)"
        st.session_state.variables_input = "a=1\nb=2\nc=3\nd=4"
        st.rerun()
    
    st.markdown("---")
    st.markdown("## 💡 Quick Tips")
    st.markdown("""
        - Use parentheses () for order control
        - Variables: any letter (a-z)
        - Operators: +, -, *
        - Numbers: integers or decimals
    """)

# Input section
st.markdown("""
    <div class='section-header'>
        <h2 style='margin: 0; color: white;'>📝 Enter Your Expression</h2>
    </div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
        <div class='info-box'>
            <strong>📝 Mathematical Expression</strong><br>
            Enter your expression using variables and operators
        </div>
    """, unsafe_allow_html=True)
    code_input = st.text_area(
        "Expression:",
        value=st.session_state.expression_input,
        placeholder="e.g., a + b * (c + 2)",
        height=120,
        key="expression_input",
        label_visibility="collapsed"
    )

with col2:
    st.markdown("""
        <div class='info-box'>
            <strong>📊 Variable Values</strong><br>
            Define values for your variables (one per line)
        </div>
    """, unsafe_allow_html=True)
    vars_input = st.text_area(
        "Variables:",
        value=st.session_state.variables_input,
        placeholder="a=1\nb=2\nc=3",
        height=120,
        key="variables_input",
        label_visibility="collapsed"
    )

# Process variables
if vars_input:
    evaluator.clear()
    valid_assignments = []
    
    for line in vars_input.strip().split('\n'):
        line = line.strip()
        if line and '=' in line:
            try:
                name, value = [part.strip() for part in line.split('=', 1)]
                if name.isalpha():
                    evaluator.set_variable(name, float(value))
                    valid_assignments.append(f"{name} = {value}")
            except ValueError:
                st.warning(f"⚠️ Invalid value in assignment: {line}")
    
    if valid_assignments:
        st.markdown(f"""
            <div class='success-box'>
                <strong>✅ Variables Set:</strong> {", ".join(valid_assignments)}
            </div>
        """, unsafe_allow_html=True)

# Parse button
col1, col2, col3 = st.columns([1, 1, 1])
with col2:
    parse_button = st.button("🚀 Parse Expression", use_container_width=True, type="primary")

if parse_button:
    if not code_input:
        st.error("❌ Please enter an expression to parse")
    else:
        with st.spinner("🔄 Parsing expression..."):
            start_time = time.time()
            result = parse_code(code_input.strip(), mode='both')
            parsing_time = time.time() - start_time
        
        if isinstance(result, str):
            st.error(f"❌ Parsing error: {result}")
            st.session_state.parse_result = None
        else:
            # Store results in session state
            st.session_state.parse_result = result
            st.session_state.parsing_time = parsing_time
            st.markdown("""
                <div class='success-box'>
                    <strong>✅ Parsing Successful!</strong> Parse trees generated below.
                </div>
            """, unsafe_allow_html=True)

# Display results if they exist in session state
if st.session_state.parse_result is not None:
    result = st.session_state.parse_result
    parsing_time = st.session_state.parsing_time
    
    if not parse_button:
        st.markdown("""
            <div class='success-box'>
                <strong>✅ Showing parsed results for:</strong> {}</div>
        """.format(code_input.strip()), unsafe_allow_html=True)
    
    # Tabs for better organization
    tab1, tab2, tab3, tab4 = st.tabs(["🌲 LMD Tree", "🌳 RMD Tree", "📊 Metrics", "🧮 Evaluation"])
    
    with tab1:
        st.markdown("### Left-Most Derivation (LMD) Parse Tree")
        dot_lmd = tree_to_graphviz(result['lmd'])
        st.graphviz_chart(dot_lmd.source)
        
        col1, col2 = st.columns(2)
        with col1:
            lmd_image = dot_lmd.pipe(format='png')
            st.download_button(
                label="📥 Download as PNG",
                data=lmd_image,
                file_name=f"lmd_tree.png",
                mime="image/png",
                use_container_width=True,
                key="download_lmd_png"
            )
        with col2:
            lmd_svg = dot_lmd.pipe(format='svg').decode('utf-8')
            st.download_button(
                label="📥 Download as SVG",
                data=lmd_svg,
                file_name=f"lmd_tree.svg",
                mime="image/svg+xml",
                use_container_width=True,
                key="download_lmd_svg"
            )
        
        st.markdown("#### 📋 Derivation Steps")
        lmd_steps = get_lmd_steps(result['lmd'])
        for i, step in enumerate(lmd_steps, 1):
            st.code(f"Step {i}: {step}", language="text")
    
    with tab2:
        st.markdown("### Right-Most Derivation (RMD) Parse Tree")
        dot_rmd = tree_to_graphviz(result['rmd'])
        st.graphviz_chart(dot_rmd.source)
        
        col1, col2 = st.columns(2)
        with col1:
            rmd_image = dot_rmd.pipe(format='png')
            st.download_button(
                label="📥 Download as PNG",
                data=rmd_image,
                file_name=f"rmd_tree.png",
                mime="image/png",
                use_container_width=True,
                key="download_rmd_png"
            )
        with col2:
            rmd_svg = dot_rmd.pipe(format='svg').decode('utf-8')
            st.download_button(
                label="📥 Download as SVG",
                data=rmd_svg,
                file_name=f"rmd_tree.svg",
                mime="image/svg+xml",
                use_container_width=True,
                key="download_rmd_svg"
            )
        
        st.markdown("#### 📋 Derivation Steps")
        rmd_steps = get_rmd_steps(result['rmd'])
        for i, step in enumerate(rmd_steps, 1):
            st.code(f"Step {i}: {step}", language="text")
    
    with tab3:
        st.markdown("### 📊 Parse Tree Metrics")
        metrics = metrics_analyzer.calculate_metrics(result['lmd'], parsing_time)
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("🌳 Tree Depth", metrics['tree_depth'])
            st.metric("📦 Total Nodes", metrics['total_nodes'])
        with col2:
            st.metric("⚙️ Operations", metrics['operations'])
            st.metric("🔤 Variables", metrics['variables'])
        with col3:
            st.metric("🔢 Numbers", metrics['numbers'])
            st.metric("⏱️ Parsing Time", f"{metrics['parsing_time_ms']}ms")
    
    with tab4:
        st.markdown("### 🧮 Expression Evaluation")
        
        value = None
        steps = []
        evaluation_successful = False
        
        try:
            undefined_vars = evaluator.validate_tree(result['lmd'])
            if undefined_vars:
                st.error(f"❌ Undefined variables: {', '.join(undefined_vars)}")
                st.info("💡 Please define all variables in the Variables section above.")
            else:
                st.success("✅ All variables defined!")
                
                with st.expander("📋 Variable Values", expanded=True):
                    for var, val in evaluator.variables.items():
                        st.code(f"{var} = {val}")
                
                value, steps = evaluator.evaluate(result['lmd'])
                evaluation_successful = True
                
                st.markdown(f"""
                    <div style='background: #27ae60; 
                                padding: 2rem; border-radius: 12px; text-align: center; color: white; margin: 1.5rem 0;
                                box-shadow: 0 3px 10px rgba(39, 174, 96, 0.3);'>
                        <h2 style='margin: 0; color: white !important;'>Result: {value:.2f}</h2>
                    </div>
                """, unsafe_allow_html=True)
                
                st.markdown("#### 📝 Evaluation Steps")
                for i, step in enumerate(steps, 1):
                    st.markdown(f"**{i}.** {step}")
        except Exception as e:
            st.error(f"❌ Evaluation error: {str(e)}")
    
    # Export all section
    st.markdown("""
        <div class='section-header'>
            <h2 style='margin: 0; color: white;'>📤 Export Complete Report</h2>
        </div>
    """, unsafe_allow_html=True)
    
    variables_section = chr(10).join([f"  {var} = {val}" for var, val in evaluator.variables.items()]) if evaluator.variables else "  None defined"
    
    if evaluation_successful and value is not None:
        result_section = f"Result: {value:.2f}"
        steps_section = chr(10).join([f"  {i}. {step}" for i, step in enumerate(steps, 1)])
    else:
        result_section = "Result: Not evaluated (missing variable definitions)"
        steps_section = "  N/A"
    
    analysis_report = f"""PARSE TREE ANALYSIS REPORT
==========================

Expression: {code_input.strip()}

Variables:
{variables_section}

{result_section}

Evaluation Steps:
{steps_section}

Parse Tree Metrics:
  Tree Depth: {metrics['tree_depth']}
  Total Nodes: {metrics['total_nodes']}
  Operations: {metrics['operations']}
  Variables: {metrics['variables']}
  Numbers: {metrics['numbers']}
  Parsing Time: {metrics['parsing_time_ms']}ms

LMD Steps:
{chr(10).join([f"  {i}. {step}" for i, step in enumerate(lmd_steps, 1)])}

RMD Steps:
{chr(10).join([f"  {i}. {step}" for i, step in enumerate(rmd_steps, 1)])}
"""
    
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        st.download_button(
            label="📄 Download Complete Report",
            data=analysis_report,
            file_name=f"analysis_report.txt",
            mime="text/plain",
            use_container_width=True,
            key="download_complete_report"
        )
