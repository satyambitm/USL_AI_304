import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.io as pio

# Configuring the Streamlit page
st.set_page_config(
    page_title="AI304 | Retail Analytics Dashboard",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Styling to match the presentation aesthetics
st.markdown("""
<style>
    .main {
        background-color: #0A1A3A;
        color: #FFFFFF;
    }
    h1, h2, h3, h4, h5, h6 {
        color: #FFD700;
    }
    .stMetric {
        background-color: #122A50;
        padding: 15px;
        border-radius: 10px;
        border-left: 4px solid #4FC3F7;
    }
    .stDataFrame {
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)

# ── Data Loading Functions ────────────────────────────────────
@st.cache_data
def load_data():
    """Load and cache all datasets"""
    try:
        # Load RFM and clustering data
        rfm = pd.read_csv('data/clustered_rfm.csv')
        
        # Load association rules
        rules = pd.read_csv('data/association_rules.csv')
        
        # Return datasets
        return rfm, rules
    except Exception as e:
        st.error(f"Error loading datasets: {e}\nPlease ensure you have run the Jupyter Notebooks first.")
        return None, None

def main():
    # Sidebar Navigation
    st.sidebar.image("https://upload.wikimedia.org/wikipedia/commons/thumb/e/e0/Check_green_icon.svg/200px-Check_green_icon.svg.png", width=50)
    st.sidebar.title("Navigation")
    
    page = st.sidebar.radio("Select Section", [
        "Overview",
        "Customer Segmentation",
        "Product Recommendations",
        "Business Strategy"
    ])
    
    st.sidebar.markdown("---")
    st.sidebar.info(
        "**AI304 Assignment 1**\n\n"
        "Consumer Purchase Behaviour Pattern Discovery.\n\n"
        "This dashboard visualizes the unsupervised learning models built from the UCI Online Retail dataset."
    )

    # Load data
    rfm, rules = load_data()
    
    if rfm is None or rules is None:
        return

    # ── Page Routing ────────────────────────────────────────────
    if page == "Overview":
        show_overview(rfm, rules)
    elif page == "Customer Segmentation":
        show_segmentation(rfm)
    elif page == "Product Recommendations":
        show_recommendations(rules)
    elif page == "Business Strategy":
        show_strategy()

# ── Page Content Functions ─────────────────────────────────────
def show_overview(rfm, rules):
    st.title("🛒 Consumer Behaviour Analysis Overview")
    st.markdown("Discover hidden patterns in customer purchasing behavior through Unsupervised Machine Learning.")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Total Customers Clustered", f"{len(rfm):,}")
    with col2:
        st.metric("Customer Segments Found", f"{rfm['Cluster'].nunique()}")
    with col3:
        st.metric("Association Rules Generated", f"{len(rules):,}")
        
    st.markdown("### Process Pipeline")
    st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/c/ca/Diagram_of_the_machine_learning_process.svg/1024px-Diagram_of_the_machine_learning_process.svg.png", caption="Machine Learning Pipeline overview", width='stretch')

def show_segmentation(rfm):
    st.title("🎯 Customer Segmentation (K-Means)")
    st.markdown("Customers were segmented into distinct behavioral personas based on Recency, Frequency, and Monetary (RFM) value.")
    
    # 3D Plot
    st.subheader("3D RFM Cluster Visualization")
    
    # Prepare data for plotting
    plot_rfm = rfm.copy()
    plot_rfm['Cluster'] = 'Cluster ' + plot_rfm['Cluster'].astype(str)
    
    # Standard 3D scatter plot from plotly express
    fig = px.scatter_3d(
        plot_rfm, 
        x='Recency', 
        y='Frequency', 
        z='Monetary',
        color='Cluster',
        hover_name='CustomerID',
        hover_data=['Recency', 'Frequency', 'Monetary'],
        color_discrete_sequence=['#E74C3C', '#2ECC71', '#3498DB', '#9B59B6', '#F1C40F'],
        title="Customer Segments in RFM Space"
    )
    
    # Update layout for dark theme aesthetics
    fig.update_layout(
        scene=dict(
            xaxis_title='Recency (Days)',
            yaxis_title='Frequency (Orders)',
            zaxis_title='Monetary (Spend £)',
            xaxis=dict(backgroundcolor="#122A50"),
            yaxis=dict(backgroundcolor="#122A50"),
            zaxis=dict(backgroundcolor="#122A50")
        ),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color="white"),
        height=700
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Cluster Summary Table
    st.subheader("Cluster Profiles")
    st.markdown("A statistical breakdown of each customer persona.")
    
    cluster_summary = rfm.groupby('Cluster').agg({
        'Recency': 'mean',
        'Frequency': 'mean',
        'Monetary': 'mean',
        'CustomerID': 'count'
    }).round(1).reset_index()
    
    cluster_summary.rename(columns={'CustomerID': 'Customer Count'}, inplace=True)
    
    # Display dataframe securely
    st.dataframe(cluster_summary, width='stretch', hide_index=True)


def show_recommendations(rules):
    st.title("🔗 Product Recommendations (Apriori)")
    st.markdown("Discovering products that are frequently bought together.")
    
    # Apply filtering
    st.subheader("Filter Rules")
    col1, col2 = st.columns(2)
    
    with col1:
        min_lift = st.slider("Minimum Lift", min_value=1.0, max_value=float(rules['lift'].max()), value=1.0, step=0.5)
    with col2:
        min_conf = st.slider("Minimum Confidence", min_value=0.0, max_value=1.0, value=0.5, step=0.05)
        
    filtered_rules = rules[(rules['lift'] >= min_lift) & (rules['confidence'] >= min_conf)]
    filtered_rules = filtered_rules.sort_values(by='lift', ascending=False)
    
    st.metric("Rules Found", f"{len(filtered_rules)}")
    
    st.subheader("Association Rules Table")
    # Clean up formatting for display
    display_rules = filtered_rules[['antecedents', 'consequents', 'support', 'confidence', 'lift']].copy()
    display_rules['support'] = display_rules['support'].round(4)
    display_rules['confidence'] = (display_rules['confidence'] * 100).round(1).astype(str) + "%"
    display_rules['lift'] = display_rules['lift'].round(2)
    
    st.dataframe(display_rules, width='stretch', hide_index=True)


def show_strategy():
    st.title("📊 Business Strategy & Action Plan")
    st.markdown("What do these segments mean for the business?")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### 👑 Champions / VIPs
        *(Low Recency, High Frequency, High Monetary)*
        * **Action:** Reward them. They are early adopters.
        * **Campaign:** Loyalty programs, early access to new products, exclusive discounts.
        
        ### 🌱 New / Promising
        *(Low Recency, Low Frequency, Low Monetary)*
        * **Action:** Build relationships and onboard them.
        * **Campaign:** Welcome emails, onboarding guides, first-time purchase discounts to encourage order #2.
        """)
        
    with col2:
        st.markdown("""
        ### ⚠️ At Risk / Hibernating
        *(High Recency, Medium Frequency, Medium Monetary)*
        * **Action:** Win them back before it's too late.
        * **Campaign:** "We miss you" targeted emails, limited-time high-value coupons, personalized recommendations.
        
        ### 💤 Lost / Inactive
        *(High Recency, Low Frequency, Low Monetary)*
        * **Action:** Minimal investment.
        * **Campaign:** Standard newsletters. Focus marketing spend elsewhere unless there's an inexpensive mass campaign.
        """)
        
    st.markdown("---")
    st.info("💡 **Recommendation Engine Synergy:** Combine these personas with the product recommendations. Instead of sending a generic '10% off' to the 'At Risk' segment, send them '10% off' specifically for a product that is highly associated with their previous purchases.")

if __name__ == "__main__":
    main()
