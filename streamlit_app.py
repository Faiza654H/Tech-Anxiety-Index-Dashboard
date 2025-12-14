"""
Tech Anxiety Dashboard - Streamlit Multi-Page Application

This is the main Streamlit application with multi-page architecture.
Run with: streamlit run streamlit_app.py
"""

import streamlit as st
from pathlib import Path
import sys
from datetime import datetime

# Add src to path for imports
sys.path.append(str(Path(__file__).parent / "src"))

from src.config import config
from src.utils.logging import main_logger

# Import page modules
from pages import (
    homepage,
    explore,
    events,
    correlations,
    explainability,
    alerts,
    forecasting,
    export
)

def initialize_session_state():
    """Initialize session state variables for the application"""
    
    # Navigation state
    if 'current_page' not in st.session_state:
        st.session_state.current_page = 'Homepage'
    
    # Data loading state
    if 'data_loaded' not in st.session_state:
        st.session_state.data_loaded = False
    
    if 'last_data_refresh' not in st.session_state:
        st.session_state.last_data_refresh = None
    
    # TAI calculation state
    if 'tai_weights' not in st.session_state:
        st.session_state.tai_weights = config.tai.default_weights.copy()
    
    if 'tai_data' not in st.session_state:
        st.session_state.tai_data = None
    
    # Filter and selection state
    if 'date_range' not in st.session_state:
        st.session_state.date_range = None
    
    if 'selected_components' not in st.session_state:
        st.session_state.selected_components = list(config.tai.default_weights.keys())
    
    # Anomaly detection state
    if 'anomaly_threshold' not in st.session_state:
        st.session_state.anomaly_threshold = config.tai.anomaly_threshold
    
    # Export state
    if 'export_format' not in st.session_state:
        st.session_state.export_format = 'CSV'
    
    # UI state
    if 'sidebar_expanded' not in st.session_state:
        st.session_state.sidebar_expanded = True

def setup_page_config():
    """Configure Streamlit page settings"""
    st.set_page_config(
        page_title=config.app.app_title,
        page_icon=config.app.app_icon,
        layout="wide",
        initial_sidebar_state="expanded" if st.session_state.get('sidebar_expanded', True) else "collapsed"
    )

def create_navigation():
    """Create navigation sidebar"""
    with st.sidebar:
        st.title(f"{config.app.app_icon} {config.app.app_title}")
        st.markdown("---")
        
        # Navigation menu
        pages = {
            "📊 Homepage": "homepage",
            "🔍 Explore": "explore", 
            "📅 Events": "events",
            "🔗 Correlations": "correlations",
            "🧮 Explainability": "explainability",
            "🚨 Alerts": "alerts",
            "📈 Forecasting": "forecasting",
            "📥 Export": "export"
        }
        
        # Create navigation buttons
        for page_name, page_key in pages.items():
            if st.button(
                page_name, 
                key=f"nav_{page_key}",
                use_container_width=True,
                type="primary" if st.session_state.current_page == page_key else "secondary"
            ):
                st.session_state.current_page = page_key
                st.rerun()
        
        st.markdown("---")
        
        # System status
        with st.expander("🔧 System Status", expanded=False):
            api_status = config.get_summary()["api_status"]
            
            st.subheader("API Status")
            for api, status in api_status.items():
                icon = "✅" if status else "❌"
                st.write(f"{icon} {api.replace('_', ' ').title()}")
            
            st.subheader("Data Status")
            if st.session_state.data_loaded:
                icon = "✅"
                status_text = "Loaded"
                if st.session_state.last_data_refresh:
                    status_text += f" ({st.session_state.last_data_refresh.strftime('%H:%M')})"
            else:
                icon = "⏳"
                status_text = "Not loaded"
            
            st.write(f"{icon} Data: {status_text}")
            st.write(f"🔄 Fallback Mode: {'Yes' if config.data.use_fallback_data else 'No'}")
            
            # Data refresh button
            if st.button("🔄 Refresh Data", use_container_width=True):
                with st.spinner("Refreshing data..."):
                    try:
                        from src.app.data_loader import refresh_all_data, clear_all_cache
                        
                        # Clear cache and refresh
                        clear_all_cache()
                        results = refresh_all_data()
                        
                        # Update session state
                        success_count = sum(1 for success in results.values() if success)
                        if success_count > 0:
                            st.session_state.data_loaded = True
                            st.session_state.last_data_refresh = datetime.now()
                            st.success(f"✅ Refreshed {success_count} data sources")
                        else:
                            st.warning("⚠️ No data sources available")
                            
                    except Exception as e:
                        st.error(f"❌ Refresh failed: {str(e)}")
                
                st.rerun()

def create_header():
    """Create main content header"""
    col1, col2, col3 = st.columns([3, 1, 1])
    
    with col1:
        page_titles = {
            "homepage": "📊 Tech Anxiety Dashboard",
            "explore": "🔍 Explore Time Series Data", 
            "events": "📅 Technology Events Timeline",
            "correlations": "🔗 Correlation Analysis",
            "explainability": "🧮 Index Calculation Details",
            "alerts": "🚨 Anomaly Alerts",
            "forecasting": "📈 Forecasting & Predictions",
            "export": "📥 Data Export Center"
        }
        
        current_title = page_titles.get(st.session_state.current_page, "Tech Anxiety Dashboard")
        st.title(current_title)
    
    with col2:
        # Quick actions
        if st.button("📥 Export", key="header_export"):
            st.session_state.show_export_modal = True
    
    with col3:
        # Settings
        if st.button("⚙️ Settings", key="header_settings"):
            st.session_state.show_settings_modal = True

def show_modals():
    """Display modal dialogs if triggered"""
    
    # Export modal
    if st.session_state.get('show_export_modal', False):
        with st.expander("📥 Export Data", expanded=True):
            col1, col2 = st.columns(2)
            
            with col1:
                export_format = st.selectbox(
                    "Format",
                    ["CSV", "PNG"],
                    index=0 if st.session_state.export_format == "CSV" else 1
                )
                st.session_state.export_format = export_format
            
            with col2:
                if st.button("Download", key="export_download"):
                    st.info("Export functionality will be implemented in task 15")
                    st.session_state.show_export_modal = False
            
            if st.button("Close", key="export_close"):
                st.session_state.show_export_modal = False
    
    # Settings modal
    if st.session_state.get('show_settings_modal', False):
        with st.expander("⚙️ Application Settings", expanded=True):
            st.subheader("TAI Component Weights")
            
            # Weight sliders
            total_weight = 0
            new_weights = {}
            
            for component, current_weight in st.session_state.tai_weights.items():
                weight = st.slider(
                    component.replace('_', ' ').title(),
                    min_value=0.0,
                    max_value=1.0,
                    value=current_weight,
                    step=0.05,
                    key=f"weight_{component}"
                )
                new_weights[component] = weight
                total_weight += weight
            
            # Normalize weights to sum to 1.0
            if total_weight > 0:
                for component in new_weights:
                    new_weights[component] = new_weights[component] / total_weight
            
            st.session_state.tai_weights = new_weights
            
            st.subheader("Anomaly Detection")
            st.session_state.anomaly_threshold = st.slider(
                "Anomaly Threshold (Z-score)",
                min_value=1.0,
                max_value=4.0,
                value=st.session_state.anomaly_threshold,
                step=0.1
            )
            
            col1, col2 = st.columns(2)
            with col1:
                if st.button("Reset to Defaults", key="settings_reset"):
                    st.session_state.tai_weights = config.tai.default_weights.copy()
                    st.session_state.anomaly_threshold = config.tai.anomaly_threshold
                    st.rerun()
            
            with col2:
                if st.button("Close", key="settings_close"):
                    st.session_state.show_settings_modal = False

def route_to_page():
    """Route to the appropriate page based on current_page state"""
    
    page_modules = {
        "homepage": homepage,
        "explore": explore,
        "events": events,
        "correlations": correlations,
        "explainability": explainability,
        "alerts": alerts,
        "forecasting": forecasting,
        "export": export
    }
    
    current_page = st.session_state.current_page
    
    if current_page in page_modules:
        try:
            page_modules[current_page].show()
        except Exception as e:
            st.error(f"Error loading page '{current_page}': {str(e)}")
            st.info("This page is under development. Please check back later.")
    else:
        st.error(f"Unknown page: {current_page}")
        st.session_state.current_page = "homepage"
        st.rerun()

def main():
    """Main application entry point"""
    
    # Initialize session state
    initialize_session_state()
    
    # Configure page
    setup_page_config()
    
    # Log application startup
    main_logger.info(f"Starting Tech Anxiety Dashboard - Page: {st.session_state.current_page}")
    
    # Create navigation
    create_navigation()
    
    # Create header
    create_header()
    
    # Show modals if needed
    show_modals()
    
    # Add separator
    st.markdown("---")
    
    # Route to current page
    route_to_page()
    
    # Footer
    st.markdown("---")
    with st.container():
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.markdown(
                "<div style='text-align: center; color: #666;'>"
                f"Tech Anxiety Dashboard v1.0 | "
                f"Data Mode: {'Fallback' if config.data.use_fallback_data else 'Live APIs'}"
                "</div>",
                unsafe_allow_html=True
            )

if __name__ == "__main__":
    main()