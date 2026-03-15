import plotly.graph_objects as go
from plotly.subplots import make_subplots

def create_pipeline_flowchart():
    """Create an interactive flowchart showing the NLP pipeline."""
    
    # Define nodes with positions - Updated to include chatbot
    nodes = [
        {"id": "user", "label": "User Input\nHealth Questions\n& Symptoms", "x": 0.1, "y": 0.5, "color": "#667eea"},
        {"id": "data", "label": "Data Collection\nNCBI Disease Corpus\nHealth Knowledge Base", "x": 0.1, "y": 0.9, "color": "#3498db"},
        {"id": "preprocess", "label": "Text Preprocessing\n• Tokenization\n• Normalization\n• Cleaning", "x": 0.3, "y": 0.9, "color": "#2ecc71"},
        {"id": "features", "label": "Feature Extraction\n• Word Embeddings\n• POS Tags\n• Entity Extraction", "x": 0.5, "y": 0.9, "color": "#9b59b6"},
        {"id": "model", "label": "NER Model\n• BiLSTM-CRF\n• Disease Recognition", "x": 0.7, "y": 0.9, "color": "#e74c3c"},
        {"id": "chatbot", "label": "AI Healthcare Chatbot\n• Symptom Analysis\n• Body Systems\n• Causes & Prevention\n• Memory & Context", "x": 0.5, "y": 0.5, "color": "#f39c12"},
        {"id": "knowledge", "label": "Knowledge Base\n• Diseases\n• Symptoms\n• Treatments\n• Body Systems", "x": 0.3, "y": 0.5, "color": "#1abc9c"},
        {"id": "response", "label": "Response Generation\n• Empathetic Answers\n• Medical Information\n• Guidance", "x": 0.7, "y": 0.5, "color": "#e67e22"},
        {"id": "visualize", "label": "Output\n• Chat Interface\n• Entity Highlighting\n• Statistics", "x": 0.9, "y": 0.5, "color": "#34495e"},
    ]
    
    # Define edges (connections) - Updated flow
    edges = [
        ("data", "preprocess"),
        ("preprocess", "features"),
        ("features", "model"),
        ("user", "chatbot"),
        ("knowledge", "chatbot"),
        ("model", "chatbot"),
        ("chatbot", "response"),
        ("response", "visualize"),
    ]
    
    # Create figure
    fig = go.Figure()
    
    # Add edges (arrows)
    for start_id, end_id in edges:
        start_node = next(n for n in nodes if n["id"] == start_id)
        end_node = next(n for n in nodes if n["id"] == end_id)
        
        fig.add_trace(go.Scatter(
            x=[start_node["x"], end_node["x"]],
            y=[start_node["y"], end_node["y"]],
            mode='lines+markers',
            line=dict(color='#7f8c8d', width=3),
            marker=dict(size=0),
            showlegend=False,
            hoverinfo='skip'
        ))
        
        # Add arrowhead
        arrow_x = end_node["x"] - 0.02 if end_node["x"] > start_node["x"] else end_node["x"] + 0.02
        arrow_y = end_node["y"]
        fig.add_annotation(
            x=arrow_x,
            y=arrow_y,
            ax=end_node["x"],
            ay=end_node["y"],
            xref="x",
            yref="y",
            axref="x",
            ayref="y",
            showarrow=True,
            arrowhead=2,
            arrowsize=1.5,
            arrowwidth=2,
            arrowcolor="#7f8c8d"
        )
    
    # Add nodes (boxes)
    for node in nodes:
        fig.add_trace(go.Scatter(
            x=[node["x"]],
            y=[node["y"]],
            mode='markers+text',
            marker=dict(
                size=200,
                color=node["color"],
                line=dict(width=3, color='white')
            ),
            text=node["label"],
            textposition="middle center",
            textfont=dict(size=10, color='white', family='Arial Black'),
            name=node["label"].split('\n')[0],
            hovertemplate=f'<b>{node["label"]}</b><extra></extra>'
        ))
    
    # Update layout
    fig.update_layout(
        title=dict(
            text="<b>Healthcare AI System Pipeline</b><br><sub>Including NER Model & Intelligent Chatbot</sub>",
            x=0.5,
            font=dict(size=20, color='#2c3e50')
        ),
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[0, 1]),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[0.3, 1]),
        plot_bgcolor='white',
        paper_bgcolor='white',
        height=700,
        showlegend=False,
        margin=dict(l=20, r=20, t=100, b=20)
    )
    
    return fig

def create_technique_flowchart():
    """Create a flowchart showing NLP techniques."""
    
    nodes = [
        {"id": "input", "label": "Raw Text Input", "x": 0.1, "y": 0.5, "color": "#3498db"},
        {"id": "tokenize", "label": "Tokenization", "x": 0.25, "y": 0.5, "color": "#2ecc71"},
        {"id": "pos", "label": "POS Tagging", "x": 0.4, "y": 0.5, "color": "#9b59b6"},
        {"id": "embed", "label": "Word Embeddings", "x": 0.55, "y": 0.5, "color": "#e74c3c"},
        {"id": "model", "label": "NER Model\n(BiLSTM-CRF)", "x": 0.7, "y": 0.5, "color": "#f39c12"},
        {"id": "output", "label": "Entity Labels", "x": 0.85, "y": 0.5, "color": "#1abc9c"},
    ]
    
    edges = [
        ("input", "tokenize"),
        ("tokenize", "pos"),
        ("pos", "embed"),
        ("embed", "model"),
        ("model", "output"),
    ]
    
    fig = go.Figure()
    
    # Add edges
    for start_id, end_id in edges:
        start_node = next(n for n in nodes if n["id"] == start_id)
        end_node = next(n for n in nodes if n["id"] == end_id)
        
        fig.add_trace(go.Scatter(
            x=[start_node["x"], end_node["x"]],
            y=[start_node["y"], end_node["y"]],
            mode='lines',
            line=dict(color='#7f8c8d', width=2),
            showlegend=False,
            hoverinfo='skip'
        ))
    
    # Add nodes
    for node in nodes:
        fig.add_trace(go.Scatter(
            x=[node["x"]],
            y=[node["y"]],
            mode='markers+text',
            marker=dict(
                size=150,
                color=node["color"],
                line=dict(width=2, color='white')
            ),
            text=node["label"],
            textposition="middle center",
            textfont=dict(size=9, color='white'),
            name=node["label"],
            hovertemplate=f'<b>{node["label"]}</b><extra></extra>'
        ))
    
    fig.update_layout(
        title="<b>NLP Techniques Pipeline</b>",
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[0, 1]),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[0.3, 0.7]),
        plot_bgcolor='white',
        paper_bgcolor='white',
        height=400,
        showlegend=False,
        margin=dict(l=20, r=20, t=60, b=20)
    )
    
    return fig





