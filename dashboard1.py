import streamlit as st
import pandas as pd
import plotly.express as px

# 1. Page Configuration
st.set_page_config(page_title="Fremont Bridge Bike Traffic", layout="wide")

st.title("🚴‍♂️ Seattle Fremont Bridge: Bicycle Traffic Dashboard")
st.markdown("Explore cycling trends, find the best time to ride, and avoid peak traffic hours.")

# 2. Load the cleaned data
@st.cache_data
def load_data():
    df = pd.read_csv('Fremont_Bridge_Bicycle_Counter.csv')
    df.dropna(inplace=True)
    df['Date'] = pd.to_datetime(df['Date'])
    
    df.rename(columns={
        'Fremont Bridge Sidewalks, south of N 34th St Cyclist East Sidewalk': 'East_Pathway', 
        'Fremont Bridge Sidewalks, south of N 34th St Cyclist West Sidewalk': 'West_Pathway',
        'Fremont Bridge Sidewalks, south of N 34th St Total': 'Total_Traffic'
    }, inplace=True)
    
    df['Hour'] = df['Date'].dt.hour
    df['DayOfWeek'] = df['Date'].dt.day_name()
    df['Month'] = df['Date'].dt.month_name()
    df['Year'] = df['Date'].dt.year
    
    days_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    df['DayOfWeek'] = pd.Categorical(df['DayOfWeek'], categories=days_order, ordered=True)
    
    return df

df = load_data()

# 3. Interactive Sidebar Filters
st.sidebar.header("Filters / Controls")

selected_year = st.sidebar.selectbox("Select Year", options=['All Years'] + list(df['Year'].unique()))
pathway = st.sidebar.radio("Select Pathway", ['Total_Traffic', 'East_Pathway', 'West_Pathway'])

if selected_year != 'All Years':
    filtered_df = df[df['Year'] == selected_year]
else:
    filtered_df = df

# 4. First Visualization: Average Traffic by Hour
st.subheader(f"Average Traffic by Hour of Day ({selected_year})")

hourly_avg = filtered_df.groupby('Hour')[pathway].mean().reset_index()

fig_hourly = px.line(
    hourly_avg, 
    x='Hour', 
    y=pathway, 
    title="When is the bridge most crowded?",
    labels={'Hour': 'Hour of the Day (0-23)', pathway: 'Average Number of Bikes'},
    markers=True
)

fig_hourly.update_layout(template='plotly_dark' if st.get_option('theme.base') == 'dark' else 'plotly_white')

st.plotly_chart(fig_hourly, width='stretch')

st.markdown("---")
st.subheader("Weekend vs. Weekday Trends")
st.info("I will add a second graph here at the next stage.")