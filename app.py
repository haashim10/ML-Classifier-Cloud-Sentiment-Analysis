import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set page configuration
st.set_page_config(
    page_title="Cloud Platform Recommender",
    page_icon="☁️",
    layout="wide"
)

# Define our key insights (based on our analysis)
platform_strengths = {
    "AWS": {
        "areas": ["Serverless", "DevOps", "Cloud Infrastructure", "Variety of Services"],
        "positive_terms": ["serverless", "devops", "services", "lambda", "infrastructure"],
        "sentiment_score": 32.93,  # Percentage of positive sentiment
        "negative_concerns": ["cybersecurity", "provider issues", "technical challenges"]
    },
    "Azure": {
        "areas": ["Microsoft Integration", "Business Applications", "Security", "Enterprise Solutions"],
        "positive_terms": ["microsoft", "business", "security", "enterprise", "integration"],
        "sentiment_score": 31.41,  # Percentage of positive sentiment
        "negative_concerns": ["developer experience", "programming interfaces"]
    },
    "GCP": {
        "areas": ["Data Analytics", "Machine Learning", "Security", "Infrastructure"],
        "positive_terms": ["data", "analytics", "security", "infrastructure", "machine learning"],
        "sentiment_score": 53.95,  # Percentage of positive sentiment
        "negative_concerns": ["limited market presence"]
    }
}

# Header
st.title("☁️ Cloud Platform Recommendation Engine")
st.markdown("### Data-driven cloud platform selection based on Twitter sentiment analysis")

st.markdown("""
This tool uses machine learning-based sentiment analysis of Twitter data to provide 
recommendations for selecting the best cloud platform (AWS, Azure, or GCP) based on your project requirements.
""")

# Sidebar for user inputs
st.sidebar.header("Project Requirements")

# 1. Priority sliders
st.sidebar.subheader("Prioritize Your Requirements")
cost_importance = st.sidebar.slider("Cost Efficiency", 1, 10, 5)
scalability = st.sidebar.slider("Scalability", 1, 10, 5)
integration = st.sidebar.slider("Integration with Existing Systems", 1, 10, 5)
data_analytics = st.sidebar.slider("Data Analytics Capabilities", 1, 10, 5)
ml_ai = st.sidebar.slider("Machine Learning/AI Support", 1, 10, 5)
developer_experience = st.sidebar.slider("Developer Experience", 1, 10, 5)
security = st.sidebar.slider("Security", 1, 10, 5)
support = st.sidebar.slider("Support and Documentation", 1, 10, 5)

# 2. Technology stack
st.sidebar.subheader("Technology Stack")
tech_stack = st.sidebar.multiselect(
    "Select technologies in your stack",
    ["Docker", "Kubernetes", "Python", "Java", "Node.js", "React", ".NET", "PHP", "Serverless", 
     "Microservices", "SQL Database", "NoSQL Database", "Machine Learning"]
)

# 3. Existing investments
st.sidebar.subheader("Existing Investments")
existing_cloud = st.sidebar.multiselect(
    "Select existing cloud platforms (if any)",
    ["None", "AWS", "Azure", "GCP", "Other"]
)

microsoft_ecosystem = st.sidebar.checkbox("Heavy investment in Microsoft ecosystem")
google_ecosystem = st.sidebar.checkbox("Heavy investment in Google ecosystem")
amazon_ecosystem = st.sidebar.checkbox("Heavy investment in Amazon ecosystem")

# 4. Project specifics
st.sidebar.subheader("Project Specifics")
project_type = st.sidebar.selectbox(
    "Primary project focus",
    ["Web Application", "Mobile Backend", "Data Analytics/BI", "Machine Learning", 
     "IoT", "Enterprise Application", "Microservices Architecture"]
)

budget_constraint = st.sidebar.selectbox(
    "Budget constraint level",
    ["Low (cost is critical)", "Medium (balanced approach)", "High (performance over cost)"]
)

# Get recommendation button
if st.sidebar.button("Generate Recommendation"):
    # Calculate scores based on user inputs
    
    # Base scores from sentiment analysis
    scores = {
        "AWS": platform_strengths["AWS"]["sentiment_score"],
        "Azure": platform_strengths["Azure"]["sentiment_score"],
        "GCP": platform_strengths["GCP"]["sentiment_score"]
    }
    
    # Adjust scores based on user priorities
    # Data analytics advantage for GCP
    if data_analytics > 7:
        scores["GCP"] += data_analytics * 0.5
    
    # Microsoft ecosystem advantage for Azure
    if microsoft_ecosystem:
        scores["Azure"] += 15
    
    # Google ecosystem advantage for GCP
    if google_ecosystem:
        scores["GCP"] += 15
        
    # Amazon ecosystem advantage for AWS
    if amazon_ecosystem:
        scores["AWS"] += 15
    
    # Serverless advantage for AWS
    if "Serverless" in tech_stack:
        scores["AWS"] += 10
    
    # .NET advantage for Azure
    if ".NET" in tech_stack:
        scores["Azure"] += 10
    
    # ML/AI emphasis advantage for GCP
    if ml_ai > 7:
        scores["GCP"] += ml_ai * 0.5
    
    # Cost efficiency adjustments
    if budget_constraint == "Low (cost is critical)":
        scores["AWS"] += cost_importance * 0.3
        scores["GCP"] += cost_importance * 0.3
    
    # Integration adjustments
    if integration > 7 and microsoft_ecosystem:
        scores["Azure"] += integration * 0.5
    
    # Security emphasis
    if security > 8:
        for platform in scores:
            scores[platform] += security * 0.2
    
    # Calculate the winner
    winner = max(scores, key=scores.get)
    
    # Create normalized scores for visualization
    total = sum(scores.values())
    normalized_scores = {k: (v/total)*100 for k, v in scores.items()}
    
    # Display results
    st.header("Recommendation Results")
    
    # Main recommendation
    st.markdown(f"## 🏆 Recommended Platform: **{winner}**")
    
    # Score breakdown
    st.subheader("Score Breakdown")
    
    # Create dataframe for scores
    score_df = pd.DataFrame({
        'Platform': list(normalized_scores.keys()),
        'Score': list(normalized_scores.values())
    })
    
    # Plot scores
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.barplot(x='Platform', y='Score', data=score_df, palette="viridis")
    plt.title("Platform Recommendation Scores")
    plt.ylabel("Score (%)")
    plt.ylim(0, 100)
    
    for i in ax.containers:
        ax.bar_label(i,)
    
    st.pyplot(fig)
    
    # Recommendation rationale
    st.subheader("Why This Recommendation?")
    
    st.markdown(f"""
    Based on your requirements, **{winner}** is the best fit because:
    
    - **Sentiment Analysis**: {winner} has a positive sentiment score of {platform_strengths[winner]['sentiment_score']:.2f}%
    - **Key Strengths**: {winner} is highly regarded for {', '.join(platform_strengths[winner]['areas'])}
    - **Technology Alignment**: Your technology stack and project focus align well with {winner}'s strengths
    """)
    
    # Platform comparison
    st.subheader("Platform Comparison")
    
    # Create columns for each platform
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("### AWS")
        st.markdown("**Key Strengths:**")
        for area in platform_strengths["AWS"]["areas"]:
            st.markdown(f"- {area}")
        st.markdown("**Potential Concerns:**")
        for concern in platform_strengths["AWS"]["negative_concerns"]:
            st.markdown(f"- {concern}")
    
    with col2:
        st.markdown("### Azure")
        st.markdown("**Key Strengths:**")
        for area in platform_strengths["Azure"]["areas"]:
            st.markdown(f"- {area}")
        st.markdown("**Potential Concerns:**")
        for concern in platform_strengths["Azure"]["negative_concerns"]:
            st.markdown(f"- {concern}")
    
    with col3:
        st.markdown("### GCP")
        st.markdown("**Key Strengths:**")
        for area in platform_strengths["GCP"]["areas"]:
            st.markdown(f"- {area}")
        st.markdown("**Potential Concerns:**")
        for concern in platform_strengths["GCP"]["negative_concerns"]:
            st.markdown(f"- {concern}")
    
    # Show specific recommendations based on the selected platform
    st.subheader(f"Specific {winner} Recommendations")
    
    if winner == "AWS":
        st.markdown("""
        - Consider AWS Lambda for serverless functionality
        - Leverage AWS DevOps tools for continuous integration/deployment
        - Utilize AWS's wide service portfolio to minimize external dependencies
        - Pay attention to security configuration based on identified concerns
        """)
    elif winner == "Azure":
        st.markdown("""
        - Maximize integration with existing Microsoft products
        - Utilize Azure Active Directory for security management
        - Consider Azure DevOps for project management and CI/CD
        - Take advantage of Microsoft's business application ecosystem
        """)
    else:  # GCP
        st.markdown("""
        - Leverage GCP's superior data analytics capabilities
        - Utilize Google's machine learning APIs for AI integration
        - Consider Google Kubernetes Engine for container orchestration
        - Take advantage of Google's global infrastructure for performance
        """)
    
    # Add a section for sentiment analysis insights
    st.subheader("Sentiment Analysis Insights")
    
    # Create sentiment visualization
    sentiment_data = {
        'Platform': ['AWS', 'Azure', 'GCP', 'AWS', 'Azure', 'GCP', 'AWS', 'Azure', 'GCP'],
        'Sentiment': ['Positive', 'Positive', 'Positive', 'Neutral', 'Neutral', 'Neutral', 'Negative', 'Negative', 'Negative'],
        'Percentage': [32.93, 31.41, 53.95, 61.15, 65.15, 44.74, 5.92, 3.44, 1.32]
    }
    
    sentiment_df = pd.DataFrame(sentiment_data)
    
    # Plot sentiment distribution
    plt.figure(figsize=(12, 6))
    sentiment_plot = sns.barplot(x='Platform', y='Percentage', hue='Sentiment', data=sentiment_df, palette="viridis")
    plt.title('Sentiment Distribution by Cloud Platform')
    plt.ylabel('Percentage')
    plt.ylim(0, 100)
    
    # Add labels
    for container in sentiment_plot.containers:
        sentiment_plot.bar_label(container, fmt='%.1f')
    
    st.pyplot(plt.gcf())
    
    # Key terms section
    st.markdown("### Key Terms in Positive Discussions")
    
    # Create columns for positive terms
    term_col1, term_col2, term_col3 = st.columns(3)
    
    with term_col1:
        st.markdown("#### AWS")
        st.markdown("- Serverless\n- DevOps\n- Cloud\n- Services\n- Help")
    
    with term_col2:
        st.markdown("#### Azure")
        st.markdown("- Microsoft\n- Business\n- Security\n- Data\n- Service")
    
    with term_col3:
        st.markdown("#### GCP")
        st.markdown("- Data\n- Analytics\n- Security\n- Platform\n- Infrastructure")

else:
    # When first loading the page
    st.markdown("""
    ## How to use this tool:
    
    1. **Set your priorities** using the sliders on the left
    2. **Select technologies** in your current or planned stack
    3. **Indicate existing investments** in cloud or related ecosystems
    4. **Specify project details** to refine recommendations
    5. Click **Generate Recommendation** to see results
    
    The recommendations are based on sentiment analysis of Twitter data related to AWS, Azure, and GCP,
    processed using the RoBERTa deep learning model specifically fine-tuned for Twitter sentiment analysis.
    """)
    
    # Add a sample chart to make the initial page more engaging
    sample_sentiment = {
        'Platform': ['AWS', 'Azure', 'GCP'],
        'Positive': [32.93, 31.41, 53.95],
        'Neutral': [61.15, 65.15, 44.74],
        'Negative': [5.92, 3.44, 1.32]
    }
    
    sample_df = pd.DataFrame(sample_sentiment)
    sample_df = sample_df.set_index('Platform')
    
    st.subheader("Overall Sentiment Distribution")
    st.bar_chart(sample_df)
    
    st.markdown("""
    This chart shows the sentiment distribution across cloud platforms based on our Twitter analysis.
    GCP has the highest positive sentiment percentage, while Azure has the highest neutral content.
    """)

# Add footer
st.markdown("""
---
This tool is based on sentiment analysis of Twitter data using the RoBERTa transformer model.
Data was collected and analyzed from April-July 2022.
""")