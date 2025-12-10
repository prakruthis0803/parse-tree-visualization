#!/usr/bin/env python
# -*- coding: utf-8 -*-

import streamlit as st
import time
from parser_engine import parse_code, tree_to_graphviz
from metrics import ParserMetrics
import matplotlib.pyplot as plt
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Analyzer - Interactive Parser",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Enhanced CSS - Minimal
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
    
    .metric-card {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 8px;
        text-align: center;
        margin: 1rem 0;
        border: 1px solid #dee2e6;
    }
    
    .metric-card h3, .metric-card p {
        color: #2c3e50 !important;
    }
    
    .comparison-table {
        background: white;
        padding: 1.5rem;
        border-radius: 8px;
        margin: 1rem 0;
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
    .stButton button *, .page-header * {
        color: white !important;
    }
    
    .page-header h1, .page-header h2, .page-header h3, .page-header p {
        color: white !important;
    }
    
    /* Fix input text */
    input, textarea {
        color: #2c3e50 !important;
        background-color: white !important;
    }
    
    .stTextInput input {
        color: #2c3e50 !important;
        background-color: white !important;
        border: 2px solid #e0e0e0 !important;
    }
    
    .stTextInput input:focus {
        border-color: #2c3e50 !important;
    }
    
    h1, h2, h3, h4, h5, h6 {
        color: #2c3e50 !important;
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
    
    [data-testid="stMetricValue"] {
        color: #2c3e50;
        font-weight: 700;
    }
    </style>
""", unsafe_allow_html=True)

# Page header
st.markdown("""
    <div class='page-header'>
        <h1 style='margin: 0; font-size: 2.5rem;'>📊 Expression Analyzer</h1>
        <p style='margin: 0.5rem 0 0 0; font-size: 1.2rem; opacity: 0.9;'>
            Compare and analyze multiple expressions
        </p>
    </div>
""", unsafe_allow_html=True)

# Initialize session state for multiple expressions
if 'expressions_list' not in st.session_state:
    st.session_state.expressions_list = []

# Sidebar
with st.sidebar:
    st.markdown("## 🎯 Analyzer Options")
    
    st.markdown("### Add Sample Batches")
    
    if st.button("➕ Add Basic Set", use_container_width=True):
        st.session_state.expressions_list = [
            "a + b",
            "a * b",
            "(a + b)"
        ]
        st.rerun()
    
    if st.button("➕ Add Complex Set", use_container_width=True):
        st.session_state.expressions_list = [
            "a + b * c",
            "(a + b) * c",
            "a * (b + c)",
            "a + b + c"
        ]
        st.rerun()
    
    if st.button("🗑️ Clear All", use_container_width=True):
        st.session_state.expressions_list = []
        st.rerun()
    
    st.markdown("---")
    st.markdown("### 📈 Analysis Features")
    st.markdown("""
        - Batch processing
        - Comparative metrics
        - Visual comparisons
        - Performance analysis
    """)

# Main content
st.markdown("### 📝 Add Expressions to Analyze")

col1, col2 = st.columns([3, 1])
with col1:
    new_expr = st.text_input("Enter expression:", placeholder="e.g., a + b * c")
with col2:
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("➕ Add", use_container_width=True):
        if new_expr and new_expr not in st.session_state.expressions_list:
            st.session_state.expressions_list.append(new_expr.strip())
            st.rerun()

# Display current expressions
if st.session_state.expressions_list:
    st.markdown("### 📋 Expressions to Analyze")
    
    for i, expr in enumerate(st.session_state.expressions_list):
        col1, col2 = st.columns([4, 1])
        with col1:
            st.markdown(f"**{i+1}.** `{expr}`")
        with col2:
            if st.button("🗑️", key=f"remove_{i}"):
                st.session_state.expressions_list.pop(i)
                st.rerun()
    
    st.markdown("---")
    
    # Analyze button
    if st.button("🚀 Analyze All Expressions", use_container_width=True, type="primary"):
        metrics_analyzer = ParserMetrics()
        results = []
        
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        for i, expr in enumerate(st.session_state.expressions_list):
            status_text.text(f"Analyzing: {expr}")
            progress_bar.progress((i + 1) / len(st.session_state.expressions_list))
            
            try:
                start_time = time.time()
                result = parse_code(expr, mode='both')
                parsing_time = time.time() - start_time
                
                if not isinstance(result, str) and result is not None:
                    # Use LMD tree for metrics calculation
                    tree = result.get('lmd') if isinstance(result, dict) else result
                    metrics = metrics_analyzer.calculate_metrics(tree, parsing_time)
                    results.append({
                        'Expression': expr,
                        'Tree Depth': metrics['tree_depth'],
                        'Total Nodes': metrics['total_nodes'],
                        'Operations': metrics['operations'],
                        'Variables': metrics['variables'],
                        'Numbers': metrics['numbers'],
                        'Parsing Time (ms)': metrics['parsing_time_ms']
                    })
                else:
                    st.warning(f"⚠️ Could not parse: {expr}")
            except Exception as e:
                st.warning(f"⚠️ Error analyzing {expr}: {str(e)}")
        
        progress_bar.empty()
        status_text.empty()
        
        if results:
            st.success(f"✅ Analyzed {len(results)} expressions successfully!")
            
            # Create DataFrame
            df = pd.DataFrame(results)
            
            # Display results in tabs
            tab1, tab2, tab3 = st.tabs(["📊 Data Table", "📈 Visualizations", "🏆 Rankings"])
            
            with tab1:
                st.markdown("### 📊 Comparative Analysis Table")
                st.dataframe(df, use_container_width=True, hide_index=True)
                
                # Summary statistics
                st.markdown("### 📉 Summary Statistics")
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.markdown("""
                        <div class='metric-card'>
                            <h3 style='margin: 0;'>Average Depth</h3>
                            <p style='font-size: 2rem; font-weight: 700; margin: 0.5rem 0;'>{:.1f}</p>
                        </div>
                    """.format(df['Tree Depth'].mean()), unsafe_allow_html=True)
                
                with col2:
                    st.markdown("""
                        <div class='metric-card'>
                            <h3 style='margin: 0;'>Average Nodes</h3>
                            <p style='font-size: 2rem; font-weight: 700; margin: 0.5rem 0;'>{:.1f}</p>
                        </div>
                    """.format(df['Total Nodes'].mean()), unsafe_allow_html=True)
                
                with col3:
                    st.markdown("""
                        <div class='metric-card'>
                            <h3 style='margin: 0;'>Average Time</h3>
                            <p style='font-size: 2rem; font-weight: 700; margin: 0.5rem 0;'>{:.2f}ms</p>
                        </div>
                    """.format(df['Parsing Time (ms)'].mean()), unsafe_allow_html=True)
            
            with tab2:
                st.markdown("### 📈 Visual Comparisons")
                
                # Tree Depth Comparison
                fig, ax = plt.subplots(figsize=(10, 5))
                ax.bar(range(len(df)), df['Tree Depth'], color='#2c3e50', alpha=0.8)
                ax.set_xlabel('Expression Index', fontsize=11)
                ax.set_ylabel('Tree Depth', fontsize=11)
                ax.set_title('Tree Depth Comparison', fontsize=13, fontweight='600')
                ax.set_xticks(range(len(df)))
                ax.set_xticklabels([f"Expr {i+1}" for i in range(len(df))])
                ax.grid(axis='y', alpha=0.2, linestyle='--')
                plt.tight_layout()
                st.pyplot(fig)
                
                # Nodes Comparison
                fig, ax = plt.subplots(figsize=(10, 5))
                ax.bar(range(len(df)), df['Total Nodes'], color='#34495e', alpha=0.8)
                ax.set_xlabel('Expression Index', fontsize=11)
                ax.set_ylabel('Total Nodes', fontsize=11)
                ax.set_title('Total Nodes Comparison', fontsize=13, fontweight='600')
                ax.set_xticks(range(len(df)))
                ax.set_xticklabels([f"Expr {i+1}" for i in range(len(df))])
                ax.grid(axis='y', alpha=0.2, linestyle='--')
                plt.tight_layout()
                st.pyplot(fig)
                
                # Parsing Time Comparison
                fig, ax = plt.subplots(figsize=(10, 5))
                ax.bar(range(len(df)), df['Parsing Time (ms)'], color='#27ae60', alpha=0.8)
                ax.set_xlabel('Expression Index', fontsize=11)
                ax.set_ylabel('Parsing Time (ms)', fontsize=11)
                ax.set_title('Parsing Time Comparison', fontsize=13, fontweight='600')
                ax.set_xticks(range(len(df)))
                ax.set_xticklabels([f"Expr {i+1}" for i in range(len(df))])
                ax.grid(axis='y', alpha=0.2, linestyle='--')
                plt.tight_layout()
                st.pyplot(fig)
            
            with tab3:
                st.markdown("### 🏆 Expression Rankings")
                
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown("#### 🌳 Simplest (Lowest Depth)")
                    sorted_depth = df.nsmallest(3, 'Tree Depth')[['Expression', 'Tree Depth']]
                    for i, row in sorted_depth.iterrows():
                        st.markdown(f"**{row['Expression']}** - Depth: {row['Tree Depth']}")
                    
                    st.markdown("#### ⚡ Fastest Parse Time")
                    sorted_time = df.nsmallest(3, 'Parsing Time (ms)')[['Expression', 'Parsing Time (ms)']]
                    for i, row in sorted_time.iterrows():
                        st.markdown(f"**{row['Expression']}** - {row['Parsing Time (ms)']:.2f}ms")
                
                with col2:
                    st.markdown("#### 🌲 Most Complex (Highest Depth)")
                    sorted_complex = df.nlargest(3, 'Tree Depth')[['Expression', 'Tree Depth']]
                    for i, row in sorted_complex.iterrows():
                        st.markdown(f"**{row['Expression']}** - Depth: {row['Tree Depth']}")
                    
                    st.markdown("#### 📦 Most Nodes")
                    sorted_nodes = df.nlargest(3, 'Total Nodes')[['Expression', 'Total Nodes']]
                    for i, row in sorted_nodes.iterrows():
                        st.markdown(f"**{row['Expression']}** - Nodes: {row['Total Nodes']}")
            
            # Export option
            st.markdown("---")
            st.markdown("### 📥 Export Analysis")
            
            csv = df.to_csv(index=False)
            st.download_button(
                label="📊 Download as CSV",
                data=csv,
                file_name="expression_analysis.csv",
                mime="text/csv",
                use_container_width=True,
                key="download_analyzer_csv"
            )

else:
    st.info("👆 Add expressions above to start analyzing!")
    
    st.markdown("""
        <div style='background: white; padding: 2rem; border-radius: 15px; margin-top: 2rem; box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);'>
            <h3>💡 How to Use the Analyzer</h3>
            <ol style='line-height: 2;'>
                <li>Add multiple expressions using the input field above</li>
                <li>Or use the sidebar to add sample batches</li>
                <li>Click "Analyze All Expressions" to process them</li>
                <li>View comparative metrics and visualizations</li>
                <li>Download results as CSV for further analysis</li>
            </ol>
        </div>
    """, unsafe_allow_html=True)
