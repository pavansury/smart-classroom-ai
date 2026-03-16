"""
Smart Classroom AI - Web Dashboard
Real-time attendance monitoring and analytics
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import os
import sys

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database.db import AttendanceDB
from app.config import DB_PATH, CSV_PATH, MODE


# Page configuration
st.set_page_config(
    page_title="Smart Classroom AI Dashboard",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 36px;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        padding: 20px;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
    }
    </style>
""", unsafe_allow_html=True)


@st.cache_resource
def get_database():
    """Get database instance"""
    return AttendanceDB(DB_PATH)


def load_attendance_data(db, filter_date=None, time_range_hours=None):
    """Load attendance data from database with optional time range filter"""
    if filter_date:
        records = db.get_attendance_by_date(filter_date)
    else:
        records = db.get_recent_attendance(limit=1000)
    
    if not records:
        return pd.DataFrame()
    
    df = pd.DataFrame(records, columns=['ID', 'Timestamp', 'Date', 'Time', 'Student Count'])
    
    # Apply time range filter if specified (for date-based queries)
    if time_range_hours is not None and not df.empty:
        cutoff_time = datetime.now() - timedelta(hours=time_range_hours)
        df['timestamp_parsed'] = pd.to_datetime(df['Timestamp'])
        df = df[df['timestamp_parsed'] >= cutoff_time]
        df = df.drop(columns=['timestamp_parsed'])
    
    return df


def main():
    """Main dashboard function"""
    
    # Header
    st.markdown('<p class="main-header">🎓 Smart Classroom AI Dashboard</p>', 
                unsafe_allow_html=True)
    
    # Initialize database
    db = get_database()
    
    # Sidebar
    st.sidebar.title("📊 Dashboard Controls")
    st.sidebar.markdown("---")
    
    # Date filter
    today = datetime.now().date()
    date_filter = st.sidebar.date_input(
        "Select Date",
        value=today,
        max_value=today
    )
    
    # Time range filter
    st.sidebar.markdown("---")
    st.sidebar.subheader("⏱️ Time Range Filter")
    
    time_range_options = {
        "Last 1 Hour": 1,
        "Last 3 Hours": 3,
        "Last 6 Hours": 6,
        "Last 12 Hours": 12,
        "Last 24 Hours": 24,
        "All Today's Records": None
    }
    
    time_range_selected = st.sidebar.selectbox(
        "Show records from:",
        options=list(time_range_options.keys()),
        index=5  # Default to "All Today's Records"
    )
    
    time_range_hours = time_range_options[time_range_selected]
    
    # Refresh button
    st.sidebar.markdown("---")
    if st.sidebar.button("🔄 Refresh Data", width='stretch'):
        st.cache_resource.clear()
        st.rerun()
    
    # Auto-refresh toggle
    auto_refresh = st.sidebar.checkbox("Auto Refresh (5s)", value=False)
    
    st.sidebar.markdown("---")
    st.sidebar.info("💡 **Tip:** The system automatically saves attendance every minute during detection.")
    
    # Load data
    date_str = date_filter.strftime("%Y-%m-%d")
    df = load_attendance_data(db, date_str, time_range_hours=time_range_hours)
    
    # Create display string for time range
    if time_range_hours:
        time_range_display = f"{date_str} ({time_range_selected})"
    else:
        time_range_display = date_str
    
    # Get statistics
    stats = db.get_statistics(date_str)
    
    # Main content
    if df.empty:
        st.warning(f"⚠️ No attendance data available for {time_range_display}")
        st.info("Start the detection system (`python -m app.main`) to begin collecting data.")
        return
    
    # Key Metrics Row
    st.subheader(f"📈 Overview - {time_range_display}")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        current_count = df.iloc[0]['Student Count'] if not df.empty else 0
        st.metric(
            label="🎯 Current Count",
            value=current_count,
            delta=None
        )
    
    with col2:
        st.metric(
            label="📊 Average",
            value=f"{stats['avg_attendance']:.1f}",
            delta=None
        )
    
    with col3:
        st.metric(
            label="📈 Maximum",
            value=stats['max_attendance'],
            delta=None
        )
    
    with col4:
        st.metric(
            label="📉 Minimum",
            value=stats['min_attendance'],
            delta=None
        )
    
    st.markdown("---")
    
    # Charts Row
    col_left, col_right = st.columns(2)
    
    with col_left:
        st.subheader("📉 Attendance Timeline")
        
        # Line chart
        fig_line = px.line(
            df,
            x='Time',
            y='Student Count',
            title=f'Student Count Over Time - {date_str}',
            labels={'Student Count': 'Number of Students', 'Time': 'Time of Day'},
            markers=True
        )
        
        fig_line.update_layout(
            xaxis_title="Time",
            yaxis_title="Student Count",
            hovermode='x unified'
        )
        
        st.plotly_chart(fig_line, width='stretch')
    
    with col_right:
        st.subheader("📊 Distribution")
        
        # Histogram
        fig_hist = px.histogram(
            df,
            x='Student Count',
            title='Attendance Distribution',
            labels={'Student Count': 'Number of Students', 'count': 'Frequency'},
            nbins=20
        )
        
        fig_hist.update_layout(
            xaxis_title="Number of Students",
            yaxis_title="Frequency",
            showlegend=False
        )
        
        st.plotly_chart(fig_hist, width='stretch')
    
    st.markdown("---")
    
    # Recent Records Table
    st.subheader(f"📋 Recent Attendance Records ({time_range_selected})")
    
    # Display options
    col1, col2 = st.columns([3, 1])
    with col1:
        record_count_info = f"📅 Showing {len(df)} total records from {time_range_display}"
        st.markdown(record_count_info)
    with col2:
        num_records = st.selectbox("Show records", [10, 25, 50, 100], index=0)
    
    # Display table
    display_df = df.head(num_records)[['Timestamp', 'Time', 'Student Count']]
    st.dataframe(
        display_df,
        width='stretch',
        hide_index=True
    )
    
    # Download button
    st.download_button(
        label="📥 Download Data (CSV)",
        data=df.to_csv(index=False).encode('utf-8'),
        file_name=f'attendance_{date_str}.csv',
        mime='text/csv'
    )
    
    # Footer
    st.markdown("---")
    st.markdown(
        f"**Last Updated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | "
        f"**Total Records:** {len(df)}"
    )
    
    # Auto-refresh
    if auto_refresh:
        import time
        time.sleep(5)
        st.rerun()


if __name__ == "__main__":
    main()