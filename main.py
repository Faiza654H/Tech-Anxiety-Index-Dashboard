"""
Tech Anxiety Dashboard - Main Application Entry Point

This is the main entry point for the Streamlit application.
Run with: streamlit run main.py
"""

import streamlit as st
from src.config import config
from src.utils.logging import main_logger

def main():
    """Main application entry point"""
    # Configure Streamlit page
    st.set_page_config(
        page_title=config.app.app_title,
        page_icon=config.app.app_icon,
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Log application startup
    main_logger.info("Starting Tech Anxiety Dashboard")
    main_logger.info(f"Configuration: {config.get_summary()}")
    
    # Display welcome message
    st.title(f"{config.app.app_icon} {config.app.app_title}")
    st.markdown("---")
    
    # Show configuration status
    with st.expander("📋 System Configuration", expanded=False):
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("API Status")
            api_status = config.get_summary()["api_status"]
            for api, status in api_status.items():
                icon = "✅" if status else "❌"
                st.write(f"{icon} {api.replace('_', ' ').title()}")
        
        with col2:
            st.subheader("System Settings")
            st.write(f"🔄 Fallback Mode: {'Yes' if config.data.use_fallback_data else 'No'}")
            st.write(f"💾 Cache Enabled: {'Yes' if config.data.cache_enabled else 'No'}")
            st.write(f"🎯 Anomaly Threshold: {config.tai.anomaly_threshold}")
    
    # Placeholder for main application content
    st.info("🚧 Application is under construction. Core components are being implemented.")
    
    # Show next steps
    st.subheader("🎯 Implementation Progress")
    st.write("✅ Project structure created")
    st.write("✅ Configuration system implemented")
    st.write("✅ Logging framework initialized")
    st.write("⏳ Data models and ETL pipeline (next)")
    st.write("⏳ Machine learning components")
    st.write("⏳ Dashboard interface")

if __name__ == "__main__":
    main()