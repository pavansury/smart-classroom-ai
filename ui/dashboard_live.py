"""
Smart Classroom AI - Live Dashboard
Real-time monitoring with auto-refresh and live count display
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import os
import sys
import time

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database.db import AttendanceDB
from app.config import DB_PATH, CSV_PATH, LIVE_THRESHOLD, MODE


# Page configuration
st.set_page_config(
    page_title="🔴 LIVE - Smart Classroom AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for live indicator
st.markdown("""
    <style>
    .main-header {
        font-size: 36px;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        padding: 20px;
    }
    .live-indicator {
        display: inline-block;
        width: 12px;
        height: 12px;
        background-color: #ff0000;
        border-radius: 50%;
        animation: blink 1.5s infinite;
        margin-right: 8px;
    }
    @keyframes blink {
        0%, 50%, 100% { opacity: 1; }
        25%, 75% { opacity: 0.3; }
    }
    .live-count {
        font-size: 72px;
        font-weight: bold;
        color: #00ff00;
        text-align: center;
        text-shadow: 0 0 10px rgba(0,255,0,0.5);
    }
    .status-live {
        color: #00ff00;
        font-weight: bold;
    }
    .status-offline {
        color: #ff0000;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)


@st.cache_resource
def get_database():
    """Get database instance"""
    return AttendanceDB(DB_PATH)


def is_system_live(last_update_time, threshold_seconds=None):
    """Check if detection system is currently running"""
    if threshold_seconds is None:
        threshold_seconds = LIVE_THRESHOLD
    
    if last_update_time is None:
        return False
    
    try:
        last_time = datetime.strptime(last_update_time, "%Y-%m-%d %H:%M:%S")
        current_time = datetime.now()
        time_diff = (current_time - last_time).total_seconds()
        return time_diff < threshold_seconds
    except:
        return False


def load_attendance_data(db, filter_date=None, limit=1000, time_range_hours=None):
    """Load attendance data from database with optional time range filter"""
    if filter_date:
        records = db.get_attendance_by_date(filter_date)
    else:
        records = db.get_recent_attendance(limit=limit)
    
    if not records:
        return pd.DataFrame()
    
    df = pd.DataFrame(records, columns=['ID', 'Timestamp', 'Date', 'Time', 'Student Count'])
    
    # Apply time range filter if specified
    if time_range_hours is not None and not df.empty:
        cutoff_time = datetime.now() - timedelta(hours=time_range_hours)
        df['timestamp_parsed'] = pd.to_datetime(df['Timestamp'])
        df = df[df['timestamp_parsed'] >= cutoff_time]
        df = df.drop(columns=['timestamp_parsed'])
    
    return df


def main():
    """Main dashboard function"""
    
    # Show current mode
    if MODE == "testing":
        st.info("🧪 **TESTING MODE** - Updates every 10 seconds | Change MODE in config.py for production")
    
    # Header with live indicator
    col_header1, col_header2, col_header3 = st.columns([1, 2, 1])
    with col_header2:
        st.markdown('<p class="main-header">🎓 Smart Classroom AI</p>', 
                    unsafe_allow_html=True)
    
    # Initialize database
    db = get_database()
    
    # Sidebar
    st.sidebar.title("📊 Dashboard Controls")
    st.sidebar.markdown("---")
    
    # View mode selection
    view_mode = st.sidebar.radio(
        "📺 View Mode",
        ["🔴 Live Monitor", "📅 Historical Data"],
        index=0
    )
    
    # Auto-refresh settings
    if view_mode == "🔴 Live Monitor":
        auto_refresh = st.sidebar.checkbox("🔄 Auto Refresh", value=True)
        
        if auto_refresh:
            refresh_interval = st.sidebar.slider(
                "Refresh Interval (seconds)",
                min_value=1,
                max_value=10,
                value=2
            )
        
        # Time range filter for recent records
        st.sidebar.markdown("---")
        st.sidebar.subheader("⏱️ Time Range Filter")
        
        time_range_options = {
            "Last 1 Hour": 1,
            "Last 3 Hours": 3,
            "Last 6 Hours": 6,
            "Last 12 Hours": 12,
            "Last 24 Hours": 24,
            "All Records": None
        }
        
        time_range_selected = st.sidebar.selectbox(
            "Show records from:",
            options=list(time_range_options.keys()),
            index=4  # Default to "Last 24 Hours"
        )
        
        time_range_hours = time_range_options[time_range_selected]
        
    else:
        auto_refresh = False
        time_range_hours = None
        # Date filter for historical data
        today = datetime.now().date()
        date_filter = st.sidebar.date_input(
            "Select Date",
            value=today,
            max_value=today
        )
    
    # Manual refresh button
    if st.sidebar.button("🔄 Refresh Now", width='stretch'):
        st.rerun()
    
    st.sidebar.markdown("---")
    st.sidebar.info("💡 **Tip:** Run the detection system to see live data:\n\n`python -m app.main`")
    
    # Load data based on mode
    if view_mode == "🔴 Live Monitor":
        df = load_attendance_data(db, filter_date=None, limit=1000, time_range_hours=time_range_hours)
        if time_range_hours:
            date_str = f"Last {time_range_hours} Hour{'s' if time_range_hours > 1 else ''}"
        else:
            date_str = "All Records"
        stats = db.get_statistics(datetime.now().strftime("%Y-%m-%d"))
    else:
        date_str = date_filter.strftime("%Y-%m-%d")
        df = load_attendance_data(db, filter_date=date_str)
        stats = db.get_statistics(date_str)
    
    # Check if system is live
    last_update = df.iloc[0]['Timestamp'] if not df.empty else None
    is_live = is_system_live(last_update) if view_mode == "🔴 Live Monitor" else False
    
    # Live status indicator
    status_col1, status_col2, status_col3 = st.columns([1, 2, 1])
    with status_col2:
        if view_mode == "🔴 Live Monitor":
            if is_live:
                st.markdown(
                    '<div style="text-align: center;">'
                    '<span class="live-indicator"></span>'
                    '<span class="status-live">🔴 LIVE - Detection Active</span>'
                    '</div>',
                    unsafe_allow_html=True
                )
            else:
                st.markdown(
                    '<div style="text-align: center;">'
                    '<span class="status-offline">⚫ OFFLINE - No Recent Data</span>'
                    '</div>',
                    unsafe_allow_html=True
                )
    
    st.markdown("---")
    
    # Main content
    if df.empty:
        st.warning(f"⚠️ No attendance data available for {date_str}")
        st.info("""
        **To start collecting data:**
        
        1. **With Camera:** `python -m app.main`
        2. **Demo Mode:** `python live_demo_terminal.py`
        3. **Sample Data:** `python utils/populate_db.py`
        """)
        return
    
    # LIVE COUNT - Large display for live mode
    if view_mode == "🔴 Live Monitor":
        st.subheader("📊 Current Status")
        
        current_count = df.iloc[0]['Student Count'] if not df.empty else 0
        last_update_time = df.iloc[0]['Time'] if not df.empty else "N/A"
        
        # Big live count display
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.markdown(
                f'<div class="live-count">{current_count}</div>'
                f'<div style="text-align: center; font-size: 24px; color: #888;">Students Present</div>'
                f'<div style="text-align: center; font-size: 16px; color: #666;">Last Update: {last_update_time}</div>',
                unsafe_allow_html=True
            )
        
        st.markdown("---")
    
    # Key Metrics Row
    st.subheader(f"📈 Statistics - {date_str}")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        current_count = df.iloc[0]['Student Count'] if not df.empty else 0
        st.metric(
            label="🎯 Current",
            value=current_count
        )
    
    with col2:
        st.metric(
            label="📊 Average",
            value=f"{stats['avg_attendance']:.1f}"
        )
    
    with col3:
        st.metric(
            label="📈 Maximum",
            value=stats['max_attendance']
        )
    
    with col4:
        st.metric(
            label="📉 Minimum",
            value=stats['min_attendance']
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
            title=f'Student Count Over Time',
            labels={'Student Count': 'Number of Students', 'Time': 'Time'},
            markers=True
        )
        
        fig_line.update_layout(
            xaxis_title="Time",
            yaxis_title="Student Count",
            hovermode='x unified'
        )
        
        # Highlight current point in live mode
        if view_mode == "🔴 Live Monitor" and not df.empty:
            fig_line.add_scatter(
                x=[df.iloc[0]['Time']],
                y=[df.iloc[0]['Student Count']],
                mode='markers',
                marker=dict(size=15, color='red'),
                name='Current'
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
    time_range_display = time_range_selected if view_mode == "🔴 Live Monitor" else f"Date: {date_str}"
    st.subheader(f"📋 Recent Records ({time_range_display})")
    
    # Display options
    col1, col2 = st.columns([3, 1])
    with col2:
        num_records = st.selectbox("Show records", [10, 25, 50, 100], index=0)
    
    # Display table
    display_df = df.head(num_records)[['Timestamp', 'Student Count']]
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
    footer_cols = st.columns([2, 1, 1])
    with footer_cols[0]:
        st.markdown(f"**Last Updated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    with footer_cols[1]:
        st.markdown(f"**Total Records:** {len(df)}")
    with footer_cols[2]:
        if is_live:
            st.markdown("**Status:** 🟢 Live")
        else:
            st.markdown("**Status:** ⚫ Offline")
    
    # Auto-refresh implementation
    if view_mode == "🔴 Live Monitor" and auto_refresh:
        time.sleep(refresh_interval)
        st.rerun()


if __name__ == "__main__":
    main()
