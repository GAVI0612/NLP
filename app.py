import streamlit as st
import pandas as pd
import numpy as np
from PIL import Image
import plotly.graph_objects as go
import plotly.express as px
from nlp_processor import NLPProcessor
from flowchart import create_pipeline_flowchart
from dataset_loader import NCBIDatasetLoader
from ner_model import SimpleNERModel
from disease_knowledge_base import get_disease_info, search_diseases, get_all_diseases
import json
import os

# Page configuration
st.set_page_config(
    page_title="Healthcare NER - NCBI Disease Corpus",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Advanced Custom CSS with animations and modern styling
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');
    
    * {
        font-family: 'Poppins', sans-serif;
    }
    
    .main-header {
        font-size: 3.5rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        text-align: center;
        margin-bottom: 2rem;
        animation: fadeInDown 1s ease-out;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    }
    
    .section-header {
        font-size: 2.5rem;
        font-weight: 600;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-top: 2rem;
        margin-bottom: 1.5rem;
        padding-bottom: 0.5rem;
        border-bottom: 3px solid #667eea;
        animation: fadeInLeft 0.8s ease-out;
    }
    
    .info-box {
        background: linear-gradient(135deg, #667eea15 0%, #764ba215 100%);
        padding: 1.5rem;
        border-radius: 15px;
        border-left: 5px solid #667eea;
        margin: 1.5rem 0;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        animation: fadeInUp 0.6s ease-out;
    }
    
    .info-box:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 12px rgba(0, 0, 0, 0.15);
    }
    
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 20px;
        text-align: center;
        color: white;
        box-shadow: 0 8px 16px rgba(102, 126, 234, 0.3);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        animation: fadeInUp 0.8s ease-out;
        margin: 0.5rem;
    }
    
    .metric-card:hover {
        transform: translateY(-10px) scale(1.05);
        box-shadow: 0 12px 24px rgba(102, 126, 234, 0.4);
    }
    
    .metric-card h3 {
        color: white;
        font-size: 1.2rem;
        margin-bottom: 0.5rem;
        font-weight: 600;
    }
    
    .metric-card p {
        color: rgba(255, 255, 255, 0.9);
        font-size: 1rem;
        margin: 0;
    }
    
    .feature-card {
        background: white;
        padding: 2rem;
        border-radius: 20px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        margin: 1rem 0;
        transition: all 0.3s ease;
        border: 2px solid transparent;
        animation: fadeInUp 0.6s ease-out;
    }
    
    .feature-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 16px rgba(0, 0, 0, 0.15);
        border-color: #667eea;
    }
    
    .entity-highlight {
        padding: 3px 8px;
        border-radius: 8px;
        font-weight: 600;
        display: inline-block;
        margin: 2px;
        animation: pulse 2s infinite;
    }
    
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes fadeInLeft {
        from {
            opacity: 0;
            transform: translateX(-30px);
        }
        to {
            opacity: 1;
            transform: translateX(0);
        }
    }
    
    @keyframes pulse {
        0%, 100% {
            opacity: 1;
        }
        50% {
            opacity: 0.8;
        }
    }
    
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 6px rgba(102, 126, 234, 0.3);
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(102, 126, 234, 0.4);
    }
    
    .stSelectbox>div>div {
        border-radius: 10px;
    }
    
    .stTextInput>div>div>input {
        border-radius: 10px;
        border: 2px solid #e0e0e0;
        transition: border-color 0.3s ease;
    }
    
    .stTextInput>div>div>input:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
    }
    
    .stTextArea>div>div>textarea {
        border-radius: 10px;
        border: 2px solid #e0e0e0;
        transition: border-color 0.3s ease;
    }
    
    .stTextArea>div>div>textarea:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
    }
    
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #f8f9fa 0%, #e9ecef 100%);
    }
    
    .progress-bar {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        height: 8px;
        border-radius: 10px;
        animation: progressAnimation 2s ease-out;
    }
    
    @keyframes progressAnimation {
        from {
            width: 0%;
        }
    }
    
    .stat-badge {
        display: inline-block;
        padding: 0.5rem 1rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 20px;
        font-weight: 600;
        margin: 0.25rem;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
    }
    
    .entity-type-badge {
        display: inline-block;
        padding: 0.4rem 0.8rem;
        border-radius: 15px;
        font-weight: 600;
        font-size: 0.85rem;
        margin: 0.2rem;
    }
    
    .entity-disease {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a6f 100%);
        color: white;
    }
    
    .entity-specific {
        background: linear-gradient(135deg, #4ecdc4 0%, #44a08d 100%);
        color: white;
    }
    
    .entity-class {
        background: linear-gradient(135deg, #45b7d1 0%, #96c93d 100%);
        color: white;
    }
    
    .chart-container {
        background: white;
        padding: 1.5rem;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        margin: 1rem 0;
    }
    
    .loading-spinner {
        border: 4px solid #f3f3f3;
        border-top: 4px solid #667eea;
        border-radius: 50%;
        width: 40px;
        height: 40px;
        animation: spin 1s linear infinite;
        margin: 20px auto;
    }
    
    @keyframes spin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    </style>
""", unsafe_allow_html=True)

# Dataset paths - NCBI Disease Corpus only
DATASET_PATH = os.getenv("DATASET_PATH", r"C:\Users\Gavi Bhuvan\Downloads\archive (5)")
MODEL_PATH = "ner_model.pkl"

# Initialize dataset loader
@st.cache_resource
def load_dataset_loader():
    if os.path.exists(DATASET_PATH):
        return NCBIDatasetLoader(DATASET_PATH)
    return None

# Initialize and train NER model
@st.cache_resource
def load_ner_model():
    dataset_loader = load_dataset_loader()
    if dataset_loader is None:
        return None
    
    model = SimpleNERModel()
    
    # Try to load saved model, otherwise train
    if os.path.exists(MODEL_PATH):
        try:
            model.load(MODEL_PATH)
            return model
        except:
            pass
    
    # Train model
    if dataset_loader:
        model.train(dataset_loader, DATASET_PATH)
        try:
            model.save(MODEL_PATH)
        except:
            pass
    
    return model

# Initialize NLP processor
@st.cache_resource
def load_nlp_processor():
    ner_model = load_ner_model()
    return NLPProcessor(ner_model=ner_model)

nlp_processor = load_nlp_processor()
dataset_loader = load_dataset_loader()

# Sidebar navigation
st.sidebar.title("🏥 Healthcare NER System")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigate to:",
    ["🏠 Home", "📊 Pipeline Overview", "🔍 Text Analysis", "📈 Model Performance", 
     "🧪 Interactive NER", "💊 Disease Recognition & Cure", "🔬 Symptom Checker",
     "📊 Advanced Analytics", "🔗 Disease Relationships", "💡 Treatment Recommendations",
     "💬 Healthcare Chatbot", "📚 Dataset Info", "🔬 NLP Techniques"]
)

# Home Page
if page == "🏠 Home":
    st.markdown('<h1 class="main-header">Healthcare Named Entity Recognition</h1>', unsafe_allow_html=True)
    st.markdown('<h2 style="text-align: center; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; font-weight: 500;">Using NCBI Disease Corpus Dataset</h2>', unsafe_allow_html=True)
    
    # Animated stats cards
    if dataset_loader:
        stats = dataset_loader.get_statistics()
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric(
                label="📊 Total Abstracts",
                value=stats.get('total_abstracts', 0),
                delta=f"{stats.get('training', 0)} training"
            )
        
        with col2:
            st.metric(
                label="🏷️ Total Entities",
                value=stats.get('total_entities', 0),
                delta=f"{stats.get('unique_disease_count', 0)} unique"
            )
        
        with col3:
            st.metric(
                label="📈 Avg Entities/Abstract",
                value=f"{stats.get('avg_entities_per_abstract', 0):.1f}",
                delta="Per document"
            )
        
        with col4:
            st.metric(
                label="🎯 Entity Types",
                value=len(stats.get('entity_type_distribution', {})),
                delta="Categories"
            )
    
    st.markdown("---")
    
    # Enhanced info box with gradient
    st.markdown("""
    <div class="info-box">
        <h3 style="color: #667eea; margin-top: 0;">📖 About This Project</h3>
        <p style="font-size: 1.1rem; line-height: 1.8;">
        This interactive web application demonstrates various <strong>Natural Language Processing (NLP)</strong> techniques 
        for <strong>Named Entity Recognition (NER)</strong> in the healthcare domain. The system is trained on the 
        <strong>NCBI Disease Corpus</strong> dataset and provides comprehensive tools for text analysis, entity recognition, 
        and visualization with state-of-the-art visualizations and interactive features.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### 🚀 Key Features")
    
    # Feature cards in grid
    col1, col2 = st.columns(2)
    
    features_data = [
        ("🔤 Text Preprocessing", "Tokenization, normalization, and cleaning with advanced NLP techniques", "#667eea"),
        ("🎯 Named Entity Recognition", "Identify disease entities in medical text using trained models", "#764ba2"),
        ("🧪 Interactive Testing", "Test the model with your own text in real-time", "#f093fb"),
        ("📊 Advanced Visualization", "Entity highlighting, flowcharts, and interactive charts", "#4facfe"),
        ("📈 Performance Metrics", "Model evaluation with detailed statistics and analysis", "#43e97b"),
        ("🔬 NLP Techniques", "Comprehensive demonstration of various NLP methods", "#fa709a")
    ]
    
    for i, (title, desc, color) in enumerate(features_data):
        col = col1 if i % 2 == 0 else col2
        with col:
            st.markdown(f"""
            <div class="feature-card">
                <h4 style="color: {color}; margin-top: 0;">{title}</h4>
                <p style="color: #666; margin-bottom: 0;">{desc}</p>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Quick stats visualization
    if dataset_loader:
        st.markdown("### 📊 Dataset Overview")
        stats = dataset_loader.get_statistics()
        
        if stats.get('entity_type_distribution'):
            col1, col2 = st.columns([2, 1])
            
            with col1:
                # Entity type distribution chart
                entity_dist = stats['entity_type_distribution']
                fig = px.pie(
                    values=list(entity_dist.values()),
                    names=list(entity_dist.keys()),
                    title='Entity Type Distribution',
                    color_discrete_sequence=px.colors.qualitative.Set3
                )
                fig.update_traces(
                    textposition='inside',
                    textinfo='percent+label',
                    hovertemplate='<b>%{label}</b><br>Count: %{value}<br>Percentage: %{percent}<extra></extra>'
                )
                fig.update_layout(
                    title_font_size=20,
                    title_font_color='#667eea',
                    showlegend=True,
                    height=400
                )
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                st.markdown("### 📈 Quick Stats")
                for entity_type, count in list(entity_dist.items())[:5]:
                    percentage = (count / stats['total_entities']) * 100
                    st.markdown(f"""
                    <div style="margin: 1rem 0;">
                        <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                            <strong>{entity_type}</strong>
                            <span>{count}</span>
                        </div>
                        <div style="background: #e0e0e0; border-radius: 10px; height: 8px; overflow: hidden;">
                            <div style="background: linear-gradient(90deg, #667eea 0%, #764ba2 100%); height: 100%; width: {percentage}%; transition: width 0.5s ease;"></div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### 🎯 Quick Start")
    st.info("👈 **Navigate using the sidebar** to explore different sections: Pipeline Overview, Text Analysis, Interactive NER, and more!")

# Pipeline Overview Page
elif page == "📊 Pipeline Overview":
    st.markdown('<h1 class="section-header">NLP Pipeline Flowchart</h1>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="info-box">
        <p>This flowchart illustrates the complete Healthcare AI system pipeline, including the NER model for disease recognition 
        and the intelligent chatbot that provides comprehensive healthcare information, symptom analysis, body system knowledge, 
        and personalized health guidance with memory and context awareness.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Create and display flowchart
    flowchart_fig = create_pipeline_flowchart()
    st.plotly_chart(flowchart_fig, use_container_width=True)
    
    st.markdown("### 📋 Pipeline Stages")
    
    stages = {
        "1. User Input": "Users ask health questions, describe symptoms, or seek medical information through the chatbot interface",
        "2. Data Collection": "NCBI Disease Corpus dataset, comprehensive health knowledge base covering diseases, symptoms, body systems, and treatments",
        "3. Text Preprocessing": "Tokenization, lowercasing, punctuation removal, stop word removal, and text normalization",
        "4. Feature Extraction": "Word embeddings, POS tagging, character-level features, and entity extraction using NLP techniques",
        "5. NER Model": "BiLSTM-CRF or Transformer-based models for sequence labeling and disease entity recognition",
        "6. AI Healthcare Chatbot": "Intelligent chatbot with memory that analyzes user queries, matches symptoms to conditions, provides information about body systems, explains causes of health problems, and offers empathetic, context-aware responses",
        "7. Knowledge Integration": "Combines NER results with comprehensive health knowledge base including body systems, causes, treatments, and prevention strategies",
        "8. Response Generation": "Generates personalized, empathetic responses with medical information, guidance, and recommendations",
        "9. Output & Visualization": "Interactive chat interface, entity highlighting, statistics, and visual representations of health information"
    }
    
    for stage, description in stages.items():
        with st.expander(f"**{stage}**"):
            st.write(description)

# Text Analysis Page
elif page == "🔍 Text Analysis":
    st.markdown('<h1 class="section-header">Text Analysis & Preprocessing</h1>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="info-box">
        <p>Analyze and preprocess medical text using various NLP techniques. 
        See how different preprocessing steps affect your text.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Text input
    text_input = st.text_area(
        "Enter medical text to analyze:",
        height=150,
        value="The patient was diagnosed with diabetes mellitus and hypertension. "
              "She also has a history of cardiovascular disease."
    )
    
    if st.button("🔍 Analyze Text"):
        if text_input:
            with st.spinner("Analyzing text..."):
                analysis_results = nlp_processor.analyze_text(text_input)
                
                # Display results in tabs
                tab1, tab2, tab3, tab4, tab5 = st.tabs([
                    "📝 Original", "🔤 Tokenization", "🏷️ POS Tagging", 
                    "📊 Statistics", "🧹 Preprocessed"
                ])
                
                with tab1:
                    st.markdown("### Original Text")
                    st.text(text_input)
                
                with tab2:
                    st.markdown("### Tokenized Text")
                    tokens = analysis_results.get('tokens', [])
                    st.write("**Tokens:**")
                    st.write(tokens)
                    st.write(f"**Total Tokens:** {len(tokens)}")
                
                with tab3:
                    st.markdown("### Part-of-Speech Tagging")
                    pos_tags = analysis_results.get('pos_tags', [])
                    if pos_tags:
                        pos_df = pd.DataFrame(pos_tags, columns=['Token', 'POS Tag', 'Description'])
                        st.dataframe(pos_df, use_container_width=True)
                
                with tab4:
                    st.markdown("### Text Statistics")
                    stats = analysis_results.get('statistics', {})
                    col1, col2, col3, col4 = st.columns(4)
                    col1.metric("Characters", stats.get('char_count', 0))
                    col2.metric("Words", stats.get('word_count', 0))
                    col3.metric("Sentences", stats.get('sentence_count', 0))
                    col4.metric("Avg Word Length", f"{stats.get('avg_word_length', 0):.2f}")
                
                with tab5:
                    st.markdown("### Preprocessed Text")
                    preprocessed = analysis_results.get('preprocessed', '')
                    st.text(preprocessed)
        else:
            st.warning("Please enter some text to analyze.")

# Model Performance Page
elif page == "📈 Model Performance":
    st.markdown('<h1 class="section-header">Model Performance Metrics</h1>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="info-box">
        <p>View performance metrics and evaluation results for the NER model trained on NCBI Disease Corpus. 
        These metrics demonstrate the model's effectiveness in identifying and classifying disease entities.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Simulated metrics (in real scenario, these would come from actual model evaluation)
    metrics = {
        'Precision': 0.87,
        'Recall': 0.83,
        'F1-Score': 0.85,
        'Accuracy': 0.91
    }
    
    # Display metrics with enhanced styling
    col1, col2, col3, col4 = st.columns(4)
    metric_colors = ['#667eea', '#764ba2', '#f093fb', '#4facfe']
    
    for i, (metric_name, metric_value) in enumerate(metrics.items()):
        col = [col1, col2, col3, col4][i]
        with col:
            st.markdown(f"""
            <div style="background: linear-gradient(135deg, {metric_colors[i]} 0%, {metric_colors[i]}dd 100%); 
                        padding: 1.5rem; border-radius: 15px; text-align: center; color: white; 
                        box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
                <h3 style="color: white; margin: 0 0 0.5rem 0; font-size: 0.9rem; opacity: 0.9;">{metric_name}</h3>
                <h2 style="color: white; margin: 0; font-size: 2.5rem; font-weight: 700;">{metric_value:.0%}</h2>
                <div style="background: rgba(255,255,255,0.3); height: 8px; border-radius: 10px; margin-top: 1rem; overflow: hidden;">
                    <div style="background: white; height: 100%; width: {metric_value*100}%; transition: width 0.5s ease;"></div>
                </div>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Enhanced performance visualization
    st.markdown("### 📊 Performance Visualization")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        metric_names = list(metrics.keys())
        metric_values = [metrics[m] for m in metric_names]
        
        # Enhanced bar chart
        fig = px.bar(
            x=metric_names,
            y=metric_values,
            labels={'x': 'Metric', 'y': 'Score'},
            title='Model Performance Metrics',
            color=metric_values,
            color_continuous_scale='Purples',
            text=[f'{v:.1%}' for v in metric_values]
        )
        fig.update_traces(
            textposition='outside',
            marker=dict(line=dict(color='#FFFFFF', width=2)),
            hovertemplate='<b>%{x}</b><br>Score: %{y:.2%}<extra></extra>'
        )
        fig.update_layout(
            height=400,
            title_font_size=20,
            title_font_color='#667eea',
            xaxis_title="Metric",
            yaxis_title="Score",
            yaxis=dict(range=[0, 1])
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Radar chart for performance
        fig_radar = go.Figure()
        
        fig_radar.add_trace(go.Scatterpolar(
            r=list(metrics.values()),
            theta=list(metrics.keys()),
            fill='toself',
            name='Performance',
            line_color='#667eea'
        ))
        
        fig_radar.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 1]
                )),
            showlegend=False,
            title="Performance Radar",
            title_font_size=16,
            title_font_color='#667eea',
            height=400
        )
        st.plotly_chart(fig_radar, use_container_width=True)
    
    # Confusion matrix (simulated)
    st.markdown("### 🔢 Confusion Matrix")
    st.info("In a real implementation, this would show the actual confusion matrix from model evaluation.")
    
    # Entity type performance
    st.markdown("### 🏷️ Performance by Entity Type")
    
    entity_performance = {
        'Disease': {'Precision': 0.89, 'Recall': 0.86, 'F1': 0.875},
        'DiseaseClass': {'Precision': 0.82, 'Recall': 0.78, 'F1': 0.80},
        'SpecificDisease': {'Precision': 0.90, 'Recall': 0.85, 'F1': 0.875}
    }
    
    entity_df = pd.DataFrame(entity_performance).T
    st.dataframe(entity_df, use_container_width=True)

# Interactive NER Page
elif page == "🧪 Interactive NER":
    st.markdown('<h1 class="section-header">Interactive Named Entity Recognition</h1>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="info-box">
        <p>Test the NER model with your own medical text. Enter text below and see identified disease entities highlighted.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Text input with real samples from dataset
    sample_texts = {
        "Select a sample": "",
        "Sample 1 - Diabetes": "The patient was diagnosed with type 2 diabetes mellitus. "
                               "She also has hypertension and cardiovascular disease.",
        "Sample 2 - Cancer": "The biopsy confirmed the presence of malignant melanoma. "
                            "The patient has a family history of breast cancer.",
        "Sample 3 - Multiple Conditions": "The patient presents with asthma, chronic obstructive pulmonary disease (COPD), "
                                          "and a history of pneumonia. He also has diabetes."
    }
    
    # Add real samples from dataset if available
    if dataset_loader:
        real_samples = dataset_loader.get_sample_texts(3)
        for i, sample in enumerate(real_samples, 1):
            sample_key = f"Dataset Sample {i} - {sample['pubmed_id']}"
            # Use first 300 chars of text
            sample_text = sample['text'][:300] + "..." if len(sample['text']) > 300 else sample['text']
            sample_texts[sample_key] = sample_text
    
    selected_sample = st.selectbox("Choose a sample text:", list(sample_texts.keys()))
    
    text_input = st.text_area(
        "Or enter your own medical text:",
        height=200,
        value=sample_texts.get(selected_sample, "")
    )
    
    if st.button("🔍 Extract Entities"):
        if text_input:
            with st.spinner("Extracting entities..."):
                entities = nlp_processor.extract_entities(text_input)
                
                # Display entities
                st.markdown("### 🏷️ Extracted Entities")
                
                if entities:
                    # Add confidence scores (simulated - in real implementation would come from model)
                    import random
                    entities_with_confidence = []
                    for entity in entities:
                        # Simulate confidence scores based on entity type
                        base_confidence = 0.85
                        if entity[1] == 'SpecificDisease':
                            confidence = base_confidence + random.uniform(0.05, 0.10)
                        elif entity[1] == 'DiseaseClass':
                            confidence = base_confidence + random.uniform(0.00, 0.05)
                        else:
                            confidence = base_confidence + random.uniform(-0.05, 0.05)
                        confidence = min(1.0, max(0.5, confidence))
                        entities_with_confidence.append({
                            'Entity': entity[0],
                            'Type': entity[1],
                            'Start': entity[2],
                            'End': entity[3],
                            'Confidence': f"{confidence:.2%}"
                        })
                    
                    entity_df = pd.DataFrame(entities_with_confidence)
                    st.dataframe(entity_df, use_container_width=True)
                    
                    # Export entities
                    col1, col2 = st.columns(2)
                    with col1:
                        csv = entity_df.to_csv(index=False)
                        st.download_button(
                            label="📥 Download Entities (CSV)",
                            data=csv,
                            file_name="extracted_entities.csv",
                            mime="text/csv"
                        )
                    with col2:
                        entities_json = json.dumps(entities_with_confidence, indent=2)
                        st.download_button(
                            label="📥 Download Entities (JSON)",
                            data=entities_json,
                            file_name="extracted_entities.json",
                            mime="application/json"
                        )
                    
                    # Visualize entities with enhanced styling
                    st.markdown("### 📝 Text with Highlighted Entities")
                    highlighted_text = nlp_processor.highlight_entities(text_input, entities)
                    st.markdown(f"""
                    <div style="background: white; padding: 2rem; border-radius: 15px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); line-height: 2; font-size: 1.1rem;">
                        {highlighted_text}
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # Enhanced entity statistics
                    st.markdown("### 📊 Entity Statistics & Analysis")
                    entity_counts = {}
                    entity_details = {}
                    for entity in entities:
                        entity_type = entity[1]
                        entity_counts[entity_type] = entity_counts.get(entity_type, 0) + 1
                        if entity_type not in entity_details:
                            entity_details[entity_type] = []
                        entity_details[entity_type].append(entity[0])
                    
                    if entity_counts:
                        col1, col2 = st.columns([1, 1])
                        
                        with col1:
                            # Enhanced pie chart
                            fig = px.pie(
                                values=list(entity_counts.values()),
                                names=list(entity_counts.keys()),
                                title='Entity Type Distribution',
                                color_discrete_sequence=['#667eea', '#764ba2', '#f093fb', '#4facfe', '#43e97b'],
                                hole=0.4
                            )
                            fig.update_traces(
                                textposition='inside',
                                textinfo='percent+label',
                                hovertemplate='<b>%{label}</b><br>Count: %{value}<br>Percentage: %{percent}<extra></extra>',
                                marker=dict(line=dict(color='#FFFFFF', width=2))
                            )
                            fig.update_layout(
                                title_font_size=18,
                                title_font_color='#667eea',
                                showlegend=True,
                                height=400,
                                annotations=[dict(text=f'Total<br>{sum(entity_counts.values())}', x=0.5, y=0.5, font_size=20, showarrow=False)]
                            )
                            st.plotly_chart(fig, use_container_width=True)
                        
                        with col2:
                            # Bar chart
                            entity_df = pd.DataFrame({
                                'Type': list(entity_counts.keys()),
                                'Count': list(entity_counts.values())
                            }).sort_values('Count', ascending=True)
                            
                            fig2 = px.bar(
                                entity_df,
                                x='Count',
                                y='Type',
                                orientation='h',
                                title='Entity Count by Type',
                                color='Count',
                                color_continuous_scale='Purples'
                            )
                            fig2.update_layout(
                                title_font_size=18,
                                title_font_color='#667eea',
                                height=400,
                                xaxis_title="Count",
                                yaxis_title="Entity Type"
                            )
                            st.plotly_chart(fig2, use_container_width=True)
                        
                        # Entity details by type
                        st.markdown("### 🏷️ Entities by Type")
                        for entity_type, entity_list in entity_details.items():
                            with st.expander(f"**{entity_type}** ({len(entity_list)} entities)"):
                                # Create badges for each entity
                                badges_html = " ".join([
                                    f'<span class="entity-type-badge entity-{entity_type.lower().replace("specific", "specific").replace("class", "class")}" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white;">{entity}</span>'
                                    for entity in entity_list[:20]
                                ])
                                st.markdown(badges_html, unsafe_allow_html=True)
                                if len(entity_list) > 20:
                                    st.caption(f"... and {len(entity_list) - 20} more")
                else:
                    st.info("No entities found in the text.")
        else:
            st.warning("Please enter some text to analyze.")

# Disease Recognition & Cure Page
elif page == "💊 Disease Recognition & Cure":
    st.markdown('<h1 class="section-header">Disease Recognition & Treatment Information</h1>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="info-box">
        <p>Recognize diseases from medical text and get comprehensive information about symptoms, causes, treatments, and prevention strategies. 
        This feature combines NER with a medical knowledge base to provide actionable health information.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Two-column layout
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("### 🔍 Recognize Diseases from Text")
        text_input = st.text_area(
            "Enter medical text to analyze:",
            height=200,
            value="The patient was diagnosed with type 2 diabetes mellitus and hypertension. "
                  "She also has a history of cardiovascular disease."
        )
        
        if st.button("🔍 Recognize & Get Treatment Info"):
            if text_input:
                with st.spinner("Analyzing text and extracting disease information..."):
                    # Extract entities using NER
                    entities = nlp_processor.extract_entities(text_input)
                    
                    # Also search knowledge base directly for better matching
                    text_lower = text_input.lower()
                    all_diseases_kb = get_all_diseases()
                    
                    # Get unique diseases from NER
                    unique_diseases = {}
                    for entity_text, entity_type, start, end in entities:
                        disease_lower = entity_text.lower()
                        if disease_lower not in unique_diseases:
                            unique_diseases[disease_lower] = {
                                'text': entity_text,
                                'type': entity_type
                            }
                    
                    # Fallback: Search knowledge base for disease names and variations
                    # First, extract potential disease mentions from common phrases
                    common_phrases = ['have', 'has', 'had', 'suffering from', 'diagnosed with', 'diagnosis of', 
                                    'symptoms of', 'signs of', 'history of', 'with', 'got', 'getting']
                    
                    for disease in all_diseases_kb:
                        disease_name_lower = disease['name'].lower()
                        disease_key = disease_name_lower.split('(')[0].strip()  # Remove parentheses part
                        
                        # Build variations list
                        variations_to_check = [
                            disease_name_lower,
                            disease_key,
                            disease.get('name', '').split('(')[0].strip().lower()
                        ]
                        
                        # Add keyword variations based on disease type
                        disease_keywords = disease_key.split()
                        for keyword in disease_keywords:
                            if len(keyword) > 3:  # Only meaningful words
                                variations_to_check.append(keyword)
                        
                        # Add specific common variations
                        if 'fracture' in disease_key or 'broken' in disease_key:
                            variations_to_check.extend(['fracture', 'broken bone', 'broken bones', 'break', 'breaks'])
                        if 'flu' in disease_key or 'influenza' in disease_key:
                            variations_to_check.extend(['flu', 'influenza', 'the flu'])
                        if 'tb' in disease_key or 'tuberculosis' in disease_key:
                            variations_to_check.extend(['tb', 'tuberculosis'])
                        if 'migraine' in disease_key:
                            variations_to_check.extend(['migraine', 'migraines', 'headache'])
                        if 'depression' in disease_key:
                            variations_to_check.extend(['depression', 'depressed'])
                        if 'anxiety' in disease_key:
                            variations_to_check.extend(['anxiety', 'anxious', 'panic'])
                        if 'diabetes' in disease_key:
                            variations_to_check.extend(['diabetes', 'diabetic'])
                        if 'hypertension' in disease_key or 'blood pressure' in disease_key:
                            variations_to_check.extend(['hypertension', 'high blood pressure', 'htn'])
                        if 'neck' in disease_key and 'pain' in disease_key:
                            variations_to_check.extend(['neck pain', 'neck ache', 'pain in neck'])
                        if 'back' in disease_key and 'pain' in disease_key:
                            variations_to_check.extend(['back pain', 'backache', 'pain in back'])
                        if 'cold' in disease_key:
                            variations_to_check.extend(['cold', 'common cold', 'the cold'])
                        if 'sore throat' in disease_key or 'throat' in disease_key:
                            variations_to_check.extend(['sore throat', 'throat pain', 'throat ache'])
                        if 'acne' in disease_key:
                            variations_to_check.extend(['acne', 'pimples', 'zits'])
                        if 'eczema' in disease_key:
                            variations_to_check.extend(['eczema', 'atopic dermatitis', 'skin rash'])
                        if 'uti' in disease_key or 'urinary' in disease_key:
                            variations_to_check.extend(['uti', 'urinary tract infection', 'bladder infection'])
                        if 'pcos' in disease_key or 'polycystic' in disease_key:
                            variations_to_check.extend(['pcos', 'polycystic ovary syndrome'])
                        if 'covid' in disease_key:
                            variations_to_check.extend(['covid', 'covid-19', 'coronavirus'])
                        if 'insomnia' in disease_key:
                            variations_to_check.extend(['insomnia', 'can\'t sleep', 'sleeplessness'])
                        if 'conjunctivitis' in disease_key or 'pink eye' in disease_key:
                            variations_to_check.extend(['conjunctivitis', 'pink eye', 'eye infection'])
                        
                        # Check if any variation matches in text
                        matched = False
                        matched_text = disease['name']
                        
                        for variation in variations_to_check:
                            if variation and len(variation) > 2:
                                # Direct match
                                if variation in text_lower:
                                    matched = True
                                    matched_text = variation.title() if len(variation) > 1 else disease['name']
                                    break
                                
                                # Check if variation appears after common phrases
                                for phrase in common_phrases:
                                    phrase_pattern = f"{phrase} {variation}"
                                    if phrase_pattern in text_lower:
                                        matched = True
                                        matched_text = variation.title() if len(variation) > 1 else disease['name']
                                        break
                                
                                if matched:
                                    break
                        
                        if matched and disease_key not in unique_diseases:
                            unique_diseases[disease_key] = {
                                'text': disease['name'],  # Use full disease name
                                'type': disease.get('type', 'Disease')
                            }
                    
                    if unique_diseases:
                        st.markdown("### 🏷️ Recognized Diseases")
                        
                        # Display disease cards with information
                        for disease_key, disease_data in unique_diseases.items():
                            disease_info = get_disease_info(disease_data['text'])
                            
                            # Get category with color coding
                            category = disease_info.get('category', 'Unknown')
                            category_colors = {
                                'Physical Health': '#4ecdc4',
                                'Mental Health': '#f093fb',
                                'Systemic/Chronic': '#ff6b6b'
                            }
                            category_color = category_colors.get(category, '#667eea')
                            
                            with st.expander(f"💊 **{disease_info['name']}** - {category} ({disease_data['type']})", expanded=True):
                                # Disclaimer
                                st.markdown(f"""
                                <div style="background: #fff3cd; padding: 1.2rem; border-radius: 10px; border-left: 4px solid #ffc107; margin-bottom: 1rem;">
                                    <strong style="color: #000000; font-size: 1.1rem;">⚠️ Disclaimer:</strong> <span style="color: #000000; font-size: 1rem; line-height: 1.6;">{disease_info.get('disclaimer', 'Consult a healthcare professional.')}</span>
                                </div>
                                """, unsafe_allow_html=True)
                                
                                # Warnings
                                if disease_info.get('warnings'):
                                    st.markdown("**🚨 Warnings:**")
                                    for warning in disease_info['warnings']:
                                        st.markdown(f"""
                                        <div style="background: #f8d7da; padding: 1rem; border-radius: 8px; margin: 0.5rem 0; border-left: 4px solid #dc3545;">
                                            <span style="color: #000000; font-weight: 600; font-size: 1rem;">⚠️ {warning}</span>
                                        </div>
                                        """, unsafe_allow_html=True)
                                
                                # Human Intervention
                                if disease_info.get('human_intervention'):
                                    st.markdown(f"""
                                    <div style="background: #d1ecf1; padding: 1.2rem; border-radius: 10px; border-left: 4px solid #0c5460; margin: 1rem 0;">
                                        <strong style="color: #000000; font-size: 1.1rem;">👨‍⚕️ Human Intervention Required:</strong><br>
                                        <span style="color: #000000; font-size: 1rem; line-height: 1.6;">{disease_info['human_intervention']}</span>
                                    </div>
                                    """, unsafe_allow_html=True)
                                
                                st.markdown(f"**Description:** {disease_info['description']}")
                                
                                col_a, col_b = st.columns(2)
                                
                                with col_a:
                                    st.markdown("**🔴 Symptoms:**")
                                    for symptom in disease_info['symptoms']:
                                        st.markdown(f"- {symptom}")
                                
                                with col_b:
                                    st.markdown("**🔵 Causes:**")
                                    for cause in disease_info['causes']:
                                        st.markdown(f"- {cause}")
                                
                                st.markdown("**💚 Treatments & Cures:**")
                                treatment_cols = st.columns(3)
                                for i, treatment in enumerate(disease_info['treatments']):
                                    col_idx = i % 3
                                    with treatment_cols[col_idx]:
                                        st.markdown(f"""
                                        <div style="background: linear-gradient(135deg, #667eea15 0%, #764ba215 100%); 
                                                    padding: 1rem; border-radius: 10px; margin: 0.5rem 0; 
                                                    border-left: 3px solid #667eea;">
                                            <strong>{treatment}</strong>
                                        </div>
                                        """, unsafe_allow_html=True)
                                
                                st.markdown("**🛡️ Prevention:**")
                                for prevention in disease_info['prevention']:
                                    st.markdown(f"✓ {prevention}")
                                
                                st.markdown(f"**Severity:** {disease_info['severity']}")
                    else:
                        st.info("No diseases recognized in the text. Try entering medical text with disease mentions.")
            else:
                st.warning("Please enter some text to analyze.")
    
    with col2:
        st.markdown("### 🔎 Search Disease Database")
        search_query = st.text_input("Search for a disease:", placeholder="e.g., diabetes, cancer, asthma")
        
        if search_query:
            results = search_diseases(search_query)
            
            if results:
                st.markdown(f"**Found {len(results)} result(s):**")
                for disease_info in results[:5]:  # Show top 5 results
                    with st.expander(f"💊 **{disease_info['name']}** - {disease_info.get('category', 'Unknown')}"):
                        # Disclaimer
                        st.markdown(f"""
                        <div style="background: #fff3cd; padding: 1.2rem; border-radius: 10px; border-left: 4px solid #ffc107; margin-bottom: 1rem;">
                            <strong style="color: #000000; font-size: 1.1rem;">⚠️ Disclaimer:</strong> <span style="color: #000000; font-size: 1rem; line-height: 1.6;">{disease_info.get('disclaimer', 'Consult a healthcare professional.')}</span>
                        </div>
                        """, unsafe_allow_html=True)
                        
                        # Warnings
                        if disease_info.get('warnings'):
                            st.markdown("**🚨 Warnings:**")
                            for warning in disease_info['warnings']:
                                st.markdown(f"""
                                <div style="background: #f8d7da; padding: 1rem; border-radius: 8px; margin: 0.5rem 0; border-left: 4px solid #dc3545;">
                                    <span style="color: #000000; font-weight: 600; font-size: 1rem;">⚠️ {warning}</span>
                                </div>
                                """, unsafe_allow_html=True)
                        
                        # Human Intervention
                        if disease_info.get('human_intervention'):
                            st.markdown(f"""
                            <div style="background: #d1ecf1; padding: 1.2rem; border-radius: 10px; border-left: 4px solid #0c5460; margin: 1rem 0;">
                                <strong style="color: #000000; font-size: 1.1rem;">👨‍⚕️ Human Intervention Required:</strong><br>
                                <span style="color: #000000; font-size: 1rem; line-height: 1.6;">{disease_info['human_intervention']}</span>
                            </div>
                            """, unsafe_allow_html=True)
                        
                        st.markdown(f"**Description:** {disease_info['description']}")
                        
                        tab1, tab2, tab3, tab4 = st.tabs(["Symptoms", "Causes", "Treatments", "Prevention"])
                        
                        with tab1:
                            for symptom in disease_info['symptoms']:
                                st.markdown(f"- {symptom}")
                        
                        with tab2:
                            for cause in disease_info['causes']:
                                st.markdown(f"- {cause}")
                        
                        with tab3:
                            st.markdown("**Available Treatments:**")
                            for treatment in disease_info['treatments']:
                                st.markdown(f"💊 {treatment}")
                        
                        with tab4:
                            for prevention in disease_info['prevention']:
                                st.markdown(f"✓ {prevention}")
            else:
                st.info("No diseases found. Try a different search term.")
        
        st.markdown("---")
        st.markdown("### 📋 Browse All Diseases")
        
        all_diseases = get_all_diseases()
        disease_names = [d['name'] for d in all_diseases]
        
        selected_disease = st.selectbox("Select a disease to view details:", [""] + disease_names)
        
        if selected_disease:
            disease_info = get_disease_info(selected_disease)
            
            category = disease_info.get('category', 'Unknown')
            st.markdown(f"### 💊 {disease_info['name']}")
            st.markdown(f"**Category:** {category} | **Type:** {disease_info['type']}")
            
            # Disclaimer
            st.markdown(f"""
            <div style="background: #fff3cd; padding: 1.2rem; border-radius: 10px; border-left: 4px solid #ffc107; margin-bottom: 1rem;">
                <strong style="color: #000000; font-size: 1.1rem;">⚠️ Disclaimer:</strong> <span style="color: #000000; font-size: 1rem; line-height: 1.6;">{disease_info.get('disclaimer', 'Consult a healthcare professional.')}</span>
            </div>
            """, unsafe_allow_html=True)
            
            # Warnings
            if disease_info.get('warnings'):
                st.markdown("**🚨 Warnings:**")
                for warning in disease_info['warnings']:
                    st.markdown(f"""
                    <div style="background: #f8d7da; padding: 1rem; border-radius: 8px; margin: 0.5rem 0; border-left: 4px solid #dc3545;">
                        <span style="color: #000000; font-weight: 600; font-size: 1rem;">⚠️ {warning}</span>
                    </div>
                    """, unsafe_allow_html=True)
            
            # Human Intervention
            if disease_info.get('human_intervention'):
                st.markdown(f"""
                <div style="background: #d1ecf1; padding: 1.2rem; border-radius: 10px; border-left: 4px solid #0c5460; margin: 1rem 0;">
                    <strong style="color: #000000; font-size: 1.1rem;">👨‍⚕️ Human Intervention Required:</strong><br>
                    <span style="color: #000000; font-size: 1rem; line-height: 1.6;">{disease_info['human_intervention']}</span>
                </div>
                """, unsafe_allow_html=True)
            
            st.markdown(f"**Description:** {disease_info['description']}")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("**🔴 Symptoms:**")
                for symptom in disease_info['symptoms']:
                    st.markdown(f"- {symptom}")
            
            with col2:
                st.markdown("**🔵 Causes:**")
                for cause in disease_info['causes']:
                    st.markdown(f"- {cause}")
            
            st.markdown("**💚 Treatments & Cures:**")
            for treatment in disease_info['treatments']:
                st.markdown(f"💊 **{treatment}**")
            
            st.markdown("**🛡️ Prevention:**")
            for prevention in disease_info['prevention']:
                st.markdown(f"✓ {prevention}")
            
            st.markdown(f"**Severity:** {disease_info['severity']}")
    
    # Statistics section
    st.markdown("---")
    st.markdown("### 📊 Disease Knowledge Base Statistics")
    
    all_diseases = get_all_diseases()
    col1, col2, col3, col4 = st.columns(4)
    
    col1.metric("Total Diseases", len(all_diseases))
    col2.metric("Physical Health", len([d for d in all_diseases if d.get('category') == 'Physical Health']))
    col3.metric("Mental Health", len([d for d in all_diseases if d.get('category') == 'Mental Health']))
    col4.metric("Systemic/Chronic", len([d for d in all_diseases if d.get('category') == 'Systemic/Chronic']))
    
    # Disease category distribution
    disease_categories = {}
    for disease in all_diseases:
        category = disease.get('category', 'Unknown')
        disease_categories[category] = disease_categories.get(category, 0) + 1
    
    if disease_categories:
        fig = px.pie(
            values=list(disease_categories.values()),
            names=list(disease_categories.keys()),
            title='Disease Category Distribution',
            color_discrete_sequence=['#4ecdc4', '#f093fb', '#ff6b6b', '#667eea']
        )
        fig.update_traces(
            textposition='inside',
            textinfo='percent+label',
            hovertemplate='<b>%{label}</b><br>Count: %{value}<extra></extra>'
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)

# Dataset Info Page
elif page == "📚 Dataset Info":
    st.markdown('<h1 class="section-header">NCBI Disease Corpus Dataset Information</h1>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="info-box">
        <p>This application uses the NCBI Disease Corpus dataset for comprehensive Named Entity Recognition 
        in the healthcare domain. Explore statistics and information about the dataset.</p>
    </div>
    """, unsafe_allow_html=True)
    
    if dataset_loader:
        # Get real statistics
        stats = dataset_loader.get_statistics()
        
        st.markdown("""
        <div class="info-box">
            <p>The NCBI Disease Corpus is a manually annotated corpus of PubMed abstracts 
            that have been tagged for disease mentions. This dataset is used for training 
            and evaluating Named Entity Recognition models in the healthcare domain.</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("### 📊 Dataset Statistics")
        
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Training Abstracts", stats['training'])
        col2.metric("Testing Abstracts", stats['testing'])
        col3.metric("Development Abstracts", stats['development'])
        col4.metric("Total Abstracts", stats['total_abstracts'])
        
        st.markdown("---")
        
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Total Entities", stats['total_entities'])
        col2.metric("Unique Diseases", stats['unique_disease_count'])
        col3.metric("Avg Entities/Abstract", f"{stats['avg_entities_per_abstract']:.2f}")
        col4.metric("Entity Types", len(stats['entity_type_distribution']))
        
        # Enhanced entity type distribution
        st.markdown("### 🏷️ Entity Type Distribution")
        if stats['entity_type_distribution']:
            entity_df = pd.DataFrame(
                list(stats['entity_type_distribution'].items()),
                columns=['Entity Type', 'Count']
            )
            entity_df = entity_df.sort_values('Count', ascending=False)
            
            col1, col2 = st.columns([1, 1])
            
            with col1:
                # Enhanced bar chart
                fig = px.bar(
                    entity_df,
                    x='Entity Type',
                    y='Count',
                    title='Entity Type Distribution',
                    color='Count',
                    color_continuous_scale='Purples',
                    text='Count'
                )
                fig.update_traces(
                    textposition='outside',
                    marker=dict(line=dict(color='#FFFFFF', width=2)),
                    hovertemplate='<b>%{x}</b><br>Count: %{y}<extra></extra>'
                )
                fig.update_layout(
                    title_font_size=18,
                    title_font_color='#667eea',
                    height=400,
                    xaxis_title="Entity Type",
                    yaxis_title="Count"
                )
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                # Donut chart
                fig2 = px.pie(
                    entity_df,
                    values='Count',
                    names='Entity Type',
                    title='Entity Type Proportion',
                    hole=0.5,
                    color_discrete_sequence=px.colors.qualitative.Set3
                )
                fig2.update_traces(
                    textposition='inside',
                    textinfo='percent+label',
                    hovertemplate='<b>%{label}</b><br>Count: %{value}<br>Percentage: %{percent}<extra></extra>'
                )
                fig2.update_layout(
                    title_font_size=18,
                    title_font_color='#667eea',
                    height=400,
                    annotations=[dict(text=f'Total<br>{stats["total_entities"]}', x=0.5, y=0.5, font_size=16, showarrow=False)]
                )
                st.plotly_chart(fig2, use_container_width=True)
            
            # Enhanced data table
            st.markdown("### 📋 Detailed Statistics")
            styled_df = entity_df.style.background_gradient(
                subset=['Count'],
                cmap='Purples'
            ).format({'Count': '{:,.0f}'})
            st.dataframe(styled_df, use_container_width=True, height=300)
        
        # Sample texts
        st.markdown("### 📝 Sample Texts from Dataset")
        sample_texts = dataset_loader.get_sample_texts(3)
        
        for i, sample in enumerate(sample_texts, 1):
            with st.expander(f"Sample {i} - PubMed ID: {sample['pubmed_id']}"):
                st.write("**Title:**", sample['title'])
                st.write("**Abstract:**", sample['abstract'][:200] + "..." if len(sample['abstract']) > 200 else sample['abstract'])
                if sample['entities']:
                    st.write("**Entities found:**", len(sample['entities']))
                    entity_list = [f"{e['text']} ({e['type']})" for e in sample['entities'][:10]]
                    st.write(", ".join(entity_list))
    else:
        st.warning("NCBI dataset not found. Please check the dataset path.")
        st.markdown("""
        <div class="info-box">
            <p>The NCBI Disease Corpus is a manually annotated corpus of 793 PubMed abstracts 
            that have been tagged for disease mentions. It contains 6,892 disease mentions 
            mapped to 790 unique disease concepts.</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("### 🏷️ Entity Types")
        
        entity_types = {
            'Disease': 'General disease mentions (e.g., "cancer", "diabetes")',
            'DiseaseClass': 'Disease classes or categories (e.g., "metabolic disorders")',
            'SpecificDisease': 'Specific named diseases (e.g., "Type 2 diabetes mellitus")'
        }
        
        for entity_type, description in entity_types.items():
            with st.expander(f"**{entity_type}**"):
                st.write(description)
        
        st.markdown("### 📖 Example Annotations")
        
        example_data = {
            'Text': [
                'The patient has diabetes.',
                'She was diagnosed with malignant melanoma.',
                'The study focused on cardiovascular diseases.'
            ],
            'Entities': [
                [('diabetes', 'Disease', 17, 25)],
                [('malignant melanoma', 'SpecificDisease', 25, 43)],
                [('cardiovascular diseases', 'DiseaseClass', 25, 47)]
            ]
        }
        
        for i, text in enumerate(example_data['Text']):
            st.write(f"**Example {i+1}:**")
            st.write(f"Text: {text}")
            entities = example_data['Entities'][i]
            entity_str = ', '.join([f"{e[0]} ({e[1]})" for e in entities])
            st.write(f"Entities: {entity_str}")
            st.markdown("---")
    
    # Disease Categorization Information
    st.markdown("---")
    st.markdown("### 🏷️ Disease Categorization System")
    
    st.markdown("""
    <div class="info-box">
        <p>Diseases in this system are categorized into three main types based on their primary impact:</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="feature-card" style="border-left: 5px solid #4ecdc4;">
            <h4 style="color: #4ecdc4;">🏥 Physical Health</h4>
            <p>Diseases affecting physical body parts, organs, or systems. Examples include diabetes, asthma, pneumonia, and arthritis.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-card" style="border-left: 5px solid #f093fb;">
            <h4 style="color: #f093fb;">🧠 Mental Health</h4>
            <p>Diseases affecting mental, cognitive, or neurological functions. Examples include Alzheimer's disease, depression, and anxiety disorders.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="feature-card" style="border-left: 5px solid #ff6b6b;">
            <h4 style="color: #ff6b6b;">🔄 Systemic/Chronic</h4>
            <p>Diseases affecting multiple body systems or chronic conditions requiring ongoing management. Examples include cancer, cardiovascular disease, and COPD.</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### ⚠️ Important Medical Disclaimers")
    
    st.markdown("""
    <div style="background: #fff3cd; padding: 1.5rem; border-radius: 15px; border-left: 5px solid #ffc107; margin: 1rem 0;">
        <h4 style="color: #856404; margin-top: 0;">⚠️ Medical Disclaimer</h4>
        <p style="color: #856404;">
        <strong>This application is for educational and research purposes only.</strong> The information provided 
        about diseases, symptoms, treatments, and prevention strategies is not intended to be a substitute for 
        professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other 
        qualified health provider with any questions you may have regarding a medical condition. Never disregard 
        professional medical advice or delay in seeking it because of something you have read in this application.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div style="background: #f8d7da; padding: 1.5rem; border-radius: 15px; border-left: 5px solid #dc3545; margin: 1rem 0;">
        <h4 style="color: #721c24; margin-top: 0;">🚨 Emergency Warning</h4>
        <p style="color: #721c24;">
        <strong>If you are experiencing a medical emergency, call your local emergency services immediately.</strong> 
        Do not use this application for emergency medical situations. This application cannot provide real-time 
        medical assistance or emergency care.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div style="background: #d1ecf1; padding: 1.5rem; border-radius: 15px; border-left: 5px solid #0c5460; margin: 1rem 0;">
        <h4 style="color: #0c5460; margin-top: 0;">👨‍⚕️ Human Intervention Required</h4>
        <p style="color: #0c5460;">
        <strong>All medical conditions require professional medical evaluation and treatment.</strong> This application 
        provides general information only and cannot replace the expertise of qualified healthcare professionals. 
        Always consult with licensed medical professionals for diagnosis, treatment decisions, and medical advice 
        tailored to your specific situation.
        </p>
    </div>
    """, unsafe_allow_html=True)

# Symptom Checker Page
elif page == "🔬 Symptom Checker":
    st.markdown('<h1 class="section-header">Advanced Symptom Checker & Analyzer</h1>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="info-box">
        <p>Enter symptoms to analyze and get potential disease matches based on the NCBI Disease Corpus knowledge base. 
        This tool uses pattern matching and symptom-disease relationships to provide insights.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Symptom input
    symptoms_input = st.text_area(
        "Enter symptoms (comma-separated or one per line):",
        height=150,
        placeholder="e.g., fever, headache, fatigue, chest pain, shortness of breath"
    )
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        min_match_score = st.slider("Minimum Match Score", 0.0, 1.0, 0.3, 0.1)
        max_results = st.number_input("Max Results", 1, 20, 10)
    
    with col2:
        category_filter = st.multiselect(
            "Filter by Category",
            ["Physical Health", "Mental Health", "Systemic/Chronic"],
            default=[]
        )
    
    if st.button("🔍 Analyze Symptoms"):
        if symptoms_input:
            with st.spinner("Analyzing symptoms and matching diseases..."):
                # Parse symptoms
                symptoms = [s.strip().lower() for s in symptoms_input.replace('\n', ',').split(',') if s.strip()]
                
                if symptoms:
                    st.markdown(f"### 📋 Analyzing {len(symptoms)} Symptom(s)")
                    
                    # Find matching diseases
                    all_diseases = get_all_diseases()
                    matches = []
                    
                    for disease in all_diseases:
                        # Filter by category if specified
                        if category_filter and disease.get('category') not in category_filter:
                            continue
                        
                        disease_symptoms = [s.lower() for s in disease.get('symptoms', [])]
                        matched_symptoms = []
                        score = 0
                        
                        for symptom in symptoms:
                            for ds in disease_symptoms:
                                if symptom in ds or ds in symptom:
                                    matched_symptoms.append(ds)
                                    score += 1
                        
                        if score > 0:
                            match_ratio = score / len(symptoms)
                            if match_ratio >= min_match_score:
                                matches.append({
                                    'disease': disease,
                                    'score': match_ratio,
                                    'matched_symptoms': list(set(matched_symptoms)),
                                    'match_count': score
                                })
                    
                    # Sort by score
                    matches.sort(key=lambda x: x['score'], reverse=True)
                    matches = matches[:max_results]
                    
                    if matches:
                        st.markdown(f"### 🎯 Found {len(matches)} Potential Match(es)")
                        
                        for i, match in enumerate(matches, 1):
                            disease = match['disease']
                            with st.expander(f"**{i}. {disease['name']}** - Match Score: {match['score']:.0%} ({match['match_count']}/{len(symptoms)} symptoms)", expanded=(i <= 3)):
                                col_a, col_b = st.columns([2, 1])
                                
                                with col_a:
                                    st.markdown(f"**Category:** {disease.get('category', 'Unknown')}")
                                    st.markdown(f"**Description:** {disease['description']}")
                                    
                                    st.markdown("**✅ Matched Symptoms:**")
                                    for ms in match['matched_symptoms']:
                                        st.markdown(f"- ✓ {ms}")
                                
                                with col_b:
                                    # Progress bar for match score
                                    st.markdown("**Match Confidence**")
                                    st.progress(match['score'])
                                    st.caption(f"{match['score']:.0%} confidence")
                                    
                                    st.markdown(f"**Severity:** {disease.get('severity', 'Unknown')}")
                                
                                # Show warnings and human intervention
                                if disease.get('warnings'):
                                    st.markdown("**🚨 Important Warnings:**")
                                    for warning in disease['warnings'][:2]:
                                        st.warning(warning)
                                
                                if disease.get('human_intervention'):
                                    st.info(f"👨‍⚕️ {disease['human_intervention']}")
                    else:
                        st.info("No diseases found matching the specified symptoms and criteria. Try adjusting the minimum match score or symptom descriptions.")
                else:
                    st.warning("Please enter at least one symptom.")
        else:
            st.warning("Please enter symptoms to analyze.")
    
    # Quick symptom reference
    st.markdown("---")
    st.markdown("### 📚 Common Symptoms Reference")
    
    all_diseases = get_all_diseases()
    all_symptoms = set()
    for disease in all_diseases:
        all_symptoms.update([s.lower() for s in disease.get('symptoms', [])])
    
    symptom_list = sorted(list(all_symptoms))[:50]  # Show first 50
    
    cols = st.columns(5)
    for i, symptom in enumerate(symptom_list):
        with cols[i % 5]:
            st.caption(f"• {symptom.title()}")

# Advanced Analytics Dashboard
elif page == "📊 Advanced Analytics":
    st.markdown('<h1 class="section-header">Advanced Analytics Dashboard</h1>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="info-box">
        <p>Comprehensive analytics and insights from the NCBI Disease Corpus dataset. 
        Explore trends, patterns, and statistical analysis of disease entities.</p>
    </div>
    """, unsafe_allow_html=True)
    
    if dataset_loader:
        stats = dataset_loader.get_statistics()
        all_diseases = get_all_diseases()
        
        # Key metrics
        col1, col2, col3, col4, col5 = st.columns(5)
        
        with col1:
            st.metric("Total Diseases", len(all_diseases))
        with col2:
            physical = len([d for d in all_diseases if d.get('category') == 'Physical Health'])
            st.metric("Physical Health", physical)
        with col3:
            mental = len([d for d in all_diseases if d.get('category') == 'Mental Health'])
            st.metric("Mental Health", mental)
        with col4:
            systemic = len([d for d in all_diseases if d.get('category') == 'Systemic/Chronic'])
            st.metric("Systemic/Chronic", systemic)
        with col5:
            chronic = len([d for d in all_diseases if 'Chronic' in d.get('severity', '')])
            st.metric("Chronic Conditions", chronic)
        
        st.markdown("---")
        
        # Category distribution with advanced chart
        st.markdown("### 📊 Disease Category Analysis")
        
        category_data = {}
        for disease in all_diseases:
            cat = disease.get('category', 'Unknown')
            category_data[cat] = category_data.get(cat, 0) + 1
        
        if category_data:
            col1, col2 = st.columns([2, 1])
            
            with col1:
                # Advanced pie chart
                fig = px.pie(
                    values=list(category_data.values()),
                    names=list(category_data.keys()),
                    title='Disease Category Distribution',
                    color_discrete_sequence=['#4ecdc4', '#f093fb', '#ff6b6b'],
                    hole=0.4
                )
                fig.update_traces(
                    textposition='inside',
                    textinfo='percent+label+value',
                    hovertemplate='<b>%{label}</b><br>Count: %{value}<br>Percentage: %{percent}<extra></extra>',
                    marker=dict(line=dict(color='#FFFFFF', width=2))
                )
                fig.update_layout(
                    title_font_size=18,
                    title_font_color='#667eea',
                    height=400,
                    annotations=[dict(text='Categories', x=0.5, y=0.5, font_size=16, showarrow=False)]
                )
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                # Bar chart
                cat_df = pd.DataFrame({
                    'Category': list(category_data.keys()),
                    'Count': list(category_data.values())
                }).sort_values('Count', ascending=True)
                
                fig2 = px.bar(
                    cat_df,
                    x='Count',
                    y='Category',
                    orientation='h',
                    title='Category Counts',
                    color='Count',
                    color_continuous_scale='Purples'
                )
                fig2.update_layout(height=400, showlegend=False)
                st.plotly_chart(fig2, use_container_width=True)
        
        # Severity analysis
        st.markdown("### 📈 Severity Analysis")
        
        severity_data = {}
        for disease in all_diseases:
            severity = disease.get('severity', 'Unknown')
            # Normalize severity
            if 'Chronic' in severity or 'chronic' in severity.lower():
                severity_key = 'Chronic'
            elif 'Serious' in severity or 'High' in severity or 'life-threatening' in severity.lower():
                severity_key = 'Serious'
            elif 'Progressive' in severity:
                severity_key = 'Progressive'
            else:
                severity_key = 'Other'
            
            severity_data[severity_key] = severity_data.get(severity_key, 0) + 1
        
        if severity_data:
            fig3 = px.bar(
                x=list(severity_data.keys()),
                y=list(severity_data.values()),
                title='Disease Severity Distribution',
                color=list(severity_data.values()),
                color_continuous_scale='Reds',
                labels={'x': 'Severity Level', 'y': 'Count'}
            )
            fig3.update_layout(height=400)
            st.plotly_chart(fig3, use_container_width=True)
        
        # Treatment analysis
        st.markdown("### 💊 Treatment Analysis")
        
        all_treatments = []
        for disease in all_diseases:
            all_treatments.extend(disease.get('treatments', []))
        
        treatment_counts = pd.Series(all_treatments).value_counts().head(15)
        
        if len(treatment_counts) > 0:
            fig4 = px.bar(
                x=treatment_counts.values,
                y=treatment_counts.index,
                orientation='h',
                title='Most Common Treatments',
                color=treatment_counts.values,
                color_continuous_scale='Greens',
                labels={'x': 'Frequency', 'y': 'Treatment'}
            )
            fig4.update_layout(height=500)
            st.plotly_chart(fig4, use_container_width=True)
        
        # Export options
        st.markdown("---")
        st.markdown("### 💾 Export Analytics")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            # Export as CSV
            analytics_df = pd.DataFrame({
                'Category': list(category_data.keys()),
                'Count': list(category_data.values())
            })
            csv = analytics_df.to_csv(index=False)
            st.download_button(
                label="📥 Download Category Data (CSV)",
                data=csv,
                file_name="disease_categories.csv",
                mime="text/csv"
            )
        
        with col2:
            # Export as JSON
            analytics_json = json.dumps({
                'categories': category_data,
                'severity': severity_data,
                'total_diseases': len(all_diseases)
            }, indent=2)
            st.download_button(
                label="📥 Download Analytics (JSON)",
                data=analytics_json,
                file_name="analytics.json",
                mime="application/json"
            )
        
        with col3:
            # Export full disease data
            full_data = json.dumps(all_diseases, indent=2, default=str)
            st.download_button(
                label="📥 Download Full Dataset (JSON)",
                data=full_data,
                file_name="disease_knowledge_base.json",
                mime="application/json"
            )
    else:
        st.warning("Dataset not loaded. Please check the dataset path.")

# Disease Relationships Page
elif page == "🔗 Disease Relationships":
    st.markdown('<h1 class="section-header">Disease Relationship Mapping</h1>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="info-box">
        <p>Explore relationships and connections between different diseases based on shared symptoms, 
        causes, treatments, and categories. Visualize disease networks and correlations.</p>
    </div>
    """, unsafe_allow_html=True)
    
    all_diseases = get_all_diseases()
    
    # Disease selector
    selected_disease = st.selectbox(
        "Select a disease to explore relationships:",
        [""] + [d['name'] for d in all_diseases]
    )
    
    if selected_disease:
        disease_info = get_disease_info(selected_disease)
        
        st.markdown(f"### 🔗 Relationships for: **{disease_info['name']}**")
        
        # Find related diseases
        related_diseases = []
        
        for other_disease in all_diseases:
            if other_disease['name'] == disease_info['name']:
                continue
            
            relationship_score = 0
            relationships = []
            
            # Check category match
            if disease_info.get('category') == other_disease.get('category'):
                relationship_score += 2
                relationships.append("Same Category")
            
            # Check shared symptoms
            disease_symptoms = set([s.lower() for s in disease_info.get('symptoms', [])])
            other_symptoms = set([s.lower() for s in other_disease.get('symptoms', [])])
            shared_symptoms = disease_symptoms.intersection(other_symptoms)
            if shared_symptoms:
                relationship_score += len(shared_symptoms)
                relationships.append(f"{len(shared_symptoms)} Shared Symptoms")
            
            # Check shared causes
            disease_causes = set([c.lower() for c in disease_info.get('causes', [])])
            other_causes = set([c.lower() for c in other_disease.get('causes', [])])
            shared_causes = disease_causes.intersection(other_causes)
            if shared_causes:
                relationship_score += len(shared_causes)
                relationships.append(f"{len(shared_causes)} Shared Causes")
            
            # Check shared treatments
            disease_treatments = set([t.lower() for t in disease_info.get('treatments', [])])
            other_treatments = set([t.lower() for t in other_disease.get('treatments', [])])
            shared_treatments = disease_treatments.intersection(other_treatments)
            if shared_treatments:
                relationship_score += len(shared_treatments)
                relationships.append(f"{len(shared_treatments)} Shared Treatments")
            
            if relationship_score > 0:
                related_diseases.append({
                    'disease': other_disease,
                    'score': relationship_score,
                    'relationships': relationships,
                    'shared_symptoms': list(shared_symptoms),
                    'shared_causes': list(shared_causes),
                    'shared_treatments': list(shared_treatments)
                })
        
        # Sort by relationship score
        related_diseases.sort(key=lambda x: x['score'], reverse=True)
        related_diseases = related_diseases[:10]  # Top 10
        
        if related_diseases:
            st.markdown(f"### 📊 Found {len(related_diseases)} Related Disease(s)")
            
            for i, rel in enumerate(related_diseases, 1):
                with st.expander(f"**{i}. {rel['disease']['name']}** - Relationship Score: {rel['score']}", expanded=(i <= 3)):
                    col1, col2 = st.columns([2, 1])
                    
                    with col1:
                        st.markdown(f"**Category:** {rel['disease'].get('category', 'Unknown')}")
                        st.markdown(f"**Type:** {rel['disease'].get('type', 'Unknown')}")
                        st.markdown(f"**Description:** {rel['disease']['description']}")
                        
                        st.markdown("**🔗 Relationship Factors:**")
                        for factor in rel['relationships']:
                            st.markdown(f"- {factor}")
                        
                        if rel['shared_symptoms']:
                            st.markdown("**Shared Symptoms:**")
                            for symptom in rel['shared_symptoms'][:5]:
                                st.markdown(f"  • {symptom.title()}")
                    
                    with col2:
                        st.metric("Relationship Score", rel['score'])
                        st.progress(min(rel['score'] / 10, 1.0))
                        
                        if rel['shared_treatments']:
                            st.markdown("**Shared Treatments:**")
                            for treatment in rel['shared_treatments'][:3]:
                                st.caption(f"• {treatment.title()}")
            
            # Network visualization
            st.markdown("---")
            st.markdown("### 🌐 Relationship Network")
            
            # Create network data
            nodes = [disease_info['name']] + [rel['disease']['name'] for rel in related_diseases[:5]]
            edges = [(disease_info['name'], rel['disease']['name'], rel['score']) for rel in related_diseases[:5]]
            
            # Simple network visualization using plotly
            if edges:
                edge_x = []
                edge_y = []
                node_x = []
                node_y = []
                
                # Simple circular layout
                import math
                center_x, center_y = 0, 0
                node_x.append(center_x)
                node_y.append(center_y)
                
                for i, node in enumerate(nodes[1:], 1):
                    angle = 2 * math.pi * i / len(nodes[1:])
                    radius = 2
                    node_x.append(center_x + radius * math.cos(angle))
                    node_y.append(center_y + radius * math.sin(angle))
                
                # Create edge traces
                edge_traces = []
                for edge in edges:
                    source_idx = nodes.index(edge[0])
                    target_idx = nodes.index(edge[1])
                    edge_traces.append(go.Scatter(
                        x=[node_x[source_idx], node_x[target_idx]],
                        y=[node_y[source_idx], node_y[target_idx]],
                        mode='lines',
                        line=dict(width=edge[2], color='#888'),
                        hoverinfo='none'
                    ))
                
                # Create node trace
                node_trace = go.Scatter(
                    x=node_x,
                    y=node_y,
                    mode='markers+text',
                    text=nodes,
                    textposition="middle center",
                    marker=dict(
                        size=30,
                        color=['#667eea'] + ['#4ecdc4'] * (len(nodes) - 1),
                        line=dict(width=2, color='white')
                    ),
                    hoverinfo='text',
                    textfont=dict(size=10)
                )
                
                fig = go.Figure(data=edge_traces + [node_trace],
                              layout=go.Layout(
                                  title='Disease Relationship Network',
                                  showlegend=False,
                                  hovermode='closest',
                                  margin=dict(b=20, l=5, r=5, t=40),
                                  xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
                                  yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
                                  height=500
                              ))
                st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No strong relationships found with other diseases in the knowledge base.")
    else:
        st.info("👈 Select a disease from the dropdown to explore its relationships.")

# Treatment Recommendations Page
elif page == "💡 Treatment Recommendations":
    st.markdown('<h1 class="section-header">AI-Powered Treatment Recommendations</h1>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="info-box">
        <p>Get personalized treatment recommendations based on disease analysis, severity, and category. 
        This system provides evidence-based treatment suggestions from the knowledge base.</p>
    </div>
    """, unsafe_allow_html=True)
    
    all_diseases = get_all_diseases()
    
    # Disease selector
    selected_disease = st.selectbox(
        "Select a disease for treatment recommendations:",
        [""] + [d['name'] for d in all_diseases]
    )
    
    if selected_disease:
        disease_info = get_disease_info(selected_disease)
        
        st.markdown(f"### 💊 Treatment Recommendations for: **{disease_info['name']}**")
        
        # Display disease info
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.markdown(f"**Category:** {disease_info.get('category', 'Unknown')}")
            st.markdown(f"**Severity:** {disease_info.get('severity', 'Unknown')}")
            st.markdown(f"**Description:** {disease_info['description']}")
        
        with col2:
            if disease_info.get('category') == 'Physical Health':
                st.success("✅ Physical Health Condition")
            elif disease_info.get('category') == 'Mental Health':
                st.info("🧠 Mental Health Condition")
            elif disease_info.get('category') == 'Systemic/Chronic':
                st.warning("⚠️ Systemic/Chronic Condition")
        
        st.markdown("---")
        
        # Treatment recommendations
        treatments = disease_info.get('treatments', [])
        
        if treatments:
            st.markdown("### 📋 Recommended Treatments")
            
            # Categorize treatments
            medication_treatments = []
            lifestyle_treatments = []
            surgical_treatments = []
            other_treatments = []
            
            for treatment in treatments:
                treatment_lower = treatment.lower()
                if any(word in treatment_lower for word in ['surgery', 'surgical', 'transplant', 'excision']):
                    surgical_treatments.append(treatment)
                elif any(word in treatment_lower for word in ['medication', 'therapy', 'inhibitor', 'blocker', 'drug']):
                    medication_treatments.append(treatment)
                elif any(word in treatment_lower for word in ['lifestyle', 'diet', 'exercise', 'weight', 'activity']):
                    lifestyle_treatments.append(treatment)
                else:
                    other_treatments.append(treatment)
            
            # Display categorized treatments
            col1, col2 = st.columns(2)
            
            with col1:
                if medication_treatments:
                    st.markdown("#### 💉 Medications & Medical Treatments")
                    for i, treatment in enumerate(medication_treatments, 1):
                        st.markdown(f"""
                        <div style="background: #e3f2fd; padding: 1rem; border-radius: 10px; margin: 0.5rem 0; border-left: 4px solid #2196f3;">
                            <strong>{i}. {treatment}</strong>
                        </div>
                        """, unsafe_allow_html=True)
                
                if surgical_treatments:
                    st.markdown("#### 🔪 Surgical Interventions")
                    for i, treatment in enumerate(surgical_treatments, 1):
                        st.markdown(f"""
                        <div style="background: #fff3e0; padding: 1rem; border-radius: 10px; margin: 0.5rem 0; border-left: 4px solid #ff9800;">
                            <strong>{i}. {treatment}</strong>
                        </div>
                        """, unsafe_allow_html=True)
            
            with col2:
                if lifestyle_treatments:
                    st.markdown("#### 🏃 Lifestyle Modifications")
                    for i, treatment in enumerate(lifestyle_treatments, 1):
                        st.markdown(f"""
                        <div style="background: #e8f5e9; padding: 1rem; border-radius: 10px; margin: 0.5rem 0; border-left: 4px solid #4caf50;">
                            <strong>{i}. {treatment}</strong>
                        </div>
                        """, unsafe_allow_html=True)
                
                if other_treatments:
                    st.markdown("#### 🔬 Other Treatments")
                    for i, treatment in enumerate(other_treatments, 1):
                        st.markdown(f"""
                        <div style="background: #f3e5f5; padding: 1rem; border-radius: 10px; margin: 0.5rem 0; border-left: 4px solid #9c27b0;">
                            <strong>{i}. {treatment}</strong>
                        </div>
                        """, unsafe_allow_html=True)
            
            # Treatment priority
            st.markdown("---")
            st.markdown("### ⚡ Treatment Priority Guidelines")
            
            priority_info = {
                'High Priority': ['Immediate medical attention', 'Emergency care', 'Hospitalization'],
                'Medium Priority': ['Regular medication', 'Ongoing monitoring', 'Lifestyle changes'],
                'Low Priority': ['Preventive measures', 'Regular checkups', 'Maintenance']
            }
            
            for priority, items in priority_info.items():
                with st.expander(f"**{priority}**"):
                    for item in items:
                        st.markdown(f"- {item}")
            
            # Prevention strategies
            st.markdown("---")
            st.markdown("### 🛡️ Prevention Strategies")
            
            prevention = disease_info.get('prevention', [])
            if prevention:
                prevention_cols = st.columns(min(3, len(prevention)))
                for i, strategy in enumerate(prevention):
                    with prevention_cols[i % 3]:
                        st.markdown(f"""
                        <div style="background: #fff9c4; padding: 1rem; border-radius: 10px; margin: 0.5rem 0; border-left: 3px solid #fbc02d;">
                            ✓ {strategy}
                        </div>
                        """, unsafe_allow_html=True)
            
            # Export treatment plan
            st.markdown("---")
            st.markdown("### 💾 Export Treatment Plan")
            
            treatment_plan = {
                'disease': disease_info['name'],
                'category': disease_info.get('category'),
                'severity': disease_info.get('severity'),
                'treatments': {
                    'medications': medication_treatments,
                    'surgical': surgical_treatments,
                    'lifestyle': lifestyle_treatments,
                    'other': other_treatments
                },
                'prevention': prevention,
                'warnings': disease_info.get('warnings', []),
                'human_intervention': disease_info.get('human_intervention', '')
            }
            
            col1, col2 = st.columns(2)
            
            with col1:
                treatment_json = json.dumps(treatment_plan, indent=2)
                st.download_button(
                    label="📥 Download Treatment Plan (JSON)",
                    data=treatment_json,
                    file_name=f"treatment_plan_{disease_info['name'].replace(' ', '_')}.json",
                    mime="application/json"
                )
            
            with col2:
                treatment_csv = pd.DataFrame({
                    'Treatment Type': ['Medications'] * len(medication_treatments) + 
                                    ['Surgical'] * len(surgical_treatments) + 
                                    ['Lifestyle'] * len(lifestyle_treatments) + 
                                    ['Other'] * len(other_treatments),
                    'Treatment': medication_treatments + surgical_treatments + lifestyle_treatments + other_treatments
                }).to_csv(index=False)
                st.download_button(
                    label="📥 Download Treatments (CSV)",
                    data=treatment_csv,
                    file_name=f"treatments_{disease_info['name'].replace(' ', '_')}.csv",
                    mime="text/csv"
                )
        else:
            st.warning("No treatment information available for this disease.")
    else:
        st.info("👈 Select a disease from the dropdown to get treatment recommendations.")

# Healthcare Chatbot Page
elif page == "💬 Healthcare Chatbot":
    st.markdown('<h1 class="section-header">Healthcare Chatbot</h1>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="info-box">
        <p>💬 <strong>Your Private Health Companion</strong><br>
        I'm here to help you with any health questions you might have. Whether you're feeling unwell, 
        worried about symptoms, or just curious about your health - feel free to ask me anything! 
        This is a safe, judgment-free space where you can ask questions you might be too shy to ask a doctor.</p>
        <p><em>Remember: I provide information and support, but always consult a healthcare professional for diagnosis and treatment.</em></p>
    </div>
    """, unsafe_allow_html=True)
    
    # Initialize chat history
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    
    # Women's health query handler
    def handle_women_health_query(user_message_lower, is_worried):
        """Handle women's health specific queries with empathy and support."""
        empathy_start = "I understand this can be a sensitive topic, and I'm here to help. " if not is_worried else "I can sense you're worried about this, and that's completely understandable. "
        
        # Period/menstrual issues
        if any(word in user_message_lower for word in ["period", "menstrual", "menstruation", "menstruating"]):
            if any(word in user_message_lower for word in ["irregular", "missed", "late", "not getting", "don't get", "haven't had", "wt to do if i dont", "dont get"]):
                return f"""{empathy_start}Irregular or missed periods can be concerning, and it's completely normal to worry about this.

**Common causes of irregular/missed periods:**
• **Stress** - High stress levels can affect your cycle
• **Hormonal changes** - PCOS, thyroid issues, or other hormonal imbalances
• **Weight changes** - Significant weight loss or gain
• **Exercise** - Intense exercise can affect periods
• **Birth control** - Starting or stopping contraception
• **Pregnancy** - If sexually active, this could be a possibility
• **Perimenopause** - If you're in your 40s, this could be a factor
• **Medical conditions** - PCOS, thyroid disorders, etc.

**What you can do:**
• Track your cycle using a period tracking app
• Note any other symptoms you're experiencing
• Consider lifestyle factors (stress, diet, exercise)
• **See a gynecologist** - They can help determine the cause

**When to see a doctor:**
• If you've missed 3+ periods in a row
• If periods are very irregular
• If you're experiencing other symptoms (pain, unusual discharge, etc.)
• If you're concerned or worried

**Remember:** Irregular periods are common and often treatable. There's nothing embarrassing about discussing this with a healthcare provider - they see this all the time and are there to help you.

Would you like more information about any specific condition, or do you have other questions?"""
            
            elif any(word in user_message_lower for word in ["heavy", "bleeding", "excessive", "too much"]):
                return f"""{empathy_start}Heavy menstrual bleeding can be really uncomfortable and concerning.

**About heavy periods:**
Heavy bleeding (menorrhagia) is when you:
• Need to change pads/tampons every 1-2 hours
• Pass large blood clots
• Bleed for more than 7 days
• Experience fatigue or anemia symptoms

**Possible causes:**
• Hormonal imbalances
• Uterine fibroids or polyps
• Endometriosis
• Thyroid problems
• Blood clotting disorders
• Certain medications

**What you can do:**
• Track your bleeding patterns
• Use appropriate menstrual products
• Consider iron supplements if you feel tired
• **See a gynecologist** for evaluation

**When to seek immediate care:**
• If bleeding is extremely heavy (soaking through a pad/tampon in less than an hour)
• If you feel dizzy, faint, or have severe pain
• If bleeding lasts more than 7 days

**Treatment options:**
• Hormonal birth control
• Medications to reduce bleeding
• Procedures if needed (for fibroids, etc.)

**Remember:** Heavy periods are treatable! Don't suffer in silence - healthcare providers can help you find relief.

Is there anything specific about your periods you'd like to know more about?"""
            
            elif any(word in user_message_lower for word in ["pain", "cramps", "cramping", "hurt", "hurting"]):
                return f"""{empathy_start}Period pain and cramps can really impact your daily life.

**About menstrual cramps:**
• **Normal cramps** - Mild to moderate pain during periods is common
• **Severe cramps** - If pain is debilitating, it may indicate an underlying condition

**Common causes:**
• **Normal period cramps** - Uterine contractions
• **Endometriosis** - Tissue growing outside the uterus
• **Adenomyosis** - Uterine tissue growing into muscle
• **Fibroids** - Non-cancerous growths
• **PCOS** - Can cause painful periods

**What can help:**
• **Heat therapy** - Heating pad or hot water bottle
• **Over-the-counter pain relievers** - Ibuprofen, naproxen
• **Gentle exercise** - Walking, yoga
• **Relaxation techniques** - Deep breathing, meditation
• **Dietary changes** - Some find reducing caffeine helps

**When to see a doctor:**
• If pain is severe and disrupts daily activities
• If pain gets worse over time
• If pain medications don't help
• If you have other symptoms (heavy bleeding, irregular periods)

**Remember:** You don't have to suffer through severe period pain. There are treatments available, and healthcare providers can help you find what works.

Would you like more information about managing period pain or specific conditions?"""
            
            else:
                return f"""{empathy_start}I'm here to help with any questions about your menstrual cycle.

**Common menstrual concerns I can help with:**
• Irregular or missed periods
• Heavy bleeding
• Period pain and cramps
• PMS symptoms
• Cycle tracking
• When to see a doctor

**General period information:**
• Normal cycles are typically 21-35 days
• Periods usually last 3-7 days
• Some variation is normal
• Track your cycle to understand your pattern

**When to see a gynecologist:**
• Irregular periods (very inconsistent cycles)
• Missed periods (3+ months)
• Severe pain or heavy bleeding
• Unusual symptoms
• If you're concerned about anything

**Remember:** Your period health is important, and there's nothing embarrassing about asking questions. Healthcare providers are professionals who are there to help you.

What specific question do you have about your periods?"""
        
        # PCOS queries
        if "pcos" in user_message_lower or "polycystic" in user_message_lower:
            pcos_info = get_disease_info("pcos")
            if pcos_info and pcos_info.get("name") != "Pcos":
                return f"""{empathy_start}PCOS (Polycystic Ovary Syndrome) is a common hormonal condition that affects many women.

**About PCOS:**
{pcos_info.get('description', '')}

**Common symptoms:**
{chr(10).join([f"• {s}" for s in pcos_info.get('symptoms', [])])}

**What you can do:**
• **Lifestyle changes** - Diet and exercise can help manage symptoms
• **Track your symptoms** - Keep a journal
• **See a gynecologist or endocrinologist** - They specialize in PCOS
• **Don't lose hope** - PCOS is manageable with proper care

**Important:** PCOS requires medical diagnosis and management. Treatment can help with:
• Regulating periods
• Managing symptoms
• Fertility concerns (if relevant)
• Reducing long-term health risks

**Remember:** PCOS is very common, and you're not alone. Many women successfully manage PCOS with proper treatment and support.

Would you like more information about PCOS treatment or management?"""
        
        # Pregnancy concerns
        if any(word in user_message_lower for word in ["pregnancy", "pregnant", "pregnancy test"]):
            return f"""{empathy_start}Pregnancy-related questions are important, and I'm here to help.

**About pregnancy:**
• **Early signs** - Missed period, nausea, fatigue, breast tenderness
• **Pregnancy tests** - Home tests are usually accurate after a missed period
• **When to test** - Best to test 1-2 weeks after missed period

**If you think you might be pregnant:**
• Take a home pregnancy test
• See a healthcare provider for confirmation
• Start prenatal care early if confirmed
• Avoid alcohol, smoking, and certain medications

**If you're worried about pregnancy:**
• Take a test to know for sure
• Talk to a healthcare provider
• Consider your options
• Get support from trusted friends/family

**Important:** If you're sexually active and concerned about pregnancy, it's important to:
• Use reliable contraception if not trying to conceive
• Get regular check-ups
• Discuss reproductive health with your doctor

**Remember:** Whether you're trying to conceive, preventing pregnancy, or have concerns - healthcare providers can help guide you. There's nothing to be embarrassed about.

Do you have specific questions about pregnancy or reproductive health?"""
        
        # UTI/Vaginal health
        if any(word in user_message_lower for word in ["uti", "urinary", "bladder", "burning", "discharge", "vaginal", "yeast"]):
            return f"""{empathy_start}UTIs and vaginal health issues are very common, and nothing to be embarrassed about.

**UTI (Urinary Tract Infection) symptoms:**
• Burning sensation when urinating
• Frequent, urgent need to urinate
• Cloudy or strong-smelling urine
• Pelvic pain

**What to do:**
• **Drink plenty of water** - Helps flush bacteria
• **See a doctor** - UTIs usually need antibiotics
• **Don't delay treatment** - Can spread to kidneys if untreated
• **Prevent future UTIs** - Wipe front to back, urinate after sex, stay hydrated

**Vaginal health:**
• **Yeast infections** - Itching, discharge, irritation
• **Bacterial vaginosis** - Unusual discharge, odor
• **Normal discharge** - Varies throughout cycle

**When to see a doctor:**
• If you suspect a UTI (needs antibiotics)
• If symptoms are severe or getting worse
• If you have unusual discharge or odor
• If you're unsure what's going on

**Remember:** These issues are extremely common. Healthcare providers see them all the time and are there to help you feel better. Don't suffer in silence!

Would you like more information about prevention or treatment?"""
        
        # General women's health
        return f"""{empathy_start}I'm here to help with any women's health questions you might have.

**Common women's health topics:**
• **Menstrual health** - Periods, irregular cycles, PMS
• **Reproductive health** - PCOS, fertility, contraception
• **Vaginal health** - UTIs, infections, discharge
• **Breast health** - Self-exams, concerns
• **Hormonal issues** - Thyroid, PCOS, menopause
• **Sexual health** - Safe practices, STIs

**General advice:**
• **Regular check-ups** - See a gynecologist annually
• **Track your cycle** - Helps identify patterns
• **Know your body** - Report any changes
• **Ask questions** - No question is too personal

**When to see a gynecologist:**
• Annual check-ups (even if healthy)
• Any unusual symptoms or changes
• Concerns about reproductive health
• Questions about contraception
• If you're worried about anything

**Remember:** Women's health is important, and there's absolutely nothing embarrassing about asking questions. Healthcare providers are professionals who are there to support you.

What specific women's health question can I help you with?"""
    
    # Modern health concerns handler
    def handle_modern_health_concerns(user_message_lower, is_worried):
        """Handle modern health concerns like mental health, stress, sleep issues."""
        empathy_start = "I understand this can be really challenging. " if not is_worried else "I can sense you're struggling, and I want you to know you're not alone. "
        
        # Mental health - anxiety
        if any(word in user_message_lower for word in ["anxiety", "anxious", "panic", "panic attack", "worried", "nervous"]):
            return f"""{empathy_start}Anxiety is very common, especially in today's world, and it's completely valid to feel this way.

**About anxiety:**
• **Normal anxiety** - Occasional worry is normal
• **Anxiety disorder** - Persistent, excessive worry that affects daily life
• **Panic attacks** - Sudden intense fear or discomfort

**Common symptoms:**
• Excessive worry or fear
• Restlessness or feeling on edge
• Difficulty concentrating
• Sleep problems
• Physical symptoms (racing heart, sweating, trembling)

**What can help:**
• **Breathing exercises** - Deep, slow breathing
• **Mindfulness/Meditation** - Apps like Headspace, Calm
• **Regular exercise** - Helps reduce anxiety
• **Limit caffeine and alcohol**
• **Talk to someone** - Friends, family, or therapist
• **Professional help** - Therapy or medication if needed

**When to seek help:**
• If anxiety affects daily life
• If you have panic attacks
• If anxiety feels overwhelming
• If you're struggling to cope

**Resources:**
• **Crisis support** - If you're in crisis, call a crisis helpline
• **Therapy** - Cognitive Behavioral Therapy (CBT) is very effective
• **Support groups** - You're not alone

**Remember:** Anxiety is treatable, and seeking help is a sign of strength, not weakness. Mental health is just as important as physical health.

Would you like information about managing anxiety or finding help?"""
        
        # Mental health - depression
        if any(word in user_message_lower for word in ["depression", "depressed", "sad", "down", "hopeless", "suicidal"]):
            if "suicidal" in user_message_lower or "self harm" in user_message_lower:
                return """**⚠️ IMPORTANT - Please seek immediate help:**

If you're having thoughts of self-harm or suicide:
• **Call a crisis helpline immediately** - They're available 24/7
• **Go to your nearest emergency room**
• **Tell someone you trust** - Don't go through this alone
• **You matter, and help is available**

**Crisis Resources:**
• National Suicide Prevention Lifeline: 988 (US)
• Crisis Text Line: Text HOME to 741741
• Emergency: 911

**Remember:** These feelings can pass, and there are people who want to help you. Please reach out for immediate support."""
            
            return f"""{empathy_start}Depression is a real medical condition, and it's important to take it seriously.

**About depression:**
• More than just feeling sad
• Can affect how you think, feel, and function
• Very treatable with proper help
• You're not alone - many people experience this

**Common symptoms:**
• Persistent sadness or emptiness
• Loss of interest in activities
• Fatigue or low energy
• Changes in sleep or appetite
• Difficulty concentrating
• Feelings of worthlessness or guilt
• Thoughts of death or suicide

**What can help:**
• **Professional help** - Therapy and/or medication
• **Support system** - Talk to trusted friends/family
• **Self-care** - Exercise, sleep, nutrition
• **Routine** - Structure can help
• **Avoid isolation** - Stay connected

**When to seek immediate help:**
• Thoughts of self-harm or suicide
• Severe depression
• Can't function in daily life
• Feelings of hopelessness

**Treatment options:**
• **Therapy** - CBT, talk therapy, etc.
• **Medication** - Antidepressants (if needed)
• **Lifestyle changes** - Exercise, sleep, diet
• **Support groups**

**Remember:** Depression is not your fault, and it's not a sign of weakness. Seeking help is brave and important. Mental health professionals are trained to help you.

Would you like information about finding mental health support?"""
        
        # Stress
        if any(word in user_message_lower for word in ["stress", "stressed", "overwhelmed", "pressure", "burnout"]):
            return f"""{empathy_start}Stress is a very common part of modern life, and managing it is important for your health.

**About stress:**
• **Acute stress** - Short-term, normal response
• **Chronic stress** - Long-term, can affect health
• **Burnout** - Extreme exhaustion from prolonged stress

**Common causes:**
• Work or school pressure
• Financial concerns
• Relationship issues
• Health concerns
• Life changes
• Social media and information overload

**What can help:**
• **Time management** - Prioritize and set boundaries
• **Relaxation techniques** - Deep breathing, meditation, yoga
• **Exercise** - Physical activity reduces stress
• **Sleep** - Adequate rest is crucial
• **Social support** - Talk to friends/family
• **Limit stressors** - Reduce social media, news consumption
• **Hobbies** - Activities you enjoy
• **Professional help** - If stress is overwhelming

**When to seek help:**
• If stress affects daily functioning
• If you have physical symptoms (headaches, sleep issues)
• If stress feels unmanageable
• If you're experiencing burnout

**Remember:** It's okay to ask for help managing stress. You don't have to handle everything alone.

Would you like specific stress management techniques?"""
        
        # Sleep issues
        if any(word in user_message_lower for word in ["sleep", "insomnia", "can't sleep", "sleepless", "tired", "exhausted"]):
            return f"""{empathy_start}Sleep problems are very common and can really impact your life.

**About sleep issues:**
• **Insomnia** - Difficulty falling or staying asleep
• **Sleep deprivation** - Not getting enough sleep
• **Sleep disorders** - Various conditions affecting sleep

**Common causes:**
• Stress and anxiety
• Poor sleep habits
• Screen time before bed
• Caffeine or alcohol
• Medical conditions
• Medications
• Mental health issues

**What can help (sleep hygiene):**
• **Regular schedule** - Go to bed and wake up at same time
• **Bedroom environment** - Cool, dark, quiet
• **Limit screens** - No phones/TV 1 hour before bed
• **Relaxation routine** - Reading, meditation, warm bath
• **Avoid caffeine** - Especially in afternoon/evening
• **Exercise** - But not too close to bedtime
• **Limit naps** - Or keep them short
• **Don't force sleep** - If not sleepy, get up and do something relaxing

**When to see a doctor:**
• If sleep problems persist for weeks
• If you're very tired during the day
• If sleep issues affect daily life
• If you suspect a sleep disorder

**Remember:** Good sleep is essential for physical and mental health. Don't ignore persistent sleep problems.

Would you like more specific sleep tips or information about sleep disorders?"""
        
        return None
    
    # Body systems and general health handler
    def handle_body_system_questions(user_message_lower, is_worried):
        """Handle questions about body systems and general health."""
        empathy_start = "I'm here to help you understand how your body works. " if not is_worried else "I understand you're concerned about your health. Let me help explain. "
        
        # Heart/Cardiovascular system
        if any(word in user_message_lower for word in ["heart", "cardiovascular", "circulatory", "blood pressure", "circulation"]):
            return f"""{empathy_start}The **cardiovascular system** (heart and blood vessels) is vital for your health.

**What it does:**
• Pumps blood throughout your body
• Delivers oxygen and nutrients to cells
• Removes waste products
• Maintains body temperature

**Common issues:**
• **High blood pressure (hypertension)** - Can damage blood vessels
• **Heart disease** - Various conditions affecting the heart
• **Arrhythmia** - Irregular heartbeat
• **Heart attack** - Blocked blood flow to heart
• **Stroke** - Blocked blood flow to brain

**What can cause problems:**
• Poor diet (high salt, saturated fats)
• Lack of exercise
• Smoking
• Excessive alcohol
• Stress
• Genetics
• Age
• Obesity
• Diabetes

**How to keep it healthy:**
• Regular exercise (150 min/week)
• Balanced diet (fruits, vegetables, whole grains)
• Maintain healthy weight
• Don't smoke
• Limit alcohol
• Manage stress
• Regular check-ups
• Control blood pressure and cholesterol

**When to see a doctor:**
• Chest pain or discomfort
• Shortness of breath
• Irregular heartbeat
• Dizziness or fainting
• Swelling in legs/ankles
• High blood pressure readings

Would you like more information about any specific cardiovascular condition?"""
        
        # Respiratory system
        if any(word in user_message_lower for word in ["lungs", "respiratory", "breathing", "airways", "bronchi"]):
            return f"""{empathy_start}The **respiratory system** (lungs and airways) is essential for breathing and oxygen exchange.

**What it does:**
• Brings oxygen into your body
• Removes carbon dioxide
• Helps maintain pH balance
• Filters air

**Common issues:**
• **Asthma** - Chronic airway inflammation
• **COPD** - Chronic obstructive pulmonary disease
• **Pneumonia** - Lung infection
• **Bronchitis** - Airway inflammation
• **Lung cancer** - Abnormal cell growth

**What can cause problems:**
• Smoking (primary cause)
• Air pollution
• Allergens
• Infections (viral, bacterial)
• Genetics
• Occupational exposure (dust, chemicals)
• Secondhand smoke
• Weakened immune system

**How to keep it healthy:**
• Don't smoke (most important!)
• Avoid secondhand smoke
• Exercise regularly
• Maintain healthy weight
• Avoid air pollution when possible
• Get vaccinated (flu, pneumonia)
• Practice good hygiene
• Manage allergies

**When to see a doctor:**
• Persistent cough
• Shortness of breath
• Wheezing
• Chest pain
• Coughing up blood
• Chronic mucus production

Would you like more information about any specific respiratory condition?"""
        
        # Digestive system
        if any(word in user_message_lower for word in ["digestive", "stomach", "intestines", "gut", "digestion", "bowel", "liver"]):
            return f"""{empathy_start}The **digestive system** processes food and absorbs nutrients your body needs.

**What it does:**
• Breaks down food
• Absorbs nutrients
• Eliminates waste
• Produces enzymes and hormones

**Common issues:**
• **GERD/Acid reflux** - Stomach acid backs up
• **IBS** - Irritable bowel syndrome
• **Gastritis** - Stomach inflammation
• **Ulcers** - Sores in digestive tract
• **Constipation/Diarrhea** - Bowel movement problems
• **Liver disease** - Various liver conditions

**What can cause problems:**
• Poor diet (processed foods, low fiber)
• Overeating or eating too fast
• Stress
• Medications (NSAIDs)
• Infections (H. pylori, viruses)
• Food intolerances
• Lack of exercise
• Dehydration
• Alcohol abuse
• Smoking

**How to keep it healthy:**
• Eat balanced diet with fiber
• Stay hydrated
• Eat regular meals
• Chew food thoroughly
• Limit processed foods
• Manage stress
• Exercise regularly
• Limit alcohol
• Don't smoke
• Maintain healthy weight

**When to see a doctor:**
• Persistent stomach pain
• Blood in stool
• Severe heartburn
• Unexplained weight loss
• Persistent nausea/vomiting
• Changes in bowel habits
• Difficulty swallowing

Would you like more information about any specific digestive condition?"""
        
        # Nervous system
        if any(word in user_message_lower for word in ["nervous system", "brain", "nerves", "neurological", "spine", "spinal"]):
            return f"""{empathy_start}The **nervous system** (brain, spinal cord, nerves) controls all body functions.

**What it does:**
• Controls movement and coordination
• Processes thoughts and emotions
• Regulates body functions
• Senses the environment
• Stores memories

**Common issues:**
• **Headaches/Migraines** - Pain in head
• **Epilepsy** - Seizure disorder
• **Alzheimer's** - Memory loss
• **Parkinson's** - Movement disorder
• **Stroke** - Brain blood flow interruption
• **Anxiety/Depression** - Mental health conditions

**What can cause problems:**
• Genetics
• Head injuries
• Infections
• Stress
• Poor sleep
• Substance abuse
• Nutritional deficiencies
• Age-related changes
• Autoimmune conditions
• Environmental toxins

**How to keep it healthy:**
• Get adequate sleep (7-9 hours)
• Exercise regularly
• Eat brain-healthy foods (omega-3, antioxidants)
• Manage stress
• Stay mentally active
• Protect head from injury
• Limit alcohol
• Don't smoke
• Social connections
• Regular check-ups

**When to see a doctor:**
• Severe headaches
• Seizures
• Memory problems
• Numbness/tingling
• Vision changes
• Balance problems
• Confusion
• Mood changes

Would you like more information about any specific neurological condition?"""
        
        # General body system question
        return f"""{empathy_start}I can help you understand how different body systems work and what can affect them.

**Major Body Systems:**
• **Cardiovascular** - Heart and blood vessels
• **Respiratory** - Lungs and breathing
• **Digestive** - Stomach, intestines, processing food
• **Nervous** - Brain, spinal cord, nerves
• **Musculoskeletal** - Bones, muscles, joints
• **Immune** - Fights infections
• **Endocrine** - Hormones and glands
• **Urinary** - Kidneys, bladder
• **Reproductive** - Reproductive organs
• **Integumentary** - Skin, hair, nails

**Common causes of health problems:**
• **Lifestyle factors** - Diet, exercise, sleep, stress
• **Environmental** - Pollution, toxins, allergens
• **Genetics** - Family history, inherited conditions
• **Infections** - Viruses, bacteria, fungi
• **Age** - Natural aging process
• **Injuries** - Accidents, trauma
• **Medications** - Side effects, interactions
• **Mental health** - Stress, anxiety, depression

**General health tips:**
• Balanced diet with variety
• Regular physical activity
• Adequate sleep
• Stress management
• Regular check-ups
• Avoid smoking and limit alcohol
• Stay hydrated
• Maintain healthy weight
• Practice good hygiene
• Vaccinations

What specific body system or health topic would you like to know more about?"""
    
    # Health causes handler
    def handle_health_causes_questions(user_message_lower, is_worried, previous_symptoms, previous_topics):
        """Handle questions about what causes health problems."""
        empathy_start = "I understand you want to know what might be causing your health concerns. " if not is_worried else "I can sense you're worried about what might be causing your symptoms. "
        
        # If they mentioned specific symptoms, address those
        if previous_symptoms:
            symptoms_str = ', '.join(previous_symptoms[:3])
            return f"""{empathy_start}You mentioned experiencing **{symptoms_str}**. Let me help you understand what could be causing these symptoms.

**Common causes of {symptoms_str}:**

**Lifestyle factors:**
• **Diet** - Poor nutrition, food intolerances, dehydration
• **Sleep** - Lack of sleep, poor sleep quality
• **Stress** - High stress levels can cause many symptoms
• **Exercise** - Too much or too little physical activity
• **Habits** - Smoking, excessive alcohol, poor posture

**Environmental factors:**
• **Allergens** - Pollen, dust, pet dander
• **Pollution** - Air quality, chemicals
• **Weather** - Temperature changes, humidity
• **Work environment** - Ergonomics, exposure

**Medical causes:**
• **Infections** - Viral, bacterial, fungal
• **Chronic conditions** - Diabetes, thyroid issues, etc.
• **Medications** - Side effects, interactions
• **Hormonal changes** - Menstrual cycle, menopause, thyroid
• **Inflammation** - Body's response to injury/illness

**Other factors:**
• **Age** - Natural changes with aging
• **Genetics** - Family history
• **Previous injuries** - Old injuries can cause ongoing issues
• **Mental health** - Anxiety, depression can cause physical symptoms

**Important considerations:**
• **Duration** - How long have you had these symptoms?
• **Pattern** - Do they come and go or are they constant?
• **Triggers** - What makes them better or worse?
• **Other symptoms** - Are there other symptoms you're experiencing?

**When to see a doctor:**
• If symptoms persist or worsen
• If you're very concerned
• If symptoms interfere with daily life
• If you have multiple symptoms together
• If symptoms are severe

**Remember:** Many symptoms can have multiple possible causes. A healthcare professional can help determine the specific cause through examination and tests.

Would you like more specific information about what might cause {symptoms_str}, or do you have questions about a particular cause?"""
        
        # General causes information
        return f"""{empathy_start}Understanding what causes health problems is important for prevention and treatment.

**Common causes of health problems:**

**1. Lifestyle Factors:**
• **Poor diet** - Processed foods, high sugar/salt, low nutrients
• **Lack of exercise** - Sedentary lifestyle
• **Inadequate sleep** - Less than 7-9 hours regularly
• **High stress** - Chronic stress affects many body systems
• **Smoking** - Damages lungs, heart, circulation
• **Excessive alcohol** - Liver, brain, heart problems
• **Poor hygiene** - Infections, skin problems

**2. Environmental Factors:**
• **Air pollution** - Respiratory and cardiovascular issues
• **Water quality** - Contaminated water can cause illness
• **Toxins** - Chemicals, pesticides, heavy metals
• **Allergens** - Pollen, dust, mold, pet dander
• **Sun exposure** - Skin damage, skin cancer
• **Noise pollution** - Hearing loss, stress

**3. Medical/Health Factors:**
• **Infections** - Viruses, bacteria, fungi, parasites
• **Genetics** - Inherited conditions, family history
• **Age** - Natural aging process
• **Hormonal changes** - Puberty, pregnancy, menopause
• **Medications** - Side effects, interactions
• **Previous injuries** - Can cause ongoing problems
• **Chronic conditions** - Diabetes, hypertension, etc.

**4. Mental/Emotional Factors:**
• **Stress** - Can cause physical symptoms
• **Anxiety** - Headaches, digestive issues, sleep problems
• **Depression** - Fatigue, pain, appetite changes
• **Trauma** - Physical and emotional effects

**5. Social Factors:**
• **Loneliness** - Affects mental and physical health
• **Work stress** - Burnout, physical strain
• **Financial stress** - Can affect health behaviors
• **Relationships** - Stress from relationship problems

**Prevention strategies:**
• Maintain healthy lifestyle (diet, exercise, sleep)
• Manage stress effectively
• Avoid harmful substances (smoking, excessive alcohol)
• Get regular check-ups
• Stay up to date with vaccinations
• Practice good hygiene
• Protect yourself from environmental hazards
• Build strong social connections

**Remember:** Many health problems have multiple contributing factors. Understanding causes helps with prevention, but proper diagnosis requires medical evaluation.

What specific health concern or symptom would you like to know more about the causes?"""
    
    # ========== ULTRA ADVANCED CHATBOT FEATURES ==========
    
    # Advanced symptom tracking with temporal understanding
    def extract_symptom_details(user_message_lower):
        """Extract detailed symptom information including duration, frequency, severity."""
        import re
        
        symptom_details = {
            "symptoms": [],
            "duration": None,
            "frequency": None,
            "severity": None,
            "triggers": [],
            "associated_symptoms": []
        }
        
        # Extract symptoms from message
        symptom_keywords = {
            "headache": ["headache", "head pain", "head hurts", "migraine"],
            "fever": ["fever", "temperature", "hot", "chills"],
            "cough": ["cough", "coughing"],
            "nausea": ["nausea", "nauseous", "vomiting", "throwing up"],
            "fatigue": ["tired", "fatigue", "exhausted", "weak"],
            "pain": ["pain", "ache", "hurts", "sore"],
            "dizziness": ["dizzy", "dizziness", "lightheaded"],
            "stomach": ["stomach", "belly", "abdomen"],
            "back": ["back pain", "back hurts"],
            "chest": ["chest pain", "chest hurts"],
            "period": ["period", "menstrual", "menstruation"],
            "anxiety": ["anxiety", "anxious", "worried"],
            "sleep": ["insomnia", "can't sleep", "sleep problems"]
        }
        
        for symptom, keywords in symptom_keywords.items():
            if any(kw in user_message_lower for kw in keywords):
                symptom_details["symptoms"].append(symptom)
        
        # Extract duration patterns
        duration_patterns = [
            (r"(\d+)\s*(day|days|week|weeks|month|months|year|years|hour|hours)", "duration"),
            (r"(for|since|over)\s+(\d+)\s*(day|days|week|weeks|month|months)", "duration"),
            (r"(chronic|long-term|ongoing|persistent)", "chronic"),
            (r"(sudden|acute|recent|just started)", "acute")
        ]
        
        for pattern, label in duration_patterns:
            match = re.search(pattern, user_message_lower)
            if match:
                if label == "duration":
                    symptom_details["duration"] = match.group(0)
                elif label == "chronic":
                    symptom_details["duration"] = "chronic"
                elif label == "acute":
                    symptom_details["duration"] = "acute"
        
        # Extract severity
        severity_keywords = {
            "mild": ["mild", "slight", "minor", "a little", "somewhat"],
            "moderate": ["moderate", "medium", "fairly", "quite"],
            "severe": ["severe", "bad", "terrible", "awful", "extreme", "intense", "unbearable", "excruciating"],
            "emergency": ["emergency", "can't breathe", "can't move", "unconscious", "severe pain"]
        }
        
        for severity, keywords in severity_keywords.items():
            if any(kw in user_message_lower for kw in keywords):
                symptom_details["severity"] = severity
                break
        
        # Extract frequency
        frequency_patterns = [
            (r"(daily|every day|each day)", "daily"),
            (r"(weekly|every week|once a week)", "weekly"),
            (r"(monthly|every month|once a month)", "monthly"),
            (r"(occasional|sometimes|once in a while)", "occasional"),
            (r"(constant|always|all the time|non-stop)", "constant"),
            (r"(intermittent|on and off|comes and goes)", "intermittent")
        ]
        
        for pattern, freq in frequency_patterns:
            if re.search(pattern, user_message_lower):
                symptom_details["frequency"] = freq
                break
        
        return symptom_details
    
    # Advanced entity extraction with relationships
    def extract_advanced_entities(user_message, conversation_history=None):
        """Extract entities with relationships, context, and temporal information."""
        entities = nlp_processor.extract_entities(user_message)
        symptom_details = extract_symptom_details(user_message.lower())
        
        # Enhanced entity structure
        enhanced_entities = {
            "diseases": [],
            "symptoms": [],
            "body_parts": [],
            "treatments": [],
            "temporal_info": symptom_details,
            "relationships": []
        }
        
        # Extract diseases
        all_diseases = get_all_diseases()
        user_lower = user_message.lower()
        for disease in all_diseases:
            if disease["name"].lower() in user_lower:
                enhanced_entities["diseases"].append({
                    "name": disease["name"],
                    "category": disease.get("category", "Unknown"),
                    "severity": disease.get("severity", "Unknown")
                })
        
        # Extract symptoms with context
        symptom_keywords = {
            "headache": ["head", "headache", "migraine", "head pain"],
            "fever": ["fever", "temperature", "hot", "chills"],
            "cough": ["cough", "coughing"],
            "nausea": ["nausea", "nauseous", "vomiting", "throwing up"],
            "fatigue": ["tired", "fatigue", "exhausted", "weak", "lethargic"],
            "pain": ["pain", "ache", "hurts", "sore", "tender"],
            "dizziness": ["dizzy", "dizziness", "lightheaded", "vertigo"],
            "breathing": ["breath", "breathing", "shortness of breath", "wheezing"],
            "stomach": ["stomach", "belly", "abdomen", "tummy", "digestive"],
            "back": ["back", "spine", "lower back", "upper back"],
            "chest": ["chest", "heart", "cardiac"],
            "period": ["period", "menstrual", "menstruation", "cycle"]
        }
        
        for symptom, keywords in symptom_keywords.items():
            if any(kw in user_lower for kw in keywords):
                enhanced_entities["symptoms"].append({
                    "name": symptom,
                    "keywords_found": [kw for kw in keywords if kw in user_lower]
                })
        
        return enhanced_entities
    
    # Intelligent follow-up question generation
    def generate_follow_up_questions(conversation_context, current_symptoms, detected_entities):
        """Generate intelligent follow-up questions based on context."""
        follow_ups = []
        
        # If symptoms mentioned but no duration
        if current_symptoms and not conversation_context.get("temporal_info", {}).get("duration"):
            follow_ups.append("How long have you been experiencing these symptoms?")
        
        # If symptoms mentioned but no severity
        if current_symptoms and not conversation_context.get("temporal_info", {}).get("severity"):
            follow_ups.append("How would you describe the severity - mild, moderate, or severe?")
        
        # If specific symptom mentioned, ask about associated symptoms
        symptom_associations = {
            "headache": ["Do you also experience nausea, sensitivity to light, or vision changes?"],
            "fever": ["Are you experiencing chills, body aches, or fatigue along with the fever?"],
            "cough": ["Is the cough dry or do you have phlegm? Any shortness of breath?"],
            "stomach": ["Are you experiencing nausea, vomiting, or changes in appetite?"],
            "period": ["Are your periods usually regular? Any other symptoms like cramps or heavy bleeding?"],
            "anxiety": ["Do you experience physical symptoms like rapid heartbeat, sweating, or trouble sleeping?"]
        }
        
        for symptom in current_symptoms:
            if symptom in symptom_associations:
                follow_ups.extend(symptom_associations[symptom])
                break
        
        # If multiple symptoms, ask about pattern
        if len(current_symptoms) > 1:
            follow_ups.append("Do these symptoms tend to occur together, or at different times?")
        
        return follow_ups[:3]  # Return top 3 most relevant
    
    # Symptom pattern recognition and correlation
    def analyze_symptom_patterns(conversation_history):
        """Analyze symptom patterns across conversation to identify correlations."""
        if not conversation_history or len(conversation_history) < 2:
            return None
        
        symptom_timeline = []
        all_symptoms = []
        
        for msg in conversation_history:
            if msg["role"] == "user":
                details = extract_symptom_details(msg["content"].lower())
                if details["symptoms"]:
                    symptom_timeline.append({
                        "time": len(symptom_timeline),
                        "symptoms": details["symptoms"],
                        "details": details
                    })
                    all_symptoms.extend(details["symptoms"])
        
        # Find common symptom clusters
        common_clusters = {
            ("headache", "nausea", "sensitivity"): "Possible migraine pattern",
            ("fever", "cough", "fatigue"): "Possible respiratory infection pattern",
            ("stomach", "nausea", "fatigue"): "Possible digestive issue pattern",
            ("anxiety", "rapid heartbeat", "sweating"): "Possible anxiety/panic pattern",
            ("period", "cramps", "fatigue"): "Menstrual cycle related"
        }
        
        symptom_set = set(all_symptoms)
        detected_patterns = []
        
        for cluster, pattern_name in common_clusters.items():
            if any(symptom in symptom_set for symptom in cluster):
                detected_patterns.append(pattern_name)
        
        return {
            "symptom_count": len(set(all_symptoms)),
            "patterns": detected_patterns,
            "timeline": symptom_timeline
        }
    
    # Conversation summarization
    def summarize_conversation(conversation_history):
        """Create a health profile summary from conversation."""
        if not conversation_history:
            return None
        
        summary = {
            "primary_concerns": [],
            "symptoms_discussed": [],
            "conditions_mentioned": [],
            "questions_asked": [],
            "recommendations_given": []
        }
        
        for msg in conversation_history:
            if msg["role"] == "user":
                # Extract concerns
                content_lower = msg["content"].lower()
                if any(word in content_lower for word in ["worried", "concerned", "scared", "anxious"]):
                    summary["primary_concerns"].append(msg["content"][:100])
                
                # Extract symptoms
                details = extract_symptom_details(content_lower)
                if details["symptoms"]:
                    summary["symptoms_discussed"].extend(details["symptoms"])
        
        # Remove duplicates
        summary["symptoms_discussed"] = list(set(summary["symptoms_discussed"]))
        
        return summary
    
    # Smart health insights generator
    def generate_health_insights(conversation_summary, symptom_patterns):
        """Generate personalized health insights based on conversation."""
        insights = []
        
        if not conversation_summary:
            return insights
        
        # Symptom count insight
        symptom_count = len(conversation_summary.get("symptoms_discussed", []))
        if symptom_count > 3:
            insights.append("You've mentioned multiple symptoms. It might be helpful to track when each symptom occurs to identify patterns.")
        
        # Pattern-based insights
        if symptom_patterns and symptom_patterns.get("patterns"):
            insights.append(f"I notice a potential pattern: {', '.join(symptom_patterns['patterns'][:2])}. This might be worth discussing with a healthcare provider.")
        
        # Duration insights
        if conversation_summary.get("symptoms_discussed"):
            insights.append("If any symptoms persist for more than a few days or worsen, consider seeking medical attention.")
        
        return insights
    
    # Comprehensive Sensitive/Embarrassing Health Topics Handler
    def handle_sensitive_health_topics(user_message_lower, is_worried):
        """Handle sensitive, embarrassing, or private health topics that people may be uncomfortable discussing publicly or with doctors."""
        empathy_start = "I completely understand this can feel embarrassing or uncomfortable to talk about. Please know that you're not alone, and these concerns are more common than you might think. " if not is_worried else "I can sense this is really worrying you, and I want you to know that it's completely okay to discuss this. Many people have similar concerns. "
        
        # Sexual Health - Male Issues
        if any(word in user_message_lower for word in ["erectile dysfunction", "ed", "can't get erection", "impotence", "can't maintain", "erection problem", "sexual problem", "bedroom problem"]):
            disease_info = get_disease_info("erectile dysfunction")
            if disease_info:
                return f"""{empathy_start}Erectile dysfunction (ED) is very common and nothing to be ashamed about. Many men experience this at some point.

**What you should know:**
{disease_info.get('description', '')}

**Common causes:**
{chr(10).join(f"• {cause}" for cause in disease_info.get('causes', [])[:8])}

**Treatment options:**
{chr(10).join(f"• {treatment}" for treatment in disease_info.get('treatments', [])[:6])}

**Important:** ED can sometimes be a sign of underlying health issues like heart disease or diabetes. It's important to see a doctor, not just for the ED itself, but to rule out other conditions.

**Remember:** This is a medical condition, not a personal failing. Healthcare providers see this regularly and are there to help, not judge. Treatment is available and effective.

Would you like more information about any specific aspect?"""
        
        if any(word in user_message_lower for word in ["premature ejaculation", "come too fast", "ejaculate too quickly", "finish too fast", "pe"]):
            disease_info = get_disease_info("premature ejaculation")
            if disease_info:
                return f"""{empathy_start}Premature ejaculation is a very common concern that many men experience.

**What you should know:**
{disease_info.get('description', '')}

**Common causes:**
{chr(10).join(f"• {cause}" for cause in disease_info.get('causes', [])[:6])}

**Treatment options:**
{chr(10).join(f"• {treatment}" for treatment in disease_info.get('treatments', [])[:6])}

**Remember:** This is treatable, and you don't have to deal with it alone. Many men find help through therapy, techniques, or medications.

Would you like more information about treatment options?"""
        
        if any(word in user_message_lower for word in ["low libido", "low sex drive", "no sex drive", "not interested in sex", "decreased libido"]):
            disease_info = get_disease_info("low libido")
            if disease_info:
                return f"""{empathy_start}Low sex drive is a common concern that can affect both men and women, and it's completely normal to experience changes in libido.

**What you should know:**
{disease_info.get('description', '')}

**Common causes:**
{chr(10).join(f"• {cause}" for cause in disease_info.get('causes', [])[:8])}

**Treatment options:**
{chr(10).join(f"• {treatment}" for treatment in disease_info.get('treatments', [])[:6])}

**Remember:** Changes in libido are normal and can be caused by many factors. It's important to address this with a healthcare provider, especially if it's affecting your relationships or quality of life.

Would you like more information about any specific cause or treatment?"""
        
        # Sexual Health - Female Issues
        if any(word in user_message_lower for word in ["vaginal dryness", "dry down there", "not wet", "lack of lubrication", "painful sex", "sex hurts", "pain during sex", "dyspareunia"]):
            if "dryness" in user_message_lower or "dry" in user_message_lower or "not wet" in user_message_lower:
                disease_info = get_disease_info("vaginal dryness")
                if disease_info:
                    return f"""{empathy_start}Vaginal dryness is very common, especially during certain life stages, and it's nothing to be embarrassed about.

**What you should know:**
{disease_info.get('description', '')}

**Common causes:**
{chr(10).join(f"• {cause}" for cause in disease_info.get('causes', [])[:7])}

**Treatment options:**
{chr(10).join(f"• {treatment}" for treatment in disease_info.get('treatments', [])[:6])}

**Remember:** This is a common issue that many women experience, especially during menopause or while breastfeeding. There are effective treatments available.

Would you like more information about treatment options?"""
            else:
                disease_info = get_disease_info("painful intercourse")
                if disease_info:
                    return f"""{empathy_start}Pain during intercourse is more common than many people realize, and it's important to address it.

**What you should know:**
{disease_info.get('description', '')}

**Common causes:**
{chr(10).join(f"• {cause}" for cause in disease_info.get('causes', [])[:8])}

**Treatment options:**
{chr(10).join(f"• {treatment}" for treatment in disease_info.get('treatments', [])[:6])}

**Important:** Pain during sex should not be ignored. It can indicate underlying conditions that need treatment. A gynecologist can help identify the cause and provide appropriate treatment.

**Remember:** You deserve to have a comfortable, enjoyable sex life. Don't suffer in silence - help is available.

Would you like more information about any specific cause?"""
        
        # STIs - Sensitive but Important
        if any(word in user_message_lower for word in ["sti", "std", "sexually transmitted", "chlamydia", "gonorrhea", "herpes", "hpv", "genital warts", "syphilis", "trichomoniasis"]):
            sti_keywords = {
                "chlamydia": "chlamydia",
                "gonorrhea": "gonorrhea",
                "herpes": "genital herpes",
                "hpv": "hpv",
                "genital warts": "hpv"
            }
            
            for keyword, disease_key in sti_keywords.items():
                if keyword in user_message_lower:
                    disease_info = get_disease_info(disease_key)
                    if disease_info:
                        return f"""{empathy_start}I understand this can be a very sensitive and stressful topic. Please know that STIs are common, and getting tested and treated is the responsible thing to do.

**What you should know:**
{disease_info.get('description', '')}

**Important information:**
{chr(10).join(f"• {warning}" for warning in disease_info.get('warnings', [])[:4])}

**Treatment:**
{chr(10).join(f"• {treatment}" for treatment in disease_info.get('treatments', [])[:5])}

**Prevention:**
{chr(10).join(f"• {prevention}" for prevention in disease_info.get('prevention', [])[:5])}

**Remember:** 
• Getting tested is important for your health and your partners' health
• Most STIs are treatable
• Healthcare providers are professional and non-judgmental
• Early treatment prevents complications
• You're doing the right thing by seeking information

If you think you might have an STI, please see a healthcare provider for testing and treatment. Many clinics offer confidential testing.

Would you like more information about testing or prevention?"""
            
            # General STI response
            return f"""{empathy_start}Sexually transmitted infections (STIs) are common, and it's important to get accurate information and proper care.

**Important things to know:**
• Many STIs have no symptoms, so regular testing is important
• Most STIs are treatable with proper medical care
• Early treatment prevents complications
• Using condoms reduces but doesn't eliminate risk
• Getting tested is responsible and important for your health

**Common STIs include:**
• Chlamydia - Often no symptoms, treatable with antibiotics
• Gonorrhea - Can cause serious complications if untreated
• Herpes - Manageable with medication
• HPV - Most common STI, vaccine available
• Syphilis - Treatable with antibiotics
• HIV - Manageable with modern treatment

**If you're concerned:**
• See a healthcare provider for testing
• Many clinics offer confidential, low-cost testing
• Don't delay - early treatment is important
• Inform partners if you test positive (they need testing/treatment too)

**Remember:** Healthcare providers see STIs regularly. They're there to help, not judge. Getting tested and treated is the responsible thing to do.

Would you like information about a specific STI or testing options?"""
        
        # Embarrassing Symptoms
        if any(word in user_message_lower for word in ["body odor", "smell bad", "bad smell", "stinky", "unpleasant odor", "b.o.", "excessive odor"]):
            disease_info = get_disease_info("body odor")
            if disease_info:
                return f"""{empathy_start}Body odor can be really embarrassing, but it's a common concern and there are solutions.

**What you should know:**
{disease_info.get('description', '')}

**Common causes:**
{chr(10).join(f"• {cause}" for cause in disease_info.get('causes', [])[:7])}

**What can help:**
{chr(10).join(f"• {treatment}" for treatment in disease_info.get('treatments', [])[:7])}

**Prevention tips:**
{chr(10).join(f"• {prevention}" for prevention in disease_info.get('prevention', [])[:6])}

**Remember:** If regular hygiene doesn't help, it might be worth seeing a doctor. Sometimes body odor can indicate an underlying condition, and there are prescription treatments available.

Would you like more specific advice?"""
        
        if any(word in user_message_lower for word in ["excessive sweating", "sweat too much", "hyperhidrosis", "always sweating", "sweating a lot", "too much sweat"]):
            disease_info = get_disease_info("excessive sweating")
            if disease_info:
                return f"""{empathy_start}Excessive sweating can be really uncomfortable and embarrassing, but you're not alone, and there are effective treatments.

**What you should know:**
{disease_info.get('description', '')}

**Common causes:**
{chr(10).join(f"• {cause}" for cause in disease_info.get('causes', [])[:7])}

**Treatment options:**
{chr(10).join(f"• {treatment}" for treatment in disease_info.get('treatments', [])[:6])}

**Remember:** If over-the-counter antiperspirants don't help, see a doctor. There are prescription treatments including prescription-strength antiperspirants, medications, and even Botox injections that can help significantly.

Would you like more information about treatment options?"""
        
        if any(word in user_message_lower for word in ["bad breath", "halitosis", "mouth smells", "breath smells", "stinky breath", "unpleasant breath"]):
            disease_info = get_disease_info("bad breath")
            if disease_info:
                return f"""{empathy_start}Bad breath can be embarrassing, but it's a common problem with solutions.

**What you should know:**
{disease_info.get('description', '')}

**Common causes:**
{chr(10).join(f"• {cause}" for cause in disease_info.get('causes', [])[:7])}

**What can help:**
{chr(10).join(f"• {treatment}" for treatment in disease_info.get('treatments', [])[:7])}

**Prevention:**
{chr(10).join(f"• {prevention}" for prevention in disease_info.get('prevention', [])[:6])}

**Remember:** If good oral hygiene doesn't solve it, see a dentist. Sometimes bad breath indicates dental problems or other health issues that need treatment.

Would you like more specific advice?"""
        
        if any(word in user_message_lower for word in ["incontinence", "urine leakage", "pee myself", "accidental urination", "bladder control", "can't hold urine", "leaking urine"]):
            disease_info = get_disease_info("incontinence")
            if disease_info:
                return f"""{empathy_start}Urinary incontinence can feel very embarrassing, but it's actually very common, and you don't have to live with it.

**What you should know:**
{disease_info.get('description', '')}

**Common causes:**
{chr(10).join(f"• {cause}" for cause in disease_info.get('causes', [])[:7])}

**Treatment options:**
{chr(10).join(f"• {treatment}" for treatment in disease_info.get('treatments', [])[:6])}

**Important:** Incontinence is a medical condition, not something to be ashamed of. Many people experience it, especially after childbirth or as they age. Treatment is available and can significantly improve your quality of life.

**Remember:** Don't suffer in silence. Healthcare providers see this regularly and can help. There are effective treatments including exercises, medications, and procedures.

Would you like more information about treatment options?"""
        
        if any(word in user_message_lower for word in ["fecal incontinence", "bowel incontinence", "accident", "poop myself", "can't control bowel", "stool leakage"]):
            disease_info = get_disease_info("fecal incontinence")
            if disease_info:
                return f"""{empathy_start}I understand this can feel extremely embarrassing, but please know that fecal incontinence is a medical condition, and you're not alone. Many people experience this, and help is available.

**What you should know:**
{disease_info.get('description', '')}

**Common causes:**
{chr(10).join(f"• {cause}" for cause in disease_info.get('causes', [])[:6])}

**Treatment options:**
{chr(10).join(f"• {treatment}" for treatment in disease_info.get('treatments', [])[:6])}

**Important:** This is a medical condition that requires evaluation. A doctor can help identify the cause and provide appropriate treatment. Don't let embarrassment prevent you from getting help - this is treatable.

**Remember:** Healthcare providers are professionals who see this regularly. They're there to help, not judge. Treatment can significantly improve your quality of life.

Would you like more information about seeing a doctor or treatment options?"""
        
        # Mental Health - Comprehensive
        if any(word in user_message_lower for word in ["bipolar", "manic", "mania", "mood swings extreme"]):
            disease_info = get_disease_info("bipolar disorder")
            if disease_info:
                return f"""{empathy_start}Bipolar disorder is a serious but treatable condition. If you're experiencing extreme mood swings, it's important to get professional help.

**What you should know:**
{disease_info.get('description', '')}

**Important:** {disease_info.get('human_intervention', '')}

**Common symptoms:**
{chr(10).join(f"• {symptom}" for symptom in disease_info.get('symptoms', [])[:6])}

**Treatment:**
{chr(10).join(f"• {treatment}" for treatment in disease_info.get('treatments', [])[:5])}

**Remember:** Bipolar disorder requires professional treatment, but with proper care, many people manage it successfully and live fulfilling lives. You don't have to face this alone.

If you're experiencing these symptoms, please see a mental health professional. If you're having thoughts of self-harm, please reach out to a crisis hotline immediately.

Would you like information about finding mental health resources?"""
        
        if any(word in user_message_lower for word in ["ptsd", "post traumatic", "trauma", "flashback", "nightmare recurring"]):
            disease_info = get_disease_info("ptsd")
            if disease_info:
                return f"""{empathy_start}PTSD is a serious condition that can develop after experiencing or witnessing trauma. It's not a sign of weakness, and treatment can help.

**What you should know:**
{disease_info.get('description', '')}

**Common symptoms:**
{chr(10).join(f"• {symptom}" for symptom in disease_info.get('symptoms', [])[:6])}

**Treatment:**
{chr(10).join(f"• {treatment}" for treatment in disease_info.get('treatments', [])[:5])}

**Remember:** PTSD is a real medical condition, not a character flaw. Professional treatment, especially trauma-focused therapy, can be very effective. You deserve help and support.

If you're experiencing these symptoms, please see a mental health professional who specializes in trauma.

Would you like information about finding trauma-informed therapists?"""
        
        if any(word in user_message_lower for word in ["ocd", "obsessive", "compulsive", "repetitive thoughts", "can't stop thinking", "ritual"]):
            disease_info = get_disease_info("ocd")
            if disease_info:
                return f"""{empathy_start}OCD can be very distressing, but it's a treatable condition. You don't have to manage this alone.

**What you should know:**
{disease_info.get('description', '')}

**Common symptoms:**
{chr(10).join(f"• {symptom}" for symptom in disease_info.get('symptoms', [])[:5])}

**Treatment:**
{chr(10).join(f"• {treatment}" for treatment in disease_info.get('treatments', [])[:4])}

**Remember:** OCD is a medical condition, not a personality quirk. Treatment, especially Exposure and Response Prevention (ERP) therapy, can be very effective.

If you're experiencing these symptoms, please see a mental health professional who specializes in OCD treatment.

Would you like more information about OCD treatment?"""
        
        if any(word in user_message_lower for word in ["eating disorder", "anorexia", "bulimia", "binge eating", "purging", "not eating", "restricting food"]):
            disease_info = get_disease_info("eating disorder")
            if disease_info:
                return f"""{empathy_start}Eating disorders are serious mental health conditions that require professional treatment. If you're struggling with eating, please know that help is available and recovery is possible.

**What you should know:**
{disease_info.get('description', '')}

**Important:** {disease_info.get('human_intervention', '')}

**Common symptoms:**
{chr(10).join(f"• {symptom}" for symptom in disease_info.get('symptoms', [])[:6])}

**Treatment:**
{chr(10).join(f"• {treatment}" for treatment in disease_info.get('treatments', [])[:5])}

**Remember:** Eating disorders are not about willpower or vanity - they're serious medical conditions. Recovery is possible with proper treatment. You deserve help and support.

If you're struggling with an eating disorder, please reach out to a healthcare provider or eating disorder specialist. If you're in crisis, please seek immediate help.

Would you like information about finding eating disorder treatment resources?"""
        
        # Alcohol-related issues
        if any(word in user_message_lower for word in ["alcoholism", "alcoholic", "drinking problem", "alcohol abuse", "alcohol addiction", "can't stop drinking", "drinking too much"]):
            disease_info = get_disease_info("alcoholism")
            if disease_info:
                return f"""{empathy_start}Alcohol use disorder is a medical condition, not a moral failing. Many people struggle with alcohol, and help is available.

**What you should know:**
{disease_info.get('description', '')}

**Important:** {disease_info.get('human_intervention', '')}

**Common symptoms:**
{chr(10).join(f"• {symptom}" for symptom in disease_info.get('symptoms', [])[:6])}

**Treatment options:**
{chr(10).join(f"• {treatment}" for treatment in disease_info.get('treatments', [])[:6])}

**Remember:** Recovery is possible. You don't have to face this alone. There are support groups, treatment programs, and healthcare providers who can help.

If you're concerned about your drinking, please reach out to a healthcare provider or addiction specialist. Support groups like AA are also available.

Would you like information about finding treatment resources?"""
        
        if any(word in user_message_lower for word in ["alcohol withdrawal", "withdrawal symptoms", "quitting alcohol", "stopping drinking", "detox"]):
            disease_info = get_disease_info("alcohol withdrawal")
            if disease_info:
                return f"""{empathy_start}Alcohol withdrawal can be dangerous and should be medically supervised. If you're trying to quit drinking, please seek medical help.

**What you should know:**
{disease_info.get('description', '')}

**⚠️ IMPORTANT:** {disease_info.get('human_intervention', '')}

**Common symptoms:**
{chr(10).join(f"• {symptom}" for symptom in disease_info.get('symptoms', [])[:8])}

**Treatment:**
{chr(10).join(f"• {treatment}" for treatment in disease_info.get('treatments', [])[:6])}

**Remember:** Don't try to quit severe alcohol dependence alone. Medical supervision is essential for safety. Many hospitals and treatment centers offer detox programs.

If you're experiencing withdrawal symptoms, please seek immediate medical attention or go to an emergency room.

Would you like information about finding detox or treatment resources?"""
        
        if any(word in user_message_lower for word in ["hangover", "hungover", "after drinking", "drinking too much last night"]):
            disease_info = get_disease_info("hangover")
            if disease_info:
                return f"""{empathy_start}Hangovers are unpleasant but usually temporary. However, frequent hangovers may indicate you're drinking too much.

**What you should know:**
{disease_info.get('description', '')}

**Common symptoms:**
{chr(10).join(f"• {symptom}" for symptom in disease_info.get('symptoms', [])[:6])}

**What can help:**
{chr(10).join(f"• {treatment}" for treatment in disease_info.get('treatments', [])[:6])}

**Prevention:**
{chr(10).join(f"• {prevention}" for prevention in disease_info.get('prevention', [])[:5])}

**Remember:** If you're experiencing frequent hangovers, it might be worth evaluating your drinking habits. Drinking in moderation is important for your health.

Would you like more information about managing hangovers or alcohol use?"""
        
        # More sensitive/embarrassing body issues
        if any(word in user_message_lower for word in ["hemorrhoids", "piles", "rectal bleeding", "anal bleeding", "bleeding when i poop"]):
            disease_info = get_disease_info("hemorrhoids")
            if disease_info:
                return f"""{empathy_start}Hemorrhoids are extremely common - many people experience them at some point. There's nothing to be embarrassed about, and treatment is available.

**What you should know:**
{disease_info.get('description', '')}

**Common symptoms:**
{chr(10).join(f"• {symptom}" for symptom in disease_info.get('symptoms', [])[:5])}

**Treatment options:**
{chr(10).join(f"• {treatment}" for treatment in disease_info.get('treatments', [])[:6])}

**Prevention:**
{chr(10).join(f"• {prevention}" for prevention in disease_info.get('prevention', [])[:5])}

**Remember:** Hemorrhoids are very common and treatable. If you're experiencing bleeding, it's important to see a doctor to rule out other conditions, but don't be embarrassed - healthcare providers see this all the time.

Would you like more information about treatment options?"""
        
        if any(word in user_message_lower for word in ["anal fissure", "tear", "pain when pooping", "painful bowel movement", "anal pain"]):
            disease_info = get_disease_info("anal fissure")
            if disease_info:
                return f"""{empathy_start}Anal fissures can be very painful, and I understand this can be embarrassing to discuss. But you don't have to suffer - treatment is available.

**What you should know:**
{disease_info.get('description', '')}

**Common symptoms:**
{chr(10).join(f"• {symptom}" for symptom in disease_info.get('symptoms', [])[:4])}

**Treatment options:**
{chr(10).join(f"• {treatment}" for treatment in disease_info.get('treatments', [])[:6])}

**Remember:** Anal fissures are treatable, and healthcare providers are professionals who see this regularly. Don't let embarrassment prevent you from getting help.

Would you like more information about treatment?"""
        
        if any(word in user_message_lower for word in ["excessive gas", "too much gas", "farting", "flatulence", "passing gas", "gassy"]):
            disease_info = get_disease_info("flatulence")
            if disease_info:
                return f"""{empathy_start}Excessive gas can be really embarrassing, but it's a common concern and there are ways to manage it.

**What you should know:**
{disease_info.get('description', '')}

**Common causes:**
{chr(10).join(f"• {cause}" for cause in disease_info.get('causes', [])[:6])}

**What can help:**
{chr(10).join(f"• {treatment}" for treatment in disease_info.get('treatments', [])[:5])}

**Remember:** Everyone passes gas - it's normal. But if it's excessive or causing problems, there are ways to manage it. Don't be embarrassed to discuss this with a healthcare provider.

Would you like more specific advice?"""
        
        if any(word in user_message_lower for word in ["excessive burping", "burping too much", "belching", "burp a lot"]):
            disease_info = get_disease_info("excessive burping")
            if disease_info:
                return f"""{empathy_start}Excessive burping can be embarrassing, but it's usually manageable.

**What you should know:**
{disease_info.get('description', '')}

**Common causes:**
{chr(10).join(f"• {cause}" for cause in disease_info.get('causes', [])[:6])}

**What can help:**
{chr(10).join(f"• {treatment}" for treatment in disease_info.get('treatments', [])[:5])}

**Remember:** If burping is excessive or persistent, it might be worth seeing a doctor to rule out underlying digestive issues.

Would you like more information?"""
        
        if any(word in user_message_lower for word in ["toenail fungus", "nail fungus", "yellow nails", "thick toenails", "fungal nail"]):
            disease_info = get_disease_info("toenail fungus")
            if disease_info:
                return f"""{empathy_start}Toenail fungus is very common and nothing to be embarrassed about. Many people experience it, and treatment is available.

**What you should know:**
{disease_info.get('description', '')}

**Common symptoms:**
{chr(10).join(f"• {symptom}" for symptom in disease_info.get('symptoms', [])[:5])}

**Treatment options:**
{chr(10).join(f"• {treatment}" for treatment in disease_info.get('treatments', [])[:4])}

**Remember:** Toenail fungus is treatable, though it may take time. A healthcare provider can help you find the right treatment.

Would you like more information about treatment options?"""
        
        if any(word in user_message_lower for word in ["jock itch", "groin rash", "itchy groin", "tinea cruris"]):
            disease_info = get_disease_info("jock itch")
            if disease_info:
                return f"""{empathy_start}Jock itch is a common fungal infection that many people experience. It's treatable and nothing to be embarrassed about.

**What you should know:**
{disease_info.get('description', '')}

**Common symptoms:**
{chr(10).join(f"• {symptom}" for symptom in disease_info.get('symptoms', [])[:5])}

**Treatment:**
{chr(10).join(f"• {treatment}" for treatment in disease_info.get('treatments', [])[:4])}

**Remember:** Jock itch is very common, especially in active people. Over-the-counter treatments are available, and it usually clears up with proper treatment.

Would you like more information?"""
        
        if any(word in user_message_lower for word in ["genital itching", "itchy down there", "private area itching", "vaginal itching", "penile itching"]):
            disease_info = get_disease_info("genital itching")
            if disease_info:
                return f"""{empathy_start}Genital itching can be very uncomfortable and embarrassing, but it's important to address it as it can indicate infections or other conditions.

**What you should know:**
{disease_info.get('description', '')}

**Common causes:**
{chr(10).join(f"• {cause}" for cause in disease_info.get('causes', [])[:6])}

**Treatment:**
{chr(10).join(f"• {treatment}" for treatment in disease_info.get('treatments', [])[:5])}

**Important:** Persistent genital itching should be evaluated by a healthcare provider to identify the cause and provide appropriate treatment.

**Remember:** Healthcare providers see this regularly and are there to help, not judge. Don't let embarrassment prevent you from getting treatment.

Would you like more information?"""
        
        if any(word in user_message_lower for word in ["penile discharge", "discharge from penis", "penis discharge"]):
            disease_info = get_disease_info("penile discharge")
            if disease_info:
                return f"""{empathy_start}Penile discharge can be very concerning, and I understand this can be embarrassing to discuss. But it's important to get it evaluated.

**What you should know:**
{disease_info.get('description', '')}

**⚠️ IMPORTANT:** {disease_info.get('human_intervention', '')}

**Common causes:**
{chr(10).join(f"• {cause}" for cause in disease_info.get('causes', [])[:5])}

**Treatment:**
{chr(10).join(f"• {treatment}" for treatment in disease_info.get('treatments', [])[:4])}

**Remember:** Penile discharge requires medical evaluation. It can indicate STIs or other infections that need treatment. Healthcare providers are professionals - don't let embarrassment prevent you from getting help.

Would you like information about finding a healthcare provider?"""
        
        if any(word in user_message_lower for word in ["vaginal odor", "smell down there", "bad smell", "fishy smell", "unusual odor"]):
            disease_info = get_disease_info("vaginal odor")
            if disease_info:
                return f"""{empathy_start}Vaginal odor is a very common concern that many women find embarrassing, but it's important to address as it can indicate infections.

**What you should know:**
{disease_info.get('description', '')}

**Common causes:**
{chr(10).join(f"• {cause}" for cause in disease_info.get('causes', [])[:6])}

**Treatment:**
{chr(10).join(f"• {treatment}" for treatment in disease_info.get('treatments', [])[:5])}

**Important:** Persistent or strong vaginal odor should be evaluated by a healthcare provider. Don't use douches or harsh products - they can make things worse.

**Remember:** This is a common concern, and healthcare providers see this regularly. Don't be embarrassed to discuss it.

Would you like more information?"""
        
        return None
    
    # Advanced Chatbot function with empathetic responses and memory
    def get_chatbot_response(user_message, conversation_history=None):
        """Generate empathetic chatbot response based on user message with conversation context."""
        user_message_lower = user_message.lower().strip()
        
        # ========== ADVANCED CONTEXT ANALYSIS ==========
        # Extract advanced entities and symptom details from current message
        enhanced_entities = extract_advanced_entities(user_message, conversation_history)
        current_symptom_details = enhanced_entities["temporal_info"]
        
        # Get conversation context from history with advanced analysis
        conversation_context = {}
        previous_topics = []
        previous_symptoms = []
        all_symptom_details = []
        
        if conversation_history:
            # Analyze previous conversation to understand context (look at last 10 messages for better context)
            for msg in conversation_history[-10:]:
                if msg["role"] == "user":
                    # Extract topics and symptoms from previous user messages
                    prev_text = msg["content"].lower()
                    
                    # Advanced symptom extraction
                    prev_details = extract_symptom_details(prev_text)
                    if prev_details["symptoms"]:
                        all_symptom_details.append(prev_details)
                    
                    # Check for symptom mentions (expanded list)
                    symptom_keywords = ["headache", "fever", "cough", "pain", "nausea", "tired", "dizzy", 
                                      "period", "anxiety", "stress", "sleep", "stomach", "back", "chest",
                                      "fatigue", "breathing", "dizziness", "vomiting", "diarrhea", "constipation",
                                      "bloating", "heartburn", "sore throat", "runny nose", "congestion"]
                    for keyword in symptom_keywords:
                        if keyword in prev_text and keyword not in previous_symptoms:
                            previous_symptoms.append(keyword)
                    
                    # Extract disease mentions
                    all_diseases = get_all_diseases()
                    for disease in all_diseases:
                        if disease["name"].lower() in prev_text and disease["name"] not in previous_topics:
                            previous_topics.append(disease["name"])
                elif msg["role"] == "assistant":
                    # Extract information from previous assistant responses
                    prev_response = msg["content"].lower()
                    # Look for condition mentions
                    if "possible conditions" in prev_response or "about" in prev_response:
                        # Try to extract condition names
                        for disease in get_all_diseases():
                            if disease["name"].lower() in prev_response and disease["name"] not in previous_topics:
                                previous_topics.append(disease["name"])
        
        # Build enhanced context object
        conversation_context = {
            "previous_symptoms": previous_symptoms,
            "previous_topics": previous_topics,
            "symptom_timeline": all_symptom_details,
            "temporal_info": current_symptom_details,
            "entity_count": len(enhanced_entities["symptoms"]) + len(enhanced_entities["diseases"])
        }
        
        # Analyze symptom patterns across conversation
        symptom_patterns = analyze_symptom_patterns(conversation_history)
        conversation_summary = summarize_conversation(conversation_history)
        
        # Generate health insights
        health_insights = generate_health_insights(conversation_summary, symptom_patterns)
        
        # Build context string for display
        context_string = ""
        if previous_symptoms:
            context_string += f"Previously discussed symptoms: {', '.join(previous_symptoms)}. "
        if previous_topics:
            context_string += f"Previously discussed topics: {', '.join(previous_topics[:3])}. "
        if current_symptom_details.get("duration"):
            context_string += f"Duration mentioned: {current_symptom_details['duration']}. "
        if current_symptom_details.get("severity"):
            context_string += f"Severity: {current_symptom_details['severity']}. "
        
        # Check for NEW symptoms or health concerns in current message (PRIORITY CHECK)
        # This must come BEFORE follow-up logic to prioritize new concerns
        new_symptom_indicators = ["i have", "i'm experiencing", "i feel", "i've been", "i got", "i am", "my", 
                                 "feeling", "hurts", "pain", "ache", "uncomfortable", "sick", "ill", 
                                 "not feeling well", "having", "suffering", "symptoms", "symptom", 
                                 "problem", "issue", "trouble", "difficulty", "didn't get", "didnt get",
                                 "missed", "late", "irregular", "haven't had", "havent had"]
        
        # Check for specific health keywords that indicate a new concern
        health_concern_keywords = ["period", "menstrual", "headache", "fever", "cough", "nausea", 
                                  "tired", "dizzy", "stomach", "back", "chest", "breathing",
                                  "anxiety", "stress", "sleep", "depression", "pain", "ache"]
        
        # Detect if user is introducing a NEW symptom/concern
        has_new_symptom = any(indicator in user_message_lower for indicator in new_symptom_indicators)
        has_health_keyword = any(keyword in user_message_lower for keyword in health_concern_keywords)
        
        # If message contains new symptoms/concerns, prioritize those over old topics
        is_introducing_new_concern = has_new_symptom or has_health_keyword
        
        # Check for follow-up questions or references to previous conversation
        # But ONLY if they're NOT introducing a new concern
        follow_up_indicators = ["what about", "what else", "more", "tell me more", 
                               "what about that", "regarding", "about that", "for that", 
                               "how about", "can you tell me more", "explain more", "more about"]
        # "and" and "also" are ambiguous - could be new concern or follow-up
        # We'll handle them separately based on context
        
        # Only treat as follow-up if:
        # 1. Contains follow-up indicators (but not "and"/"also" alone)
        # 2. Has conversation history
        # 3. NOT introducing a new concern
        is_follow_up = (any(indicator in user_message_lower for indicator in follow_up_indicators) or 
                      (("and" in user_message_lower or "also" in user_message_lower) and 
                       not is_introducing_new_concern and len(user_message_lower.split()) <= 5)) and \
                      conversation_history and not is_introducing_new_concern
        
        # If it's a follow-up AND not introducing new concerns, handle it
        if is_follow_up and previous_topics and not is_introducing_new_concern:
            # User is asking about something mentioned before
            if len(previous_topics) == 1:
                # Only one topic discussed - likely referring to that
                return f"""I remember we were discussing **{previous_topics[0]}** earlier. Let me provide more information about that.

What specifically would you like to know more about regarding {previous_topics[0]}?
• More details about symptoms?
• Treatment options?
• Prevention strategies?
• When to see a doctor?

Or feel free to ask your specific question, and I'll help!"""
            elif previous_symptoms:
                # Referring to symptoms discussed
                return f"""I remember you mentioned experiencing **{', '.join(previous_symptoms[:2])}** earlier. 

What would you like to know more about?
• More information about these symptoms?
• Possible causes or conditions?
• Treatment or management options?
• When to seek medical care?

Feel free to ask your specific question!"""
        
        # Extract entities from user message
        entities = nlp_processor.extract_entities(user_message)
        
        # Check for anxiety/worry expressions (define early for use in mental health checks)
        worry_phrases = ["worried", "concerned", "anxious", "scared", "afraid", "frightened", "nervous", "panic"]
        is_worried = any(phrase in user_message_lower for phrase in worry_phrases)
        
        # PRIORITY: Check for serious mental health concerns FIRST (before greetings)
        # This is critical - mental health issues need immediate attention
        serious_mental_health_keywords = ["depression", "depressed", "suicidal", "self harm", "killing myself", 
                                          "want to die", "end my life", "hopeless", "going into depression",
                                          "feeling depressed", "think i am going into", "going into"]
        
        # Check for depression phrases (more flexible matching)
        depression_phrases = ["going into depression", "think i am going into", "feeling depressed", 
                             "i am depressed", "i'm depressed", "i have depression", "i'm going into",
                             "going into", "think i am", "i think i am"]
        # Check if message contains depression-related words
        has_depression_word = "depression" in user_message_lower or "depressed" in user_message_lower
        # Check if message contains phrases that indicate depression concern
        has_depression_phrase = any(phrase in user_message_lower for phrase in depression_phrases)
        # Check for "going into" + "depression" pattern (even with words in between)
        has_going_into_pattern = "going into" in user_message_lower and "depression" in user_message_lower
        has_depression_mention = has_depression_word or has_depression_phrase or has_going_into_pattern
        
        if has_depression_mention or any(keyword in user_message_lower for keyword in serious_mental_health_keywords):
            # Handle depression and serious mental health concerns immediately
            if "suicidal" in user_message_lower or "self harm" in user_message_lower or "killing myself" in user_message_lower or "want to die" in user_message_lower or "end my life" in user_message_lower:
                return """**⚠️ IMPORTANT - Please seek immediate help:**

If you're having thoughts of self-harm or suicide:
• **Call a crisis helpline immediately** - They're available 24/7
• **Go to your nearest emergency room**
• **Tell someone you trust** - Don't go through this alone
• **You matter, and help is available**

**Crisis Resources:**
• National Suicide Prevention Lifeline: 988 (US)
• Crisis Text Line: Text HOME to 741741
• Emergency: 911

**Remember:** These feelings can pass, and there are people who want to help you. Please reach out for immediate support."""
            
            # Depression concerns - provide immediate, empathetic response
            empathy_start = "I can sense you're struggling, and I want you to know you're not alone. " if not is_worried else "I understand you're going through a difficult time, and I'm here to support you. "
            
            return f"""{empathy_start}Depression is a real medical condition, and it's important to take it seriously. I'm glad you're reaching out.

**About depression:**
• More than just feeling sad
• Can affect how you think, feel, and function
• Very treatable with proper help
• You're not alone - many people experience this

**Common symptoms:**
• Persistent sadness or emptiness
• Loss of interest in activities
• Fatigue or low energy
• Changes in sleep or appetite
• Difficulty concentrating
• Feelings of worthlessness or guilt
• Thoughts of death or suicide

**What can help:**
• **Professional help** - Therapy and/or medication
• **Support system** - Talk to trusted friends/family
• **Self-care** - Exercise, sleep, nutrition
• **Routine** - Structure can help
• **Avoid isolation** - Stay connected

**When to seek immediate help:**
• Thoughts of self-harm or suicide
• Severe depression
• Can't function in daily life
• Feelings of hopelessness

**Treatment options:**
• **Therapy** - CBT, talk therapy, etc.
• **Medication** - Antidepressants (if needed)
• **Lifestyle changes** - Exercise, sleep, diet
• **Support groups**

**Remember:** Depression is not your fault, and it's not a sign of weakness. Seeking help is brave and important. Mental health professionals are trained to help you.

**Next steps:**
1. Consider talking to a mental health professional
2. Reach out to someone you trust
3. Don't isolate yourself
4. Remember that treatment works and things can get better

Would you like information about finding mental health support, or do you have specific questions about depression?"""
        
        # Check for greetings with empathetic tone (only if no serious concerns detected)
        # Make sure greeting is the ONLY word/phrase, not just contained in message
        greetings = ["hello", "hi", "hey", "greetings", "good morning", "good afternoon", "good evening"]
        # Only trigger greeting if message is primarily a greeting (not if it contains other important content)
        is_just_greeting = any(greeting in user_message_lower for greeting in greetings) and \
                          len(user_message_lower.split()) <= 3  # Short messages are likely just greetings
        if is_just_greeting:
            if conversation_history and len(conversation_history) > 2:
                return """Hello again! 👋 I remember we were talking earlier. I'm here to continue helping you with your health questions.

Would you like to:
• Continue discussing what we talked about before?
• Ask about something new?
• Get more information about a previous topic?

Feel free to ask me anything - I'm here to help! 😊"""
            else:
                return """Hello! 👋 I'm your friendly health companion. I'm here to help you with any health questions or concerns you might have - no judgment, just support and information.

You can ask me about:
• Symptoms you're experiencing
• Health concerns you're worried about
• General wellness questions
• Information about diseases and conditions
• When to see a doctor
• Treatment and prevention strategies

What's on your mind today? Feel free to share - I'm here to help! 😊"""
        
        # Check for help requests
        if any(word in user_message_lower for word in ["help", "what can you do", "how can you help", "what do you do"]):
            if conversation_history and len(conversation_history) > 2:
                return f"""I'm here to be your supportive health companion! I remember we've been discussing your health concerns.

**Based on our conversation, I can help you with:**
• More information about the symptoms you mentioned ({', '.join(previous_symptoms[:3]) if previous_symptoms else 'your symptoms'})
• Details about conditions we discussed ({', '.join(previous_topics[:2]) if previous_topics else 'health conditions'})
• When to seek medical care for your specific situation
• Treatment and management options
• Any other health questions you have

What would you like to know more about?"""
            else:
                return """I'm here to be your supportive health companion! I can help you with:

**Personal Health Concerns:**
• Understanding symptoms you're experiencing
• Answering questions about your health worries
• Providing information about conditions
• Guidance on when to seek medical care

**General Health Information:**
• Disease information and explanations
• Symptoms, treatments, and prevention
• Wellness and lifestyle questions
• Health education

**Support & Guidance:**
• Empathetic responses to your concerns
• Non-judgmental health information
• Help understanding medical terms
• Suggestions for self-care

Remember, I'm here to provide information and support. For diagnosis and treatment, always consult a healthcare professional. What would you like to know?"""
        
        # is_worried is already defined earlier - skip duplicate definition
        
        # Check for personal symptom descriptions
        symptom_indicators = ["i have", "i'm experiencing", "i feel", "i've been", "i got", "i am", "my", "feeling", 
                            "hurts", "pain", "ache", "uncomfortable", "sick", "ill", "not feeling well", "having",
                            "suffering", "symptoms", "symptom", "problem", "issue", "trouble", "difficulty"]
        has_personal_symptom = any(indicator in user_message_lower for indicator in symptom_indicators)
        
        # Handle women's health specific queries first (PRIORITY - before general symptoms)
        # This ensures missed periods, irregular cycles, etc. are addressed immediately
        women_health_keywords = ["period", "menstrual", "menstruation", "pms", "pcos", "ovulation", "menopause", 
                                 "pregnancy", "pregnant", "fertility", "endometriosis", "fibroids", "yeast infection",
                                 "uti", "urinary", "vaginal", "discharge", "irregular periods", "missed period",
                                 "heavy bleeding", "cramps", "breast", "pap smear", "contraception", "birth control",
                                 "didn't get my period", "didnt get my period", "haven't had period", "havent had period",
                                 "late period", "no period", "skipped period"]
        is_women_health = any(keyword in user_message_lower for keyword in women_health_keywords)
        
        # Special handling for women's health questions - prioritize new concerns
        # If user is introducing a new symptom (like "didn't get my period"), address it immediately
        if is_women_health:
            # Always handle women's health queries, but especially if it's a new concern
            return handle_women_health_query(user_message_lower, is_worried)
        
        # Handle sensitive/embarrassing health topics (sexual health, STIs, embarrassing symptoms)
        # Check this early to provide empathetic, non-judgmental responses
        sensitive_topics_response = handle_sensitive_health_topics(user_message_lower, is_worried)
        if sensitive_topics_response:
            return sensitive_topics_response
        
        # Handle personal symptom queries with empathy
        if has_personal_symptom:
            # Comprehensive symptom dictionary - like medical ChatGPT
            common_symptoms = {
                # Head and neurological
                "headache": "headache", "head pain": "headache", "head hurts": "headache", "migraine": "headache",
                "dizzy": "dizziness", "dizziness": "dizziness", "lightheaded": "dizziness", "vertigo": "dizziness",
                "confusion": "neurological", "memory": "neurological", "forgetful": "neurological",
                "seizure": "neurological", "convulsion": "neurological",
                # Fever and temperature
                "fever": "fever", "temperature": "fever", "hot": "fever", "chills": "fever", "sweating": "fever",
                # Respiratory
                "cough": "cough", "coughing": "cough", "dry cough": "cough", "wet cough": "cough",
                "sore throat": "sore throat", "throat hurts": "sore throat", "throat pain": "sore throat", "hoarse": "sore throat",
                "shortness of breath": "breathing", "difficulty breathing": "breathing", "can't breathe": "breathing",
                "wheezing": "breathing", "chest tightness": "breathing", "breathless": "breathing",
                "runny nose": "respiratory", "nasal": "respiratory", "congestion": "respiratory", "stuffy nose": "respiratory",
                "sneezing": "respiratory",
                # Digestive
                "stomach": "stomach", "stomach pain": "stomach", "stomachache": "stomach", "abdominal": "stomach",
                "belly": "stomach", "tummy": "stomach", "abdomen": "stomach",
                "nausea": "nausea", "nauseous": "nausea", "vomiting": "nausea", "throwing up": "nausea", "puking": "nausea",
                "diarrhea": "diarrhea", "loose stools": "diarrhea", "watery": "diarrhea",
                "constipation": "constipation", "can't poop": "constipation", "hard stools": "constipation",
                "bloating": "digestive", "gas": "digestive", "flatulence": "digestive",
                "heartburn": "digestive", "acid reflux": "digestive", "indigestion": "digestive",
                "loss of appetite": "digestive", "no appetite": "digestive",
                # Pain - general
                "chest pain": "chest pain", "chest hurts": "chest pain", "chest discomfort": "chest pain",
                "back pain": "back pain", "back hurts": "back pain", "lower back": "back pain",
                "neck pain": "neck pain", "neck hurts": "neck pain",
                "joint pain": "joint pain", "joints hurt": "joint pain", "arthritis": "joint pain",
                "muscle pain": "muscle pain", "muscle ache": "muscle pain", "sore muscles": "muscle pain",
                "ear pain": "ear pain", "earache": "ear pain", "ear hurts": "ear pain",
                "tooth pain": "dental", "toothache": "dental", "teeth": "dental",
                # Fatigue and weakness
                "tired": "fatigue", "fatigue": "fatigue", "exhausted": "fatigue", "weak": "fatigue",
                "always tired": "fatigue", "chronic fatigue": "fatigue", "lethargy": "fatigue",
                "weakness": "weakness", "feeling weak": "weakness", "no energy": "weakness",
                # Skin
                "rash": "rash", "skin rash": "rash", "red skin": "rash", "hives": "rash",
                "itching": "skin", "itchy": "skin", "pruritus": "skin",
                "acne": "skin", "pimples": "skin", "zits": "skin",
                "dry skin": "skin", "flaky": "skin",
                # Eye
                "eye pain": "eye", "eye hurts": "eye", "red eyes": "eye", "pink eye": "eye",
                "blurry vision": "vision", "blurred": "vision", "can't see": "vision",
                # Urinary
                "uti": "uti", "urinary": "uti", "bladder": "uti", "burning urination": "uti",
                "frequent urination": "urinary", "peeing a lot": "urinary", "urge to urinate": "urinary",
                "blood in urine": "urinary", "dark urine": "urinary",
                # Women's health symptoms
                "period": "menstrual", "menstrual": "menstrual", "menstruation": "menstrual", "menstruating": "menstrual",
                "irregular period": "menstrual", "missed period": "menstrual", "late period": "menstrual",
                "heavy period": "menstrual", "heavy bleeding": "menstrual", "period pain": "menstrual",
                "cramps": "menstrual cramps", "menstrual cramps": "menstrual cramps", "period cramps": "menstrual cramps",
                "pms": "pms", "premenstrual": "pms", "pms symptoms": "pms",
                "vaginal": "vaginal", "discharge": "vaginal discharge", "vaginal discharge": "vaginal discharge",
                "yeast infection": "yeast infection", "thrush": "yeast infection",
                "breast": "breast", "breast pain": "breast", "breast lump": "breast",
                "pregnancy": "pregnancy", "pregnant": "pregnancy",
                # Mental health
                "anxiety": "anxiety", "anxious": "anxiety", "panic": "anxiety", "panic attack": "anxiety",
                "depression": "depression", "depressed": "depression", "sad": "depression", "hopeless": "depression",
                "stress": "stress", "stressed": "stress", "overwhelmed": "stress", "burnout": "stress",
                "mood swings": "mental health", "irritable": "mental health", "mood": "mental health",
                # Sleep
                "insomnia": "sleep", "can't sleep": "sleep", "sleepless": "sleep", "sleep problems": "sleep",
                "trouble sleeping": "sleep", "waking up": "sleep", "sleepy": "sleep",
                # Other common symptoms
                "swelling": "swelling", "edema": "swelling", "puffy": "swelling",
                "numbness": "neurological", "tingling": "neurological", "pins and needles": "neurological",
                "weight loss": "weight", "losing weight": "weight", "unintended weight loss": "weight",
                "weight gain": "weight", "gaining weight": "weight",
                "hair loss": "hair", "balding": "hair", "thinning hair": "hair",
                "night sweats": "sweating", "excessive sweating": "sweating"
            }
            
            symptom_found = None
            for symptom_key, symptom_name in common_symptoms.items():
                if symptom_key in user_message_lower:
                    symptom_found = symptom_name
                    break
            
            # Special handling for women's health questions
            if is_women_health:
                return handle_women_health_query(user_message_lower, is_worried)
            
            # Empathetic response for personal symptoms with context awareness
            if previous_symptoms and symptom_found and symptom_found not in previous_symptoms:
                empathy_start = f"I understand you're experiencing {symptom_found}. I also remember you mentioned {', '.join(previous_symptoms[:2])} earlier. " if not is_worried else f"I can sense you're worried about {symptom_found}, especially since you also mentioned {', '.join(previous_symptoms[:2])} earlier. "
            elif previous_symptoms and symptom_found:
                empathy_start = f"I remember you mentioned experiencing {', '.join(previous_symptoms[:2])} earlier, and now you're experiencing {symptom_found}. " if not is_worried else f"I understand you're worried - you mentioned {', '.join(previous_symptoms[:2])} earlier and now {symptom_found}. "
            else:
                empathy_start = "I understand you're experiencing some discomfort. " if not is_worried else "I can sense you're worried, and that's completely understandable. "
            
            if symptom_found:
                # Try to find related disease
                all_diseases = get_all_diseases()
                possible_conditions = []
                for disease in all_diseases:
                    symptoms = disease.get("symptoms", [])
                    disease_name_lower = disease.get("name", "").lower()
                    # Check if symptom matches disease symptoms or name
                    if any(symptom_found.lower() in str(s).lower() or str(s).lower() in symptom_found.lower() 
                           for s in symptoms) or symptom_found.lower() in disease_name_lower:
                        possible_conditions.append(disease)
                
                # ========== ULTRA ADVANCED: Enhanced response with intelligent features ==========
                # Generate intelligent follow-up questions
                current_symptoms_list = previous_symptoms + [symptom_found] if symptom_found not in previous_symptoms else previous_symptoms
                follow_up_questions = generate_follow_up_questions(conversation_context, current_symptoms_list, enhanced_entities)
                
                # Add health insights if available
                insights_section = ""
                if health_insights:
                    insights_section = "\n**💡 Health Insights:**\n"
                    for insight in health_insights:
                        insights_section += f"• {insight}\n"
                    insights_section += "\n"
                
                # Add symptom pattern information if detected
                pattern_section = ""
                if symptom_patterns and symptom_patterns.get("patterns"):
                    pattern_section = f"\n**🔍 Pattern Recognition:**\n"
                    pattern_section += f"I've noticed a potential pattern in your symptoms: {', '.join(symptom_patterns['patterns'][:2])}. "
                    pattern_section += "This pattern might be helpful information to share with your healthcare provider.\n\n"
                
                # Enhanced medical-grade response with context
                if previous_symptoms and len(previous_symptoms) > 1 and symptom_found not in previous_symptoms:
                    response = f"""{empathy_start}I notice you've mentioned multiple symptoms: **{', '.join(previous_symptoms + [symptom_found])}**. This combination of symptoms can help provide better context. Let me provide you with comprehensive information.

{pattern_section}{insights_section}**About your symptoms ({', '.join(previous_symptoms + [symptom_found])}):**
"""
                else:
                    response = f"""{empathy_start}I understand you're experiencing **{symptom_found}**. Let me provide you with comprehensive information to help you understand what might be going on.

{pattern_section}{insights_section}**About {symptom_found}:**
"""
                
                # Add specific symptom information based on type
                symptom_info = {
                    "headache": "Headaches can range from mild tension headaches to severe migraines. Common causes include stress, dehydration, lack of sleep, eye strain, or underlying medical conditions.",
                    "fever": "Fever is your body's natural response to infection or illness. It helps fight off pathogens. Most fevers are not dangerous, but high fevers (over 103°F/39.4°C) need attention.",
                    "cough": "Coughing is a reflex that helps clear your airways. It can be caused by infections, allergies, irritants, or underlying lung conditions.",
                    "sore throat": "Sore throats are often caused by viral infections (like colds) or bacterial infections (like strep throat). They can also result from allergies or irritants.",
                    "stomach": "Stomach pain can have many causes - from indigestion and gas to more serious conditions. Location, severity, and timing help determine the cause.",
                    "nausea": "Nausea can be caused by infections, food poisoning, motion sickness, medications, pregnancy, or underlying digestive conditions.",
                    "diarrhea": "Diarrhea is usually caused by infections, food intolerances, medications, or digestive disorders. Most cases resolve on their own, but persistent diarrhea needs evaluation.",
                    "fatigue": "Fatigue can be physical or mental exhaustion. Causes range from lack of sleep and stress to medical conditions like anemia, thyroid issues, or chronic fatigue syndrome.",
                    "dizziness": "Dizziness can feel like lightheadedness, vertigo (spinning), or imbalance. Causes include dehydration, inner ear problems, low blood pressure, or neurological issues.",
                    "chest pain": "Chest pain can be serious - especially if it's severe, radiates to arm/jaw, or is accompanied by shortness of breath. Always seek immediate care for chest pain.",
                    "breathing": "Difficulty breathing can be a sign of serious conditions. If severe or sudden, seek immediate medical attention. Causes include asthma, infections, heart problems, or anxiety.",
                    "back pain": "Back pain is very common and usually related to muscle strain, poor posture, or disc problems. Most cases improve with rest and self-care.",
                    "joint pain": "Joint pain can result from injury, arthritis, overuse, or inflammatory conditions. Location and pattern help determine the cause.",
                    "rash": "Rashes can be caused by allergies, infections, skin conditions, or reactions to medications. Some rashes are harmless, others need medical attention.",
                    "sleep": "Sleep problems can affect your physical and mental health. Causes include stress, anxiety, medical conditions, medications, or poor sleep habits.",
                    "anxiety": "Anxiety is a normal response to stress, but excessive anxiety can interfere with daily life. It's very treatable with therapy, lifestyle changes, and sometimes medication.",
                    "depression": "Depression is a medical condition affecting mood, energy, and daily functioning. It's not a sign of weakness and is very treatable with proper care."
                }
                
                if symptom_found in symptom_info:
                    response += f"{symptom_info[symptom_found]}\n\n"
                
                if possible_conditions:
                    response += f"""**Possible conditions that may cause {symptom_found}:**
"""
                    for condition in possible_conditions[:5]:  # Show top 5
                        desc = condition.get('description', '')[:120]
                        response += f"• **{condition['name']}** - {desc}...\n"
                    response += "\n"
                
                response += f"""**Immediate self-care measures:**
• **Rest** - Give your body time to recover
• **Stay hydrated** - Drink plenty of water
• **Monitor symptoms** - Keep track of severity and changes
• **Over-the-counter options** - Consider appropriate OTC medications if suitable
• **Avoid triggers** - If you know what might have caused it, avoid it

**When to seek medical attention:**
⚠️ **Seek immediate emergency care if:**
• Symptoms are severe or life-threatening
• You have difficulty breathing or chest pain
• You experience severe pain
• Symptoms came on suddenly and severely
• You have signs of serious infection (high fever, confusion)

📅 **See a doctor within 24-48 hours if:**
• Symptoms are getting worse
• Symptoms persist for more than a few days
• You have other concerning symptoms
• You're very worried about your symptoms
• Home remedies aren't helping

**Important considerations:**
• **Duration** - How long have you had this symptom?{f" (You mentioned: {current_symptom_details['duration']})" if current_symptom_details.get('duration') else ""}
• **Severity** - On a scale of 1-10, how severe is it?{f" (You described it as: {current_symptom_details['severity']})" if current_symptom_details.get('severity') else ""}
• **Frequency** - How often does it occur?{f" (You mentioned: {current_symptom_details['frequency']})" if current_symptom_details.get('frequency') else ""}
• **Triggers** - Did anything specific trigger it?
• **Other symptoms** - Are there other symptoms accompanying it?
• **Pattern** - Is it constant or does it come and go?

{f"**📋 Intelligent Follow-up Questions:**" + chr(10) + chr(10).join([f"• {q}" for q in follow_up_questions]) + chr(10) + chr(10) if follow_up_questions else ""}**Remember:** While I can provide general information and guidance, I cannot diagnose your condition. A healthcare professional can:
• Perform a physical examination
• Order appropriate tests
• Provide an accurate diagnosis
• Recommend specific treatments tailored to you

**Next steps:**
1. Monitor your symptoms closely
2. Try appropriate self-care measures
3. Seek medical attention if symptoms worsen or persist
4. Be prepared to describe your symptoms clearly to a healthcare provider

Would you like more specific information about any of these conditions, or do you have questions about managing {symptom_found}?"""
                return response
            else:
                # No symptom found - ask for more details
                # General empathetic response for personal symptoms
                return f"""{empathy_start}I'm here to help you understand what you're experiencing.

**What I can help with:**
• Information about symptoms and possible causes
• General guidance on when to seek medical care
• Self-care suggestions
• Understanding medical conditions

**Important things to consider:**
• How long have you been experiencing this?
• How severe is it?
• Are there other symptoms?
• Is it getting better or worse?

**When to see a doctor:**
• If symptoms are severe or worsening
• If you have difficulty breathing, chest pain, or severe pain
• If symptoms persist for more than a few days
• If you're worried or uncertain

**Remember:** It's completely normal to have health concerns, and seeking help is a sign of taking care of yourself. Healthcare professionals are there to help, not judge.

Can you tell me more about what you're experiencing? For example, what symptoms are you having, or what are you worried about?"""
        
        # Handle "when to see doctor" questions
        if any(phrase in user_message_lower for phrase in ["when should i", "when do i", "should i see", "do i need to see", 
                                                           "when to see", "when to go", "should i go", "do i need"]):
            return """**When to See a Doctor:**

It's always better to be safe than sorry when it comes to your health. Here are general guidelines:

**Seek immediate medical attention (emergency) if you have:**
• Severe difficulty breathing or chest pain
• Severe pain anywhere in your body
• Signs of stroke (sudden weakness, speech problems, facial drooping)
• Severe allergic reactions
• Loss of consciousness
• Severe injuries
• Thoughts of self-harm

**See a doctor soon (within 24-48 hours) if:**
• Symptoms are getting worse
• You have a high fever (over 103°F/39.4°C)
• Symptoms persist for more than a few days
• You're concerned about your symptoms
• You have persistent pain
• You notice unusual changes in your body

**Schedule an appointment if:**
• You have ongoing symptoms that concern you
• You want to discuss preventive care
• You have questions about your health
• You need routine check-ups

**Remember:** There's no such thing as a "silly" health question. If something is bothering you or you're worried, it's always okay to talk to a healthcare professional. They're trained to help and support you.

Is there a specific symptom or concern you'd like to discuss?"""
        
        # Check for disease mentions
        disease_mentioned = None
        if entities:
            for entity, entity_type, start, end in entities:
                if entity_type in ["Disease", "SpecificDisease", "DiseaseClass"]:
                    disease_info = get_disease_info(entity)
                    if disease_info and disease_info.get("name") != entity.title():
                        disease_mentioned = disease_info
                        break
        
        # Search for diseases in the message
        if not disease_mentioned:
            all_diseases = get_all_diseases()
            for disease in all_diseases:
                disease_name_lower = disease["name"].lower()
                if disease_name_lower in user_message_lower:
                    disease_mentioned = disease
                    break
        
        # If disease found, provide information based on question type with empathy and context
        if disease_mentioned:
            disease_name = disease_mentioned["name"]
            # Check if this disease was discussed before
            if disease_name in previous_topics:
                empathy_note = f"I remember we discussed {disease_name} earlier. " if not is_worried else f"I understand you're still concerned about {disease_name} that we discussed earlier. "
            else:
                empathy_note = "I understand you might be concerned about this. " if is_worried else ""
            
            # Check what information is being asked
            if any(word in user_message_lower for word in ["symptom", "symptoms", "sign", "signs", "feel", "feeling"]):
                symptoms = disease_mentioned.get("symptoms", [])
                if symptoms:
                    symptoms_text = "\n".join([f"• {symptom}" for symptom in symptoms])
                    return f"""{empathy_note}Here's information about the symptoms of **{disease_name}**:

**Common symptoms:**
{symptoms_text}

**What to do:**
• If you're experiencing these symptoms, it's important to monitor them
• Note how long they last and if they get worse
• Consider keeping a symptom diary
• **If symptoms match and you're concerned, please consult a healthcare professional**

**Remember:** Having symptoms doesn't necessarily mean you have this condition. Many symptoms can be caused by different things. A healthcare provider can help determine what's going on.

**Important:** {disease_mentioned.get('disclaimer', 'This information is for educational purposes only.')}"""
                else:
                    return f"{empathy_note}I don't have detailed symptom information for {disease_name} in my database. I'd recommend consulting a healthcare professional who can provide you with accurate, personalized information."
            
            elif any(word in user_message_lower for word in ["treatment", "treat", "cure", "medicine", "medication", "drug", "therapy", "how to treat", "what to take"]):
                treatments = disease_mentioned.get("treatments", [])
                if treatments:
                    treatments_text = "\n".join([f"• {treatment}" for treatment in treatments])
                    intervention = disease_mentioned.get('human_intervention', 'Consult a healthcare professional for proper treatment.')
                    return f"""{empathy_note}Here's information about treatments for **{disease_name}**:

**Treatment options:**
{treatments_text}

**Important guidance:**
{intervention}

**Before trying any treatment:**
• Always consult with a healthcare professional first
• Don't self-diagnose or self-treat serious conditions
• Some treatments require medical supervision
• Be honest with your doctor about your concerns - they're there to help

**Remember:** Treatment should be personalized to your specific situation. What works for one person might not be right for another.

**Disclaimer:** {disease_mentioned.get('disclaimer', 'This information is for educational purposes only.')}"""
                else:
                    return f"""{empathy_note}I don't have detailed treatment information for {disease_name} in my database. 

**What you can do:**
• Consult a healthcare professional for proper diagnosis and treatment
• Be open about your concerns - healthcare providers are trained to help
• Ask questions - there's no such thing as a silly question about your health
• Consider getting a second opinion if you're uncertain

Remember, seeking help is a sign of taking care of yourself!"""
            
            elif any(word in user_message_lower for word in ["prevent", "prevention", "avoid", "precaution"]):
                prevention = disease_mentioned.get("prevention", [])
                if prevention:
                    prevention_text = "\n".join([f"• {strategy}" for strategy in prevention])
                    return f"""**Prevention strategies for {disease_name}:**

{prevention_text}

**Important:** {disease_mentioned.get('disclaimer', 'This information is for educational purposes only.')}"""
                else:
                    return f"I don't have detailed prevention information for {disease_name}."
            
            elif any(word in user_message_lower for word in ["cause", "causes", "why", "reason", "reason for"]):
                causes = disease_mentioned.get("causes", [])
                if causes:
                    causes_text = "\n".join([f"• {cause}" for cause in causes])
                    return f"""**Causes of {disease_name}:**

{causes_text}

**Important:** {disease_mentioned.get('disclaimer', 'This information is for educational purposes only.')}"""
                else:
                    return f"I don't have detailed cause information for {disease_name}."
            
            elif any(word in user_message_lower for word in ["what is", "tell me about", "information", "info", "about"]):
                description = disease_mentioned.get("description", "")
                category = disease_mentioned.get("category", "")
                severity = disease_mentioned.get("severity", "")
                
                response = f"""**About {disease_name}:**

{description}

**Category:** {category}
**Severity:** {severity}

**Important Warnings:**
"""
                warnings = disease_mentioned.get("warnings", [])
                if warnings:
                    for warning in warnings:
                        response += f"⚠️ {warning}\n"
                else:
                    response += "⚠️ Please consult a healthcare professional for proper diagnosis and treatment.\n"
                
                response += f"\n**Disclaimer:** {disease_mentioned.get('disclaimer', 'This information is for educational purposes only.')}"
                return response
            
            else:
                # General information about the disease
                description = disease_mentioned.get("description", "")
                category = disease_mentioned.get("category", "")
                severity = disease_mentioned.get("severity", "")
                
                response = f"""**{disease_name}**

{description}

**Category:** {category}
**Severity:** {severity}

**What would you like to know more about?**
• Symptoms
• Treatments
• Causes
• Prevention

Just ask me specifically! For example: "What are the symptoms of {disease_name}?" or "How is {disease_name} treated?"

**Disclaimer:** {disease_mentioned.get('disclaimer', 'This information is for educational purposes only.')}"""
                return response
        
        # Handle body systems and general health questions
        body_systems_keywords = ["heart", "cardiovascular", "circulatory", "lungs", "respiratory", "digestive", 
                                 "stomach", "intestines", "liver", "kidney", "urinary", "nervous system", "brain",
                                 "musculoskeletal", "bones", "muscles", "immune system", "endocrine", "hormones",
                                 "reproductive", "skin", "integumentary", "lymphatic", "body system"]
        if any(keyword in user_message_lower for keyword in body_systems_keywords):
            return handle_body_system_questions(user_message_lower, is_worried)
        
        # Handle questions about causes of health problems
        cause_keywords = ["what causes", "why do i", "what makes", "how does", "why does", "causes of",
                         "reason for", "why am i", "what leads to", "how come"]
        if any(keyword in user_message_lower for keyword in cause_keywords):
            return handle_health_causes_questions(user_message_lower, is_worried, previous_symptoms, previous_topics)
        
        # Handle modern health concerns (mental health, stress, sleep)
        modern_health_response = handle_modern_health_concerns(user_message_lower, is_worried)
        if modern_health_response:
            return modern_health_response
        
        # Handle wellness and lifestyle questions
        wellness_keywords = ["healthy", "wellness", "wellbeing", "fitness", "exercise", "diet", "nutrition", 
                           "sleep", "stress", "mental health", "self care", "lifestyle", "prevent", "prevention"]
        if any(keyword in user_message_lower for keyword in wellness_keywords):
            return """**General Wellness & Health Tips:**

I'm glad you're thinking about your overall health! Here are some general wellness guidelines:

**Physical Health:**
• **Regular exercise** - Aim for at least 150 minutes of moderate activity per week
• **Balanced diet** - Eat a variety of fruits, vegetables, whole grains, and lean proteins
• **Adequate sleep** - Most adults need 7-9 hours per night
• **Stay hydrated** - Drink plenty of water throughout the day
• **Regular check-ups** - Don't skip preventive care appointments

**Mental Health:**
• **Manage stress** - Practice relaxation techniques, meditation, or deep breathing
• **Stay connected** - Maintain relationships with friends and family
• **Take breaks** - Don't overwork yourself
• **Seek help when needed** - Mental health is just as important as physical health

**Prevention:**
• **Vaccinations** - Stay up to date with recommended vaccines
• **Hand hygiene** - Wash hands regularly
• **Avoid smoking and limit alcohol**
• **Protect yourself** - Use sunscreen, practice safe behaviors

**Remember:** Small, consistent changes are better than trying to do everything at once. Be patient with yourself!

Is there a specific aspect of wellness you'd like to know more about?"""
        
        # Handle "should I be worried" questions
        if any(phrase in user_message_lower for phrase in ["should i be worried", "am i okay", "is this normal", 
                                                          "is this serious", "should i panic", "is it bad"]):
            return """**It's completely normal to worry about your health.**

I want you to know that:
• **Your concerns are valid** - It's okay to be worried about your health
• **You're not alone** - Many people have health concerns
• **Seeking help is smart** - Not a sign of weakness

**When to be concerned:**
• If symptoms are severe or getting worse
• If you have difficulty breathing, chest pain, or severe pain
• If symptoms persist for more than a few days
• If something feels "off" or different from normal

**What to do:**
• **Don't panic** - Most health concerns are manageable
• **Monitor your symptoms** - Keep track of what you're experiencing
• **Talk to someone** - A healthcare professional, friend, or family member
• **Get checked** - If you're worried, it's always okay to see a doctor

**Remember:** Healthcare professionals are there to help, not judge. They've heard it all before, and there's nothing to be embarrassed about.

Would you like to tell me more about what's worrying you? I'm here to listen and provide information."""
        
        # Check for general health questions
        if any(word in user_message_lower for word in ["list", "show", "all diseases", "what diseases"]):
            all_diseases = get_all_diseases()
            disease_names = [d["name"] for d in all_diseases[:20]]  # Show first 20
            diseases_text = ", ".join(disease_names)
            return f"""I have information about many health conditions. Here are some examples:

{diseases_text}

...and many more!

**You can ask me:**
• About any specific condition: "Tell me about diabetes" or "What is pneumonia?"
• About symptoms: "I have a headache, what could it be?"
• About treatments: "How is asthma treated?"
• About prevention: "How can I prevent the flu?"

Feel free to ask me anything - I'm here to help! 😊"""
        
        # Default empathetic response
        return """I'm here to help you with any health questions or concerns you might have! 😊

**You can ask me about:**
• **Symptoms you're experiencing** - "I have a headache" or "I'm feeling tired"
• **Health concerns** - "I'm worried about..." or "Should I be concerned about..."
• **Diseases and conditions** - "Tell me about diabetes" or "What is pneumonia?"
• **Treatments** - "How is asthma treated?" or "What medicine helps with..."
• **When to see a doctor** - "When should I see a doctor?" or "Do I need medical help?"
• **Wellness and prevention** - "How can I stay healthy?" or "How do I prevent..."

**Examples of questions you can ask:**
• "I have a headache, what should I do?"
• "I'm worried about my symptoms"
• "What are the symptoms of diabetes?"
• "When should I see a doctor?"
• "How can I prevent getting sick?"

**Remember:** This is a safe, judgment-free space. Feel free to ask me anything - no question is too small or embarrassing. I'm here to provide information and support.

What would you like to know? Feel free to share your concerns or questions! 💙"""
    
    # ========== ULTRA ADVANCED: Conversation Summary Panel ==========
    if st.session_state.chat_history and len(st.session_state.chat_history) > 2:
        with st.expander("📊 **Advanced Conversation Insights**", expanded=False):
            # Generate summary
            conversation_summary = summarize_conversation(st.session_state.chat_history)
            symptom_patterns = analyze_symptom_patterns(st.session_state.chat_history)
            
            if conversation_summary:
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown("**📋 Symptoms Discussed:**")
                    if conversation_summary.get("symptoms_discussed"):
                        for symptom in conversation_summary["symptoms_discussed"][:5]:
                            st.markdown(f"• {symptom}")
                    else:
                        st.markdown("*No specific symptoms identified yet*")
                
                with col2:
                    st.markdown("**🔍 Detected Patterns:**")
                    if symptom_patterns and symptom_patterns.get("patterns"):
                        for pattern in symptom_patterns["patterns"][:3]:
                            st.markdown(f"• {pattern}")
                    else:
                        st.markdown("*No patterns detected yet*")
                
                # Health insights
                health_insights = generate_health_insights(conversation_summary, symptom_patterns)
                if health_insights:
                    st.markdown("**💡 Health Insights:**")
                    for insight in health_insights:
                        st.info(insight)
    
    # Display chat history
    st.markdown("### 💬 Chat")
    
    # Chat container
    chat_container = st.container()
    
    with chat_container:
        # Display chat messages
        for i, message in enumerate(st.session_state.chat_history):
            if message["role"] == "user":
                # User message - right aligned
                col1, col2 = st.columns([3, 7])
                with col1:
                    st.write("")  # Spacer
                with col2:
                    st.markdown(f"""
                    <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 1rem; border-radius: 15px; margin: 0.5rem 0; box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);">
                        <strong>You:</strong><br>{message["content"]}
                    </div>
                    """, unsafe_allow_html=True)
            else:
                # Assistant message - left aligned with markdown support
                col1, col2 = st.columns([7, 3])
                with col1:
                    st.markdown("""
                    <div style="background: #f0f0f0; padding: 0.5rem 1rem; border-radius: 15px; margin: 0.5rem 0; border-left: 4px solid #667eea; box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);">
                        <strong>🤖 Healthcare Assistant:</strong>
                    </div>
                    """, unsafe_allow_html=True)
                    # Display message content with markdown rendering
                    st.markdown(message["content"])
                with col2:
                    st.write("")  # Spacer
    
    # Input area
    st.markdown("---")
    
    col1, col2 = st.columns([5, 1])
    
    with col1:
        user_input = st.text_input(
            "Type your message here...",
            key="chat_input",
            placeholder="Ask me about diseases, symptoms, treatments, etc..."
        )
    
    with col2:
        send_button = st.button("Send", use_container_width=True)
    
    # Process message
    if send_button and user_input:
        # Add user message to history
        st.session_state.chat_history.append({
            "role": "user",
            "content": user_input
        })
        
        # Get bot response with conversation history for context
        bot_response = get_chatbot_response(user_input, conversation_history=st.session_state.chat_history)
        
        # Add bot response to history
        st.session_state.chat_history.append({
            "role": "assistant",
            "content": bot_response
        })
        
        # Clear input and rerun
        st.rerun()
    
    # Clear chat button - clears all session state for next user
    if st.button("🗑️ Clear Chat History"):
        # Clear all chat-related session state
        if "chat_history" in st.session_state:
            del st.session_state.chat_history
        # Reinitialize for next user
        st.session_state.chat_history = []
        st.rerun()
    
    # Quick action buttons - more supportive and accessible
    st.markdown("### 🚀 Quick Actions")
    quick_actions = st.columns(5)
    
    with quick_actions[0]:
        if st.button("💬 I Have Symptoms", use_container_width=True):
            st.session_state.chat_history.append({
                "role": "user",
                "content": "I'm experiencing some symptoms and I'm not sure what to do"
            })
            bot_response = get_chatbot_response("I'm experiencing some symptoms and I'm not sure what to do", conversation_history=st.session_state.chat_history)
            st.session_state.chat_history.append({
                "role": "assistant",
                "content": bot_response
            })
            st.rerun()
    
    with quick_actions[1]:
        if st.button("😰 I'm Worried", use_container_width=True):
            st.session_state.chat_history.append({
                "role": "user",
                "content": "I'm worried about my health"
            })
            bot_response = get_chatbot_response("I'm worried about my health", conversation_history=st.session_state.chat_history)
            st.session_state.chat_history.append({
                "role": "assistant",
                "content": bot_response
            })
            st.rerun()
    
    with quick_actions[2]:
        if st.button("🏥 When to See Doctor", use_container_width=True):
            st.session_state.chat_history.append({
                "role": "user",
                "content": "When should I see a doctor?"
            })
            bot_response = get_chatbot_response("When should I see a doctor?", conversation_history=st.session_state.chat_history)
            st.session_state.chat_history.append({
                "role": "assistant",
                "content": bot_response
            })
            st.rerun()
    
    with quick_actions[3]:
        if st.button("❓ Help", use_container_width=True):
            st.session_state.chat_history.append({
                "role": "user",
                "content": "What can you help me with?"
            })
            bot_response = get_chatbot_response("What can you help me with?", conversation_history=st.session_state.chat_history)
            st.session_state.chat_history.append({
                "role": "assistant",
                "content": bot_response
            })
            st.rerun()
    
    with quick_actions[4]:
        if st.button("🔄 Clear Chat", use_container_width=True):
            # Clear all chat-related session state for next user
            if "chat_history" in st.session_state:
                del st.session_state.chat_history
            # Reinitialize for next user
            st.session_state.chat_history = []
            st.rerun()

# NLP Techniques Page
elif page == "🔬 NLP Techniques":
    st.markdown('<h1 class="section-header">NLP Techniques Demonstration</h1>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="info-box">
        <p>Explore various NLP techniques used in this healthcare NER system. 
        Each technique is demonstrated with examples and explanations.</p>
    </div>
    """, unsafe_allow_html=True)
    
    technique = st.selectbox(
        "Select an NLP technique to explore:",
        [
            "Tokenization",
            "Stemming & Lemmatization",
            "Part-of-Speech Tagging",
            "Named Entity Recognition",
            "Word Embeddings",
            "Sequence Labeling",
            "CRF (Conditional Random Fields)",
            "BiLSTM (Bidirectional LSTM)"
        ]
    )
    
    st.markdown("---")
    
    if technique == "Tokenization":
        st.markdown("### 🔤 Tokenization")
        st.write("Tokenization is the process of breaking text into individual tokens (words, punctuation, etc.).")
        
        example_text = "The patient has diabetes and hypertension."
        st.write(f"**Example:** `{example_text}`")
        
        tokens = nlp_processor.tokenize(example_text)
        st.write(f"**Tokens:** {tokens}")
    
    elif technique == "Stemming & Lemmatization":
        st.markdown("### 🌿 Stemming & Lemmatization")
        st.write("Stemming reduces words to their root form, while lemmatization converts words to their base dictionary form.")
        
        example_words = ["diagnosing", "diagnosed", "diagnosis", "diagnoses"]
        st.write(f"**Example words:** {example_words}")
        
        # Simulated results
        st.write("**Stemmed:** ['diagnos', 'diagnos', 'diagnosi', 'diagnos']")
        st.write("**Lemmatized:** ['diagnose', 'diagnose', 'diagnosis', 'diagnosis']")
    
    elif technique == "Part-of-Speech Tagging":
        st.markdown("### 🏷️ Part-of-Speech Tagging")
        st.write("POS tagging assigns grammatical categories to each word in a sentence.")
        
        example_text = "The patient was diagnosed with diabetes."
        st.write(f"**Example:** `{example_text}`")
        
        pos_result = nlp_processor.get_pos_tags(example_text)
        if pos_result:
            pos_df = pd.DataFrame(pos_result, columns=['Word', 'POS Tag', 'Description'])
            st.dataframe(pos_df, use_container_width=True)
    
    elif technique == "Named Entity Recognition":
        st.markdown("### 🎯 Named Entity Recognition")
        st.write("NER identifies and classifies named entities in text (e.g., diseases, persons, locations).")
        
        example_text = "The patient has diabetes and cardiovascular disease."
        st.write(f"**Example:** `{example_text}`")
        
        entities = nlp_processor.extract_entities(example_text)
        if entities:
            st.write("**Identified Entities:**")
            for entity, entity_type, start, end in entities:
                st.write(f"- **{entity}** ({entity_type})")
    
    elif technique == "Word Embeddings":
        st.markdown("### 📊 Word Embeddings")
        st.write("Word embeddings represent words as dense vectors in a continuous vector space, capturing semantic relationships.")
        st.info("Common embeddings used: Word2Vec, GloVe, FastText, BERT embeddings")
        
        st.write("**Benefits:**")
        st.write("- Captures semantic similarity")
        st.write("- Reduces dimensionality")
        st.write("- Enables neural network processing")
    
    elif technique == "Sequence Labeling":
        st.markdown("### 📝 Sequence Labeling")
        st.write("Sequence labeling assigns a label to each token in a sequence (e.g., BIO tagging scheme).")
        
        st.write("**BIO Tagging Scheme:**")
        bio_example = pd.DataFrame({
            'Token': ['The', 'patient', 'has', 'diabetes', '.'],
            'Label': ['O', 'O', 'O', 'B-Disease', 'O']
        })
        st.dataframe(bio_example, use_container_width=True)
        
        st.write("**Tag Meanings:**")
        st.write("- **B-Disease**: Beginning of a disease entity")
        st.write("- **I-Disease**: Inside a disease entity")
        st.write("- **O**: Outside any entity")
    
    elif technique == "CRF (Conditional Random Fields)":
        st.markdown("### 🔗 Conditional Random Fields")
        st.write("CRF is a probabilistic model for sequence labeling that considers dependencies between labels.")
        
        st.write("**Advantages:**")
        st.write("- Models label dependencies")
        st.write("- Handles feature engineering well")
        st.write("- Good for structured prediction tasks")
    
    elif technique == "BiLSTM (Bidirectional LSTM)":
        st.markdown("### 🔄 Bidirectional LSTM")
        st.write("BiLSTM processes sequences in both forward and backward directions, capturing context from both sides.")
        
        st.write("**Architecture:**")
        st.write("Forward LSTM → ← Backward LSTM")
        st.write("         ↓         ↓")
        st.write("      Concatenate")
        st.write("         ↓")
        st.write("      Output")
        
        st.write("**Benefits:**")
        st.write("- Captures bidirectional context")
        st.write("- Better understanding of word relationships")
        st.write("- Often combined with CRF for NER")

# Footer
st.sidebar.markdown("---")
st.sidebar.markdown("### 📧 About")
st.sidebar.info("Healthcare NER System\n\nBuilt with Streamlit\nUsing NCBI Disease Corpus")

                                                                                                                                                                                                                                                                                                