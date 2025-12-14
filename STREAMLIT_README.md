# Tech Anxiety Dashboard - Streamlit Application

## Overview

The Tech Anxiety Dashboard is a comprehensive web application built with Streamlit that tracks and visualizes public stress and anxiety related to technology adoption, including AI, automation, layoffs, and major tech launches.

## Features Implemented

### ✅ Task 8: Streamlit Application Framework

**8.1 Main Application Structure**
- Multi-page Streamlit application with navigation
- Session state management for user interactions
- Responsive layout with sidebar navigation
- Application configuration and settings management
- Modular page structure with placeholder implementations

**8.2 Data Loading and Caching System**
- Efficient data loading with Streamlit caching
- Automatic data refresh and update detection
- Data source health monitoring
- Fallback data system integration
- Cache management and invalidation

## Application Structure

```
streamlit_app.py          # Main application entry point
pages/                    # Individual page modules
├── __init__.py
├── homepage.py          # Main dashboard (implemented)
├── explore.py           # Time series exploration (placeholder)
├── events.py            # Event timeline (placeholder)
├── correlations.py      # Correlation analysis (placeholder)
├── explainability.py    # Index calculation details (placeholder)
├── alerts.py            # Anomaly alerts (placeholder)
└── forecasting.py       # Forecasting visualization (placeholder)

src/app/
├── data_loader.py       # Data loading and caching system
└── ui_components.py     # Reusable UI components
```

## Running the Application

### Prerequisites

1. Install required dependencies:
```bash
pip install streamlit plotly pandas numpy
```

2. Ensure the project structure is set up with all ETL and ML components from previous tasks.

### Starting the Application

Run the Streamlit application:
```bash
streamlit run streamlit_app.py
```

The application will be available at `http://localhost:8501`

### Configuration

The application automatically detects API keys and falls back to sample data when they're not available. You can configure API keys in a `.env` file:

```env
NEWSAPI_KEY=your_news_api_key
REDDIT_CLIENT_ID=your_reddit_client_id
REDDIT_CLIENT_SECRET=your_reddit_client_secret
FRED_API_KEY=your_fred_api_key
```

## Current Features

### Homepage Dashboard
- Tech Anxiety Index display with current value and trends
- Key drivers pie chart showing component contributions
- Latest spike detection and annotation
- Data source status monitoring
- Quick statistics and metrics
- Sample data loading functionality

### Navigation
- Multi-page navigation with sidebar
- System status monitoring
- Data refresh capabilities
- Settings modal for TAI weight adjustment
- Export options (placeholder)

### Data Management
- Intelligent caching system with TTL
- Automatic fallback to sample data
- Health monitoring for all data sources
- Cache invalidation and refresh
- Session state management

## Next Steps

The following pages are implemented as placeholders and will be developed in subsequent tasks:

- **Task 10**: Explore page with interactive time series
- **Task 11**: Events timeline page
- **Task 12**: Correlation analysis page
- **Task 13**: Explainability panel
- **Task 14**: Alerts and anomaly detection
- **Task 15**: Export functionality
- **Task 16**: Forecasting visualization

## Technical Notes

### Session State Variables
- `current_page`: Active page navigation
- `data_loaded`: Data loading status
- `tai_weights`: Component weights for TAI calculation
- `anomaly_threshold`: Anomaly detection sensitivity
- `last_data_refresh`: Timestamp of last data update

### Caching Strategy
- Streamlit `@st.cache_data` for data loading functions
- TTL-based cache expiration (configurable)
- Cache invalidation on configuration changes
- Separate caching for different data components

### Error Handling
- Graceful fallback to sample data
- User-friendly error messages
- Logging for debugging and monitoring
- Automatic retry mechanisms for data loading

## Development

To extend the application:

1. Add new pages in the `pages/` directory
2. Update the navigation in `streamlit_app.py`
3. Use the data loading functions from `src/app/data_loader.py`
4. Follow the UI component patterns in `src/app/ui_components.py`

The application is designed to be modular and extensible, with clear separation between data loading, UI components, and page-specific logic.