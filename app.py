#!/usr/bin/env python
# -*- coding: utf-8 -*-

import streamlit as st
import time
from parser_engine import parse_code, tree_to_graphviz, get_lmd_steps, get_rmd_steps
from code_generator import CodeGenerator
from evaluator import ExpressionEvaluator
from metrics import ParserMetrics

def main():
    # Page configuration
    st.set_page_config(
        page_title="Interactive Parser",
        page_icon="🌳",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Custom CSS for clean interface
    st.markdown("""
        <style>
        /* Import Google Fonts */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');
        
        /* Main app background */
        .stApp {
            background: #f8f9fa;
            font-family: 'Inter', sans-serif;
            color: #212529;
        }
        
        /* Content area */
        .main .block-container {
            background: #ffffff;
            padding: 2rem;
            border-radius: 10px;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
        }
        
        /* Ensure all text is dark */
        p, span, div, label {
            color: #212529 !important;
        }
        
        /* Main title styling */
        .main-title {
            color: #2c3e50;
            font-size: 2.5rem;
            font-weight: 700;
            text-align: center;
            padding: 1rem 0;
            border-bottom: 3px solid #3498db;
            margin-bottom: 1rem;
        }
        
        /* Card styling */
        .custom-card {
            background: #f8f9fa;
            padding: 1.5rem;
            border-radius: 8px;
            border: 1px solid #dee2e6;
            margin: 1rem 0;
        }
        
        /* Section headers */
        .section-header {
            background: #3498db;
            color: white;
            padding: 1rem;
            border-radius: 6px;
            margin: 1.5rem 0 1rem 0;
            font-weight: 600;
            text-align: center;
        }
        
        /* Success box styling */
        .success-box {
            background: #d4edda;
            color: #155724;
            padding: 1rem;
            border-radius: 6px;
            border-left: 4px solid #28a745;
            margin: 1rem 0;
            font-weight: 500;
        }
        
        @keyframes slideIn {
            from { opacity: 0; transform: translateX(-20px); }
            to { opacity: 1; transform: translateX(0); }
        }
        
        /* Info boxes */
        .info-box {
            background: #e7f3ff;
            color: #004085;
            padding: 1rem;
            border-radius: 6px;
            margin: 0.5rem 0;
            font-weight: 400;
            border-left: 4px solid #3498db;
        }
        
        /* Metric styling */
        [data-testid="stMetricValue"] {
            font-size: 2rem;
            font-weight: 700;
            color: #2c3e50;
        }
        
        [data-testid="stMetricLabel"] {
            font-weight: 500;
            color: #6c757d;
            font-size: 0.9rem;
        }
        
        /* Button styling */
        .stButton > button {
            background: #3498db;
            color: white;
            border: none;
            border-radius: 6px;
            padding: 0.6rem 1.5rem;
            font-weight: 600;
            font-size: 1rem;
            transition: background 0.2s ease;
        }
        
        .stButton > button:hover {
            background: #2980b9;
        }
        
        /* Download button styling */
        .stDownloadButton > button {
            background: #28a745;
            color: white;
            border: none;
            border-radius: 6px;
            padding: 0.5rem 1.2rem;
            font-weight: 500;
            transition: background 0.2s ease;
        }
        
        .stDownloadButton > button:hover {
            background: #218838;
        }
        
        /* Input styling */
        .stTextArea textarea {
            border: 1px solid #ced4da;
            border-radius: 6px;
            font-family: 'Inter', sans-serif;
            font-size: 0.95rem;
            transition: border-color 0.2s ease;
        }
        
        .stTextArea textarea:focus {
            border-color: #3498db;
            box-shadow: 0 0 0 2px rgba(52, 152, 219, 0.1);
        }
        
        /* Code block styling */
        code {
            background: #f4f4f4 !important;
            color: #212529 !important;
            padding: 0.2rem 0.6rem;
            border-radius: 4px;
            font-weight: 400;
            border-left: 3px solid #3498db;
        }
        
        .stCodeBlock {
            background: #f8f9fa !important;
            border-left: 3px solid #3498db;
            border-radius: 6px;
        }
        
        .stCodeBlock code {
            color: #212529 !important;
        }
        
        /* Fix for code blocks in steps */
        pre {
            background: #f8f9fa !important;
            border-left: 3px solid #3498db;
            border-radius: 6px;
            padding: 1rem !important;
        }
        
        pre code {
            color: #212529 !important;
            background: transparent !important;
        }
        
        /* Sidebar styling */
        [data-testid="stSidebar"] {
            background: #f8f9fa;
            border-right: 1px solid #dee2e6;
        }
        
        [data-testid="stSidebar"] .css-1d391kg {
            color: #212529;
        }
        
        /* Headers */
        h1, h2, h3 {
            font-family: 'Inter', sans-serif;
            font-weight: 600;
            color: #2c3e50;
        }
        
        h2 {
            color: #2c3e50;
            margin-top: 1.5rem;
            border-bottom: 2px solid #e9ecef;
            padding-bottom: 0.5rem;
        }
        
        h3 {
            color: #495057;
        }
        
        /* Tabs styling */
        .stTabs [data-baseweb="tab-list"] {
            gap: 4px;
        }
        
        .stTabs [data-baseweb="tab"] {
            background: #e9ecef;
            color: #495057;
            border-radius: 4px;
            font-weight: 500;
        }
        
        /* Progress bar */
        .stProgress > div > div {
            background: #3498db;
        }
        
        /* Expander */
        .streamlit-expanderHeader {
            background: #f8f9fa;
            border: 1px solid #dee2e6;
            border-radius: 6px;
            font-weight: 500;
        }
        
        /* Scrollbar */
        ::-webkit-scrollbar {
            width: 8px;
        }
        
        ::-webkit-scrollbar-track {
            background: #f8f9fa;
        }
        
        ::-webkit-scrollbar-thumb {
            background: #adb5bd;
            border-radius: 4px;
        }
        
        ::-webkit-scrollbar-thumb:hover {
            background: #6c757d;
        }
            border-radius: 10px;
        }
        
        ::-webkit-scrollbar-thumb:hover {
            background: #495057;
        }
        </style>
    """, unsafe_allow_html=True)
    
    # Simple title
    st.markdown('<p class="main-title">🌳 Interactive Parser</p>', unsafe_allow_html=True)
    
    # Add a clean description
    st.markdown("""
        <div style='background: #e7f3ff; 
                    padding: 1.5rem; border-radius: 8px; color: #004085; text-align: center; 
                    margin-bottom: 2rem; border-left: 4px solid #3498db;'>
            <h3 style='color: #004085; margin: 0; font-size: 1.3rem;'>Visualize Parse Trees with LMD & RMD</h3>
            <p style='margin: 0.8rem 0 0 0; font-size: 1rem;'>
                Enter your expression and see how parsers analyze mathematical expressions
            </p>
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    # Initialize session state for expression input and variables
    if 'expression_input' not in st.session_state:
        st.session_state.expression_input = ''
    if 'variables_input' not in st.session_state:
        st.session_state.variables_input = ''
    
    # Initialize components
    evaluator = ExpressionEvaluator()
    metrics_analyzer = ParserMetrics()
    
    # Clean Sidebar
    with st.sidebar:
        st.markdown("<h2 style='color: #2c3e50; margin-bottom: 1rem;'>📚 Guide</h2>", unsafe_allow_html=True)
        
        st.markdown("### Sample Expressions")
        st.markdown("Click to try:")
        
        if st.button("Simple: a + b", use_container_width=True):
            st.session_state.expression_input = "a + b"
            st.session_state.variables_input = "a=5\nb=3"
            st.rerun()
        if st.button("With Multiply: a + b * c", use_container_width=True):
            st.session_state.expression_input = "a + b * c"
            st.session_state.variables_input = "a=2\nb=3\nc=4"
            st.rerun()
        if st.button("With Parentheses: (a + b) * c", use_container_width=True):
            st.session_state.expression_input = "(a + b) * c"
            st.session_state.variables_input = "a=1\nb=2\nc=3"
            st.rerun()
        if st.button("Complex: a + b * (c + d)", use_container_width=True):
            st.session_state.expression_input = "a + b * (c + d)"
            st.session_state.variables_input = "a=1\nb=2\nc=3\nd=4"
            st.rerun()
        
        st.markdown("---")
        st.markdown("### Quick Tips")
        
        st.info("💡 Use parentheses () to control order of operations")
        st.info("⚡ Variables can be any letter (a-z)")
        st.info("✓ Supported operators: +, -, *")
        
        st.markdown("""
            <div style='background: rgba(255,255,255,0.1); padding: 1rem; border-radius: 10px; 
                        margin: 0.5rem 0; border-left: 4px solid white;'>
                <p style='color: white; margin: 0;'><b>🔢 Operators:</b> +, -, * supported</p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        st.markdown("<h3 style='color: white;'>✨ Features</h3>", unsafe_allow_html=True)
        
        features = [
            "✅ Left-Most Derivation (LMD)",
            "✅ Right-Most Derivation (RMD)",
            "✅ Step-by-step evaluation",
            "✅ Tree metrics analysis",
            "✅ Export as PNG/SVG"
        ]
        
        for feature in features:
            st.markdown(f"""
                <div style='background: rgba(255,255,255,0.15); padding: 0.8rem; 
                            border-radius: 8px; margin: 0.3rem 0;'>
                    <p style='color: white; margin: 0; font-weight: 500;'>{feature}</p>
                </div>
            """, unsafe_allow_html=True)

    # Main input area
    st.markdown("""
        <div class='section-header'>
            <h2 style='color: white; margin: 0; font-size: 1.8rem;'>📝 Step 1: Enter Your Expression</h2>
        </div>
    """, unsafe_allow_html=True)

    # Create two columns for input
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
            <div class='info-box'>
                📝 <b>Enter your mathematical expression</b><br>
                Example: a + b * (c + 2)
            </div>
        """, unsafe_allow_html=True)
        code_input = st.text_area(
            "Expression:",
            value=st.session_state.expression_input,
            placeholder="Type your expression here...",
            height=100,
            key="expression_input",
            help="Use variables (a-z) and operators (+, -, *)",
            label_visibility="collapsed"
        )

    with col2:
        st.markdown("""
            <div class='info-box'>
                📊 <b>Define variable values</b><br>
                One variable per line (e.g., a=5)
            </div>
        """, unsafe_allow_html=True)
        vars_input = st.text_area(
            "Variables:",
            value=st.session_state.variables_input,
            placeholder="a=1\nb=2\nc=3",
            height=100,
            key="variables_input",
            help="Enter each variable assignment on a new line",
            label_visibility="collapsed"
        )
    
    # Process variable assignments
    if vars_input:
        # Clear previous variables
        evaluator.clear()
        # Split by newlines and process each variable assignment
        valid_assignments = []
        
        for line in vars_input.strip().split('\n'):
            line = line.strip()
            if line and '=' in line:
                try:
                    name, value = [part.strip() for part in line.split('=', 1)]
                    if name.isalpha():  # Ensure variable name contains only letters
                        evaluator.set_variable(name, float(value))
                        valid_assignments.append(f"{name} = {value}")
                    else:
                        st.warning(f"Variable name must contain only letters: {name}")
                except ValueError:
                    st.warning(f"Invalid value in assignment: {line}")
        
        if valid_assignments:
            st.markdown(f"""
                <div style='background: #d4edda; 
                            color: #155724; padding: 1rem; border-radius: 6px; margin: 1rem 0; border-left: 4px solid #28a745;'>
                    ✅ <b>Variables set:</b> {", ".join(valid_assignments)}
                </div>
            """, unsafe_allow_html=True)

    # Clean up the expression input
    if code_input:
        code_input = code_input.strip()

    # Colorful Parse Button
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        parse_button = st.button("🚀 Parse Expression", use_container_width=True, type="primary")

    if parse_button:
        if not code_input:
            st.error("Please enter an expression to parse")
        else:
            start_time = time.time()
            result = parse_code(code_input, mode='both')
            parsing_time = time.time() - start_time
            
            if isinstance(result, str):
                st.error(f"❌ Parsing error: {result}")
            else:
                st.markdown("""
                    <div class='success-box'>
                        ✅ Parsing Successful! Parse trees visualized below.
                    </div>
                """, unsafe_allow_html=True)
                
                # Display LMD Parse Tree
                st.markdown("""
                    <div style='background: #3498db; 
                                padding: 1rem; border-radius: 6px; margin: 1.5rem 0 1rem 0;'>
                        <h2 style='color: white; margin: 0; font-size: 1.5rem;'>🌲 Left-Most Derivation (LMD) Parse Tree</h2>
                    </div>
                """, unsafe_allow_html=True)
                dot_lmd = tree_to_graphviz(result['lmd'])
                st.graphviz_chart(dot_lmd.source)
                
                # Add download button for LMD tree
                lmd_image = dot_lmd.pipe(format='png')
                st.download_button(
                    label="📥 Download LMD Parse Tree (PNG)",
                    data=lmd_image,
                    file_name=f"lmd_parse_tree_{code_input.replace(' ', '_')[:20]}.png",
                    mime="image/png"
                )

                # Show LMD steps in a nicer format
                st.markdown("**LMD Derivation Steps:**")
                lmd_steps = get_lmd_steps(result['lmd'])
                for i, step in enumerate(lmd_steps):
                    st.code(f"Step {i+1}: {step}")
                
                st.markdown("---")  # Separator
                
                # Display RMD Parse Tree
                st.markdown("""
                    <div style='background: #e74c3c; 
                                padding: 1rem; border-radius: 6px; margin: 1.5rem 0 1rem 0;'>
                        <h2 style='color: white; margin: 0; font-size: 1.5rem;'>🌳 Right-Most Derivation (RMD) Parse Tree</h2>
                    </div>
                """, unsafe_allow_html=True)
                dot_rmd = tree_to_graphviz(result['rmd'])
                st.graphviz_chart(dot_rmd.source)
                
                # Add download button for RMD tree
                rmd_image = dot_rmd.pipe(format='png')
                st.download_button(
                    label="📥 Download RMD Parse Tree (PNG)",
                    data=rmd_image,
                    file_name=f"rmd_parse_tree_{code_input.replace(' ', '_')[:20]}.png",
                    mime="image/png"
                )

                # Show RMD steps in a nicer format
                st.markdown("**RMD Derivation Steps:**")
                rmd_steps = get_rmd_steps(result['rmd'])
                for i, step in enumerate(rmd_steps):
                    st.code(f"Step {i+1}: {step}")
                
                # Show metrics
                st.markdown("---")
                st.markdown("""
                    <div style='background: #17a2b8; 
                                padding: 1rem; border-radius: 6px; margin: 1.5rem 0 1rem 0;'>
                        <h2 style='color: white; margin: 0; font-size: 1.5rem;'>📊 Parse Tree Metrics</h2>
                    </div>
                """, unsafe_allow_html=True)
                metrics = metrics_analyzer.calculate_metrics(result['lmd'], parsing_time)
                
                col1, col2 = st.columns(2)
                with col1:
                    st.metric("🌳 Tree Depth", metrics['tree_depth'])
                    st.metric("📦 Total Nodes", metrics['total_nodes'])
                    st.metric("⚙️ Operations", metrics['operations'])
                with col2:
                    st.metric("🔤 Variables", metrics['variables'])
                    st.metric("🔢 Numbers", metrics['numbers'])
                    st.metric("⏱️ Parsing Time", f"{metrics['parsing_time_ms']}ms")
                
                # Show expression evaluation
                st.markdown("---")
                st.markdown("""
                    <div style='background: #28a745; 
                                padding: 1rem; border-radius: 6px; margin: 1.5rem 0 1rem 0;'>
                        <h2 style='color: white; margin: 0; font-size: 1.5rem;'>🧮 Expression Evaluation</h2>
                    </div>
                """, unsafe_allow_html=True)
                
                # Initialize variables for evaluation results
                value = None
                steps = []
                evaluation_successful = False
                
                try:
                    # First validate that all required variables are present
                    undefined_vars = evaluator.validate_tree(result['lmd'])
                    if undefined_vars:
                        st.error(f"Undefined variables: {', '.join(undefined_vars)}")
                        st.info("Please define all variables used in the expression.")
                    else:
                        # Show the values being used
                        st.info("Using variables:")
                        for var, val in evaluator.variables.items():
                            st.code(f"{var} = {val}")
                        
                        value, steps = evaluator.evaluate(result['lmd'])
                        evaluation_successful = True
                        st.success(f"Result: {value:.2f}")
                        
                        # Show the evaluation steps
                        st.markdown("**Evaluation steps:**")
                        for i, step in enumerate(steps, 1):
                            st.markdown(f"{i}. {step}")
                except Exception as e:
                    st.error(f"Evaluation error: {str(e)}")
                    st.info("Make sure all variables are defined and the expression is valid.")
                
                # Export section
                st.markdown("---")
                st.markdown("""
                    <div style='background: #6c757d; 
                                padding: 1rem; border-radius: 6px; margin: 1.5rem 0 1rem 0;'>
                        <h2 style='color: white; margin: 0; font-size: 1.5rem;'>📤 Export Options</h2>
                    </div>
                """, unsafe_allow_html=True)
                
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    # Download LMD as SVG
                    lmd_svg = dot_lmd.pipe(format='svg').decode('utf-8')
                    st.download_button(
                        label="📊 Download LMD (SVG)",
                        data=lmd_svg,
                        file_name=f"lmd_tree.svg",
                        mime="image/svg+xml"
                    )
                
                with col2:
                    # Download RMD as SVG
                    rmd_svg = dot_rmd.pipe(format='svg').decode('utf-8')
                    st.download_button(
                        label="📊 Download RMD (SVG)",
                        data=rmd_svg,
                        file_name=f"rmd_tree.svg",
                        mime="image/svg+xml"
                    )
                
                with col3:
                    # Download complete analysis as text
                    variables_section = chr(10).join([f"  {var} = {val}" for var, val in evaluator.variables.items()]) if evaluator.variables else "  None defined"
                    
                    if evaluation_successful and value is not None:
                        result_section = f"Result: {value:.2f}"
                        steps_section = chr(10).join([f"  {i}. {step}" for i, step in enumerate(steps, 1)])
                    else:
                        result_section = "Result: Not evaluated (missing variable definitions)"
                        steps_section = "  N/A"
                    
                    analysis_report = f"""PARSE TREE ANALYSIS REPORT
==========================

Expression: {code_input}

Variables:
{variables_section}

{result_section}

Evaluation Steps:
{steps_section}

Parse Tree Metrics:
  Tree Depth: {metrics['tree_depth']}
  Total Nodes: {metrics['total_nodes']}
  Operations: {metrics['operations']}
  Parsing Time: {metrics['parsing_time_ms']}ms
"""
                    st.download_button(
                        label="📄 Download Report",
                        data=analysis_report,
                        file_name=f"analysis_report.txt",
                        mime="text/plain"
                    )

if __name__ == "__main__":
    main()