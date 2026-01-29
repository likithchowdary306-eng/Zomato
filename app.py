import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import random

# Set page configuration
st.set_page_config(
    page_title="Zomato Restaurant Analysis",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Zomato-like styling
st.markdown("""
<style>
    /* Main theme colors - Zomato style */
    :root {
        --zomato-red: #CB202D;
        --zomato-dark-red: #A71B25;
        --zomato-gray: #2D2D2D;
        --zomato-light-gray: #F8F8F8;
        --zomato-text: #333333;
        --zomato-green: #24A64A;
    }
    
    /* Main container styling */
    .main {
        background-color: var(--zomato-light-gray);
        padding: 20px;
    }
    
    /* Header styling */
    .stAppHeader {
        background: linear-gradient(135deg, var(--zomato-red) 0%, var(--zomato-dark-red) 100%);
        padding: 20px;
        border-radius: 10px;
        margin-bottom: 20px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    
    /* Title styling */
    .title-text {
        color: white !important;
        font-size: 2.8rem !important;
        font-weight: 700 !important;
        text-align: center;
        margin-bottom: 10px;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    .subtitle-text {
        color: rgba(255,255,255,0.9) !important;
        font-size: 1.2rem !important;
        text-align: center;
        margin-bottom: 20px;
    }
    
    /* Card styling */
    .card {
        background-color: white;
        border-radius: 15px;
        padding: 20px;
        margin-bottom: 20px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.08);
        border: 1px solid #e0e0e0;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .card:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 25px rgba(0,0,0,0.12);
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, var(--zomato-red) 0%, var(--zomato-dark-red) 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 10px 25px !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
    }
    
    .stButton > button:hover {
        transform: scale(1.05);
        box-shadow: 0 4px 15px rgba(203, 32, 45, 0.3) !important;
    }
    
    /* Metric cards */
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 20px;
        border-radius: 12px;
        text-align: center;
        margin: 10px;
    }
    
    .metric-value {
        font-size: 2rem;
        font-weight: 700;
        margin-bottom: 5px;
    }
    
    .metric-label {
        font-size: 0.9rem;
        opacity: 0.9;
    }
    
    /* Tab styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
    }
    
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        white-space: pre-wrap;
        background-color: #f1f1f1;
        border-radius: 10px 10px 0px 0px;
        gap: 1px;
        padding-top: 10px;
        padding-bottom: 10px;
        font-weight: 600;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: var(--zomato-red) !important;
        color: white !important;
    }
    
    /* Slider styling */
    .stSlider > div > div > div {
        background-color: var(--zomato-red) !important;
    }
    
    /* Selectbox styling */
    .stSelectbox > div > div {
        border-radius: 8px !important;
        border: 2px solid #e0e0e0 !important;
    }
    
    /* Sidebar styling */
    section[data-testid="stSidebar"] {
        background-color: #fafafa;
        border-right: 1px solid #e0e0e0;
    }
    
    /* Footer */
    .footer {
        text-align: center;
        margin-top: 40px;
        padding: 20px;
        color: #666;
        font-size: 0.9rem;
        border-top: 1px solid #e0e0e0;
    }
    
    /* Restaurant card */
    .restaurant-card {
        background: white;
        border-radius: 12px;
        padding: 15px;
        margin: 10px 0;
        box-shadow: 0 3px 10px rgba(0,0,0,0.08);
        border-left: 4px solid var(--zomato-red);
    }
    
    .restaurant-name {
        color: var(--zomato-red);
        font-weight: 700;
        font-size: 1.2rem;
        margin-bottom: 5px;
    }
    
    .rating-badge {
        background-color: var(--zomato-green);
        color: white;
        padding: 3px 8px;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
        display: inline-block;
    }
    
    /* Price indicator */
    .price-indicator {
        color: var(--zomato-green);
        font-weight: 600;
    }
    
    /* Custom divider */
    .custom-divider {
        height: 3px;
        background: linear-gradient(90deg, var(--zomato-red), var(--zomato-dark-red));
        margin: 20px 0;
        border-radius: 2px;
    }
</style>
""", unsafe_allow_html=True)

# Generate sample data function
def generate_sample_data():
    """Generate realistic sample data for Zomato restaurants"""
    
    # Urban areas
    urban_areas = [
        "Connaught Place", "Bandra West", "Koramangala", "Jubilee Hills", 
        "MG Road", "Hauz Khas", "Baner", "Salt Lake", "Gachibowli", "Viman Nagar"
    ]
    
    # Cuisines
    cuisines = [
        "North Indian", "Chinese", "Italian", "South Indian", "Mughlai",
        "Fast Food", "Desserts", "Biryani", "Pizza", "Burger",
        "Mexican", "Thai", "Japanese", "Continental", "Seafood",
        "Street Food", "Cafe", "Barbecue", "Korean", "Mediterranean"
    ]
    
    # Restaurant names
    restaurants = [
        "Spice Kitchen", "Dragon Wok", "Mama Mia", "Biryani Blues", "Burger Point",
        "Tandoori Nights", "Noodle Bar", "Pizza Palace", "Curry Leaf", "Sushi Zen",
        "Taco Bell", "The French Cafe", "Grill House", "Dim Sum", "Kebab Junction",
        "Paneer Palace", "Wok This Way", "Pasta Express", "Dosa Plaza", "Thai Orchid"
    ]
    
    data = []
    for i in range(200):
        area = random.choice(urban_areas)
        cuisine = random.choice(cuisines)
        restaurant = random.choice(restaurants)
        rating = round(random.uniform(3.0, 4.8), 1)
        avg_cost = random.choice([300, 400, 500, 600, 700, 800, 1000, 1200, 1500, 2000])
        votes = random.randint(50, 5000)
        online_delivery = random.choice([True, False])
        table_booking = random.choice([True, False])
        
        data.append({
            'restaurant_id': i + 1,
            'restaurant_name': f"{restaurant} {random.randint(1, 5)}",
            'urban_area': area,
            'cuisine': cuisine,
            'rating': rating,
            'avg_cost_for_two': avg_cost,
            'votes': votes,
            'online_delivery': online_delivery,
            'table_booking': table_booking,
            'latitude': random.uniform(12.9, 13.2),
            'longitude': random.uniform(77.5, 77.7)
        })
    
    return pd.DataFrame(data)

# Initialize session state for data
if 'restaurant_data' not in st.session_state:
    st.session_state.restaurant_data = generate_sample_data()

# Main app
def main():
    # Header Section
    st.markdown('<div class="stAppHeader">', unsafe_allow_html=True)
    st.markdown('<h1 class="title-text">🍽️ Zomato Restaurant Analysis</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle-text">Find popular cuisines and average costs in specific urban areas</p>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Sidebar filters
    with st.sidebar:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("### 🎯 Filter Options")
        
        # Urban area selection
        urban_areas = sorted(st.session_state.restaurant_data['urban_area'].unique())
        selected_areas = st.multiselect(
            "Select Urban Areas:",
            options=urban_areas,
            default=urban_areas[:3]
        )
        
        # Cuisine selection
        all_cuisines = sorted(st.session_state.restaurant_data['cuisine'].unique())
        selected_cuisines = st.multiselect(
            "Filter by Cuisine:",
            options=all_cuisines,
            default=all_cuisines[:5]
        )
        
        # Price range filter
        st.markdown("---")
        st.markdown("#### 💰 Price Range (for two people)")
        min_price = int(st.session_state.restaurant_data['avg_cost_for_two'].min())
        max_price = int(st.session_state.restaurant_data['avg_cost_for_two'].max())
        price_range = st.slider(
            "Select price range:",
            min_value=min_price,
            max_value=max_price,
            value=(300, 1500),
            step=100
        )
        
        # Rating filter
        st.markdown("---")
        st.markdown("#### ⭐ Minimum Rating")
        min_rating = st.slider(
            "Minimum rating:",
            min_value=0.0,
            max_value=5.0,
            value=3.5,
            step=0.5
        )
        
        # Additional filters
        st.markdown("---")
        st.markdown("#### 🛍️ Additional Filters")
        online_delivery = st.checkbox("Online Delivery Available", value=True)
        table_booking = st.checkbox("Table Booking Available", value=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Refresh button
        if st.button("🔄 Refresh Data", use_container_width=True):
            st.session_state.restaurant_data = generate_sample_data()
            st.rerun()
    
    # Apply filters
    filtered_data = st.session_state.restaurant_data.copy()
    
    if selected_areas:
        filtered_data = filtered_data[filtered_data['urban_area'].isin(selected_areas)]
    
    if selected_cuisines:
        filtered_data = filtered_data[filtered_data['cuisine'].isin(selected_cuisines)]
    
    filtered_data = filtered_data[
        (filtered_data['avg_cost_for_two'] >= price_range[0]) &
        (filtered_data['avg_cost_for_two'] <= price_range[1]) &
        (filtered_data['rating'] >= min_rating)
    ]
    
    if online_delivery:
        filtered_data = filtered_data[filtered_data['online_delivery'] == True]
    
    if table_booking:
        filtered_data = filtered_data[filtered_data['table_booking'] == True]
    
    # Main content tabs
    tab1, tab2, tab3, tab4 = st.tabs(["📊 Dashboard", "🍽️ Restaurants", "📈 Analytics", "🗺️ Map View"])
    
    with tab1:
        # Dashboard tab
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown('<div class="metric-card">', unsafe_allow_html=True)
            st.markdown(f'<div class="metric-value">{len(filtered_data)}</div>', unsafe_allow_html=True)
            st.markdown('<div class="metric-label">Restaurants Found</div>', unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col2:
            avg_rating = filtered_data['rating'].mean()
            st.markdown('<div class="metric-card">', unsafe_allow_html=True)
            st.markdown(f'<div class="metric-value">{avg_rating:.1f}</div>', unsafe_allow_html=True)
            st.markdown('<div class="metric-label">Average Rating</div>', unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col3:
            avg_cost = filtered_data['avg_cost_for_two'].mean()
            st.markdown('<div class="metric-card">', unsafe_allow_html=True)
            st.markdown(f'<div class="metric-value">₹{avg_cost:.0f}</div>', unsafe_allow_html=True)
            st.markdown('<div class="metric-label">Avg Cost for Two</div>', unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col4:
            unique_cuisines = filtered_data['cuisine'].nunique()
            st.markdown('<div class="metric-card">', unsafe_allow_html=True)
            st.markdown(f'<div class="metric-value">{unique_cuisines}</div>', unsafe_allow_html=True)
            st.markdown('<div class="metric-label">Cuisines Available</div>', unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)
        
        # Top cuisines and areas
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.markdown("### 🏆 Top 10 Cuisines")
            cuisine_counts = filtered_data['cuisine'].value_counts().head(10)
            
            # Create DataFrame for plotting
            cuisine_df = pd.DataFrame({
                'Cuisine': cuisine_counts.index,
                'Count': cuisine_counts.values
            })
            
            fig = px.bar(
                cuisine_df,
                x='Count',
                y='Cuisine',
                orientation='h',
                color='Count',
                color_continuous_scale='Reds',
                text='Count'
            )
            fig.update_layout(
                height=400,
                showlegend=False,
                xaxis_title="Number of Restaurants",
                yaxis_title="Cuisine",
                plot_bgcolor='white',
                yaxis={'categoryorder': 'total ascending'}
            )
            fig.update_traces(textposition='outside')
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col2:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.markdown("### 📍 Top Urban Areas")
            area_counts = filtered_data['urban_area'].value_counts().head(10)
            
            # Create DataFrame for pie chart
            area_df = pd.DataFrame({
                'Area': area_counts.index,
                'Count': area_counts.values
            })
            
            fig = px.pie(
                area_df,
                values='Count',
                names='Area',
                color_discrete_sequence=px.colors.sequential.Reds,
                hole=0.3
            )
            fig.update_layout(
                height=400,
                showlegend=True,
                legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
            )
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        # Price distribution
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("### 💵 Price Distribution Analysis")
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.histogram(
                filtered_data,
                x='avg_cost_for_two',
                nbins=20,
                color_discrete_sequence=['#CB202D'],
                title='Distribution of Average Cost for Two'
            )
            fig.update_layout(
                height=350,
                xaxis_title="Average Cost for Two (₹)",
                yaxis_title="Number of Restaurants",
                plot_bgcolor='white',
                showlegend=False
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Create price categories
            filtered_data['price_category'] = pd.cut(
                filtered_data['avg_cost_for_two'],
                bins=[0, 500, 1000, 2000, 5000],
                labels=['Budget (<₹500)', 'Moderate (₹500-1000)', 'Expensive (₹1000-2000)', 'Premium (>₹2000)']
            )
            price_cats = filtered_data['price_category'].value_counts()
            
            # Create DataFrame for bar chart
            price_cat_df = pd.DataFrame({
                'Category': price_cats.index,
                'Count': price_cats.values
            })
            
            fig = px.bar(
                price_cat_df,
                x='Category',
                y='Count',
                color='Count',
                color_continuous_scale='Reds',
                text='Count',
                title='Restaurants by Price Category'
            )
            fig.update_layout(
                height=350,
                xaxis_title="Price Category",
                yaxis_title="Number of Restaurants",
                plot_bgcolor='white',
                showlegend=False
            )
            fig.update_traces(textposition='outside')
            st.plotly_chart(fig, use_container_width=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    with tab2:
        # Restaurants tab
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("### 🍽️ Restaurant Listings")
        
        # Sort options
        col1, col2, col3 = st.columns(3)
        with col1:
            sort_by = st.selectbox(
                "Sort by:",
                ["Rating (High to Low)", "Price (Low to High)", "Price (High to Low)", "Name A-Z"]
            )
        
        with col2:
            items_per_page = st.selectbox("Items per page:", [10, 25, 50], index=0)
        
        with col3:
            search_query = st.text_input("🔍 Search restaurants:", "")
        
        # Apply sorting
        if sort_by == "Rating (High to Low)":
            sorted_data = filtered_data.sort_values('rating', ascending=False)
        elif sort_by == "Price (Low to High)":
            sorted_data = filtered_data.sort_values('avg_cost_for_two', ascending=True)
        elif sort_by == "Price (High to Low)":
            sorted_data = filtered_data.sort_values('avg_cost_for_two', ascending=False)
        else:
            sorted_data = filtered_data.sort_values('restaurant_name', ascending=True)
        
        # Apply search
        if search_query:
            sorted_data = sorted_data[
                sorted_data['restaurant_name'].str.contains(search_query, case=False, na=False) |
                sorted_data['cuisine'].str.contains(search_query, case=False, na=False)
            ]
        
        # Pagination
        total_items = len(sorted_data)
        total_pages = max(1, (total_items + items_per_page - 1) // items_per_page)
        
        current_page = st.number_input("Page", min_value=1, max_value=total_pages, value=1)
        start_idx = (current_page - 1) * items_per_page
        end_idx = min(start_idx + items_per_page, total_items)
        
        # Display restaurant cards
        st.markdown(f"**Showing {start_idx + 1}-{end_idx} of {total_items} restaurants**")
        st.markdown("---")
        
        for idx, row in sorted_data.iloc[start_idx:end_idx].iterrows():
            st.markdown(f'''
            <div class="restaurant-card">
                <div class="restaurant-name">{row['restaurant_name']}</div>
                <div style="margin-bottom: 8px;">
                    <span class="rating-badge">⭐ {row['rating']}/5</span>
                    <span style="margin-left: 10px; font-size: 0.9rem; color: #666;">📍 {row['urban_area']}</span>
                </div>
                <div style="margin-bottom: 5px;">
                    <strong>Cuisine:</strong> {row['cuisine']}
                </div>
                <div style="margin-bottom: 5px;">
                    <strong>Avg Cost for Two:</strong> <span class="price-indicator">₹{row['avg_cost_for_two']}</span>
                </div>
                <div style="font-size: 0.8rem; color: #666;">
                    📱 Online Delivery: {'✅ Available' if row['online_delivery'] else '❌ Not Available'} | 
                    🪑 Table Booking: {'✅ Available' if row['table_booking'] else '❌ Not Available'}
                </div>
            </div>
            ''', unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    with tab3:
        # Analytics tab
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("### 📈 Advanced Analytics")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### 📊 Rating vs Price Analysis")
            fig = px.scatter(
                filtered_data,
                x='avg_cost_for_two',
                y='rating',
                color='cuisine',
                size='votes',
                hover_data=['restaurant_name', 'urban_area'],
                color_discrete_sequence=px.colors.qualitative.Set3,
                title='Relationship Between Price and Rating'
            )
            fig.update_layout(
                height=500,
                xaxis_title="Average Cost for Two (₹)",
                yaxis_title="Rating",
                plot_bgcolor='white',
                showlegend=True
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.markdown("#### 🍜 Cuisine Price Comparison")
            top_cuisines = filtered_data['cuisine'].value_counts().head(8).index
            top_cuisines_data = filtered_data[filtered_data['cuisine'].isin(top_cuisines)]
            
            fig = px.box(
                top_cuisines_data,
                x='cuisine',
                y='avg_cost_for_two',
                color='cuisine',
                color_discrete_sequence=px.colors.sequential.Reds,
                title='Price Distribution by Cuisine'
            )
            fig.update_layout(
                height=500,
                xaxis_title="Cuisine",
                yaxis_title="Average Cost for Two (₹)",
                plot_bgcolor='white',
                showlegend=False,
                xaxis_tickangle=45
            )
            st.plotly_chart(fig, use_container_width=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Correlation heatmap
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("#### 🔗 Feature Correlation")
        
        numeric_data = filtered_data.select_dtypes(include=[np.number])
        if len(numeric_data.columns) > 1:
            corr_matrix = numeric_data.corr()
            fig = px.imshow(
                corr_matrix,
                text_auto=True,
                color_continuous_scale='RdBu',
                aspect="auto",
                title='Correlation Between Numerical Features'
            )
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Not enough numeric data for correlation analysis.")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    with tab4:
        # Map view tab
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("### 🗺️ Restaurant Locations")
        
        if not filtered_data.empty:
            # Create map
            fig = px.scatter_mapbox(
                filtered_data,
                lat="latitude",
                lon="longitude",
                hover_name="restaurant_name",
                hover_data=["cuisine", "rating", "avg_cost_for_two", "urban_area"],
                color="avg_cost_for_two",
                size="rating",
                color_continuous_scale="Reds",
                size_max=15,
                zoom=10,
                title='Restaurant Locations on Map'
            )
            
            fig.update_layout(
                mapbox_style="carto-positron",
                height=600,
                margin={"r":0,"t":30,"l":0,"b":0}
            )
            
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.warning("No restaurants found with the current filters.")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Footer
    st.markdown('<div class="footer">', unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("**Zomato Restaurant Analysis Dashboard** • Created for Data Analysis Internship • Data is randomly generated for demonstration")
    st.markdown(f"Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    st.markdown('</div>', unsafe_allow_html=True)

if __name__ == "__main__":
    main()