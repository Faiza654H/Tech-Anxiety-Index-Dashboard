# Tech Anxiety Dashboard

A comprehensive web application that measures and visualizes public stress and anxiety related to technology adoption, including AI, automation, layoffs, and major tech launches. The system combines multiple data sources to create a unified "Tech Anxiety Index" with interactive visualizations and exploration capabilities.

## 🌟 Overview

The Tech Anxiety Dashboard aggregates data from Google Trends, news APIs, social media, layoffs databases, and economic indicators to create a composite metric that quantifies public stress levels related to technology adoption. The application provides interactive visualizations, forecasting capabilities, and detailed analysis tools for researchers, analysts, and policymakers.

## 🚀 Quick Start

### Option 1: Docker Deployment (Recommended)

**Prerequisites:**
- Docker 20.10+ and Docker Compose 2.0+
- 4GB+ available RAM
- 10GB+ available disk space

**Windows:**
```bash
# Run the automated deployment script
deploy.bat

# Or manually with Docker Compose
docker-compose up -d --build
```

**Linux/Mac:**
```bash
# Make script executable and run
chmod +x deploy.sh
./deploy.sh

# Or manually with Docker Compose
docker-compose up -d --build
```

**Manual Docker Setup:**
```bash
# 1. Clone and navigate to project
git clone <repository-url>
cd tech-anxiety-dashboard

# 2. Create environment file
cp .env.template .env
# Edit .env with your API keys (optional - will use sample data without keys)

# 3. Build and run with Docker Compose
docker-compose up -d --build

# 4. Verify deployment
docker-compose ps
docker-compose logs -f

# 5. Access at http://localhost:8501
```

**Docker Troubleshooting:**
```bash
# Check container status
docker-compose ps

# View logs
docker-compose logs app

# Restart services
docker-compose restart

# Clean rebuild
docker-compose down
docker-compose up -d --build --force-recreate
```

### Option 2: Local Development

**Prerequisites:**
- Python 3.8+ (3.11+ recommended for best performance)
- pip 21.0+ package manager
- 8GB+ available RAM (for ML models)
- Git (for cloning repository)

**System Requirements by OS:**

*Windows 10/11:*
```bash
# Install Python from python.org or Microsoft Store
# Ensure pip and venv are available
python --version  # Should be 3.8+
pip --version     # Should be 21.0+

# Run automated setup
run.bat
```

*Linux (Ubuntu/Debian):*
```bash
# Install Python and dependencies
sudo apt update
sudo apt install python3 python3-pip python3-venv git

# Run automated setup
chmod +x run.sh
./run.sh
```

*macOS:*
```bash
# Install Python via Homebrew (recommended)
brew install python3 git

# Or use system Python (ensure 3.8+)
python3 --version

# Run automated setup
chmod +x run.sh
./run.sh
```

**Manual Local Setup (Step-by-Step):**

```bash
# 1. Clone repository
git clone <repository-url>
cd tech-anxiety-dashboard

# 2. Create and activate virtual environment
python3 -m venv venv

# Activate virtual environment:
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 3. Upgrade pip and install dependencies
pip install --upgrade pip
pip install -r requirements.txt

# 4. Create environment configuration
cp .env.template .env
# Edit .env with your API keys (optional - see Configuration section)

# 5. Create required directories
mkdir -p logs data/cache data/sample exports notebooks

# 6. Initialize sample data (if no API keys)
python -c "from src.utils.fallback_data import generate_all_sample_data; generate_all_sample_data()"

# 7. Run the application
streamlit run main.py --server.port 8501 --server.address localhost

# 8. Access at http://localhost:8501
```

**Local Development Troubleshooting:**

```bash
# Python version issues
python3 --version  # Must be 3.8+
pip --version      # Must be 21.0+

# Virtual environment issues
deactivate         # Exit current venv
rm -rf venv        # Remove corrupted venv
python3 -m venv venv  # Recreate

# Dependency issues
pip install --upgrade pip setuptools wheel
pip install -r requirements.txt --force-reinstall

# Port conflicts
netstat -an | grep 8501  # Check if port is in use
streamlit run main.py --server.port 8502  # Use different port

# Memory issues
# Reduce ML model usage in src/config.py
# Set ENABLE_ML_MODELS=False for minimal setup

# Permission issues (Linux/Mac)
chmod +x run.sh deploy.sh
sudo chown -R $USER:$USER .
```

### Option 3: Using Makefile (Linux/Mac)

```bash
# Setup development environment
make setup-dev

# Run locally
make dev-run

# Or deploy with Docker
make deploy-prod
```

## 📊 Features

### Core Functionality
- **Tech Anxiety Index (TAI)**: Composite metric (0-100 scale) combining multiple stress indicators
- **Multi-source Data Collection**: Google Trends, NewsAPI, Reddit, layoffs.fyi, FRED economic data
- **Automatic Fallbacks**: Uses synthetic sample data when API keys are unavailable
- **Real-time Processing**: Live data updates and index recalculation

### Interactive Visualizations
- **Homepage Dashboard**: Current TAI value with key drivers and spike annotations
- **Time Series Explorer**: Synchronized charts with zoom and brush functionality
- **Event Timeline**: Chronological display of tech events, layoffs, and policy changes
- **Correlation Matrix**: Dynamic correlation analysis between all metrics
- **Explainability Panel**: Interactive weight adjustment and calculation transparency

### Advanced Analytics
- **Sentiment Analysis**: HuggingFace transformer models for text sentiment scoring
- **Topic Modeling**: BERTopic clustering for news and social media content
- **Anomaly Detection**: Statistical z-score analysis with configurable thresholds
- **Forecasting**: Prophet/ARIMA models for 7-14 day predictions
- **Export Capabilities**: CSV data and PNG chart exports with metadata

## 🔧 Configuration

### Environment Variables

Create a `.env` file from the template and configure your API keys:

```env
# News API (https://newsapi.org/)
NEWSAPI_KEY=your_newsapi_key_here

# Reddit API (https://www.reddit.com/prefs/apps)
REDDIT_CLIENT_ID=your_reddit_client_id_here
REDDIT_CLIENT_SECRET=your_reddit_client_secret_here
REDDIT_USER_AGENT=TechAnxietyDashboard/1.0

# FRED API (https://fred.stlouisfed.org/docs/api/api_key.html)
FRED_API_KEY=your_fred_api_key_here

# Optional Settings (with defaults)
CACHE_EXPIRY_HOURS=24              # How long to cache API responses
MAX_RECORDS_PER_SOURCE=10000       # Maximum records per data source
ANOMALY_THRESHOLD=2.0              # Z-score threshold for anomaly detection
LOG_LEVEL=INFO                     # Logging level (DEBUG, INFO, WARNING, ERROR)
ENABLE_ML_MODELS=true              # Enable/disable ML processing
STREAMLIT_SERVER_PORT=8501         # Web server port
STREAMLIT_SERVER_ADDRESS=localhost # Web server address
```

### Detailed API Key Setup

#### 1. NewsAPI Configuration

**Purpose**: Collect news articles about technology, AI, and layoffs.

**Setup Steps**:
1. Visit [newsapi.org](https://newsapi.org/) and click "Get API Key"
2. Create a free account (1,000 requests/day) or paid plan (100,000+/day)
3. Copy your API key from the dashboard
4. Add to `.env` file: `NEWSAPI_KEY=your_actual_key_here`

**Rate Limits**:
- Free: 1,000 requests/day, 30-day article history
- Paid: 100,000+ requests/day, unlimited history

**Testing**:
```bash
# Test NewsAPI connection
curl "https://newsapi.org/v2/everything?q=artificial+intelligence&apiKey=YOUR_KEY"
```

#### 2. Reddit API Configuration

**Purpose**: Collect social media discussions from technology-related subreddits.

**Setup Steps**:
1. Visit [reddit.com/prefs/apps](https://www.reddit.com/prefs/apps)
2. Click "Create App" or "Create Another App"
3. Fill in the form:
   - **Name**: Tech Anxiety Dashboard
   - **App type**: Script
   - **Description**: Data collection for tech anxiety research
   - **About URL**: (leave blank)
   - **Redirect URI**: http://localhost:8080
4. Copy the client ID (under app name) and secret
5. Add to `.env` file:
   ```env
   REDDIT_CLIENT_ID=your_client_id_here
   REDDIT_CLIENT_SECRET=your_client_secret_here
   REDDIT_USER_AGENT=TechAnxietyDashboard/1.0
   ```

**Rate Limits**:
- 60 requests per minute per OAuth client
- 600 requests per 10 minutes per OAuth client

**Testing**:
```python
# Test Reddit API connection
import praw
reddit = praw.Reddit(
    client_id="YOUR_CLIENT_ID",
    client_secret="YOUR_CLIENT_SECRET", 
    user_agent="TechAnxietyDashboard/1.0"
)
print(reddit.read_only)  # Should print True
```

#### 3. FRED API Configuration

**Purpose**: Collect economic indicators (unemployment, consumer confidence, etc.).

**Setup Steps**:
1. Visit [fred.stlouisfed.org](https://fred.stlouisfed.org/docs/api/api_key.html)
2. Click "Request API Key"
3. Fill out the application form (usually approved instantly)
4. Copy your API key from the confirmation email
5. Add to `.env` file: `FRED_API_KEY=your_fred_key_here`

**Rate Limits**:
- 120 requests per 60 seconds
- No daily limit

**Testing**:
```bash
# Test FRED API connection
curl "https://api.stlouisfed.org/fred/series/observations?series_id=UNRATE&api_key=YOUR_KEY&file_type=json"
```

#### 4. Google Trends (No API Key Required)

**Purpose**: Collect search volume data for technology anxiety keywords.

**Setup**: No configuration required - uses public Google Trends data via pytrends library.

**Rate Limits**: Built-in throttling (approximately 1 request per second)

### Configuration Validation

**Automatic Validation**:
The application automatically validates your configuration on startup:

```bash
# Check configuration status
python -c "from src.config import validate_config; validate_config()"
```

**Manual Validation**:
```bash
# Test all API connections
python -c "
from src.etl.news_etl import NewsETL
from src.etl.social_media_etl import SocialMediaETL  
from src.etl.economic_etl import EconomicETL

# Test each API
news_etl = NewsETL()
print('NewsAPI:', news_etl.test_connection())

social_etl = SocialMediaETL()
print('Reddit API:', social_etl.test_connection())

econ_etl = EconomicETL()
print('FRED API:', econ_etl.test_connection())
"
```

### Fallback Data System

**Automatic Fallback**: If API keys are missing or invalid, the system automatically uses realistic sample data.

**Sample Data Sources**:
- `data/sample/news_sample.csv` - Synthetic news articles
- `data/sample/social_sample.csv` - Synthetic social media posts  
- `data/sample/layoffs_sample.csv` - Historical layoff data
- `data/sample/economic_sample.csv` - Economic indicator data
- `data/sample/trends_sample.csv` - Search trend data

**Regenerate Sample Data**:
```bash
# Generate fresh sample data
python -c "from src.utils.fallback_data import generate_all_sample_data; generate_all_sample_data()"
```

**Note**: The application is fully functional with sample data - all features work identically whether using real APIs or fallback data.

## 📁 Project Structure

```
tech-anxiety-dashboard/
├── src/                          # Source code
│   ├── etl/                      # Data extraction and processing
│   │   ├── google_trends_etl.py  # Google Trends data collection
│   │   ├── news_etl.py           # News API integration
│   │   ├── social_media_etl.py   # Reddit data collection
│   │   ├── layoffs_etl.py        # Layoffs data processing
│   │   └── economic_etl.py       # FRED economic indicators
│   ├── ml/                       # Machine learning components
│   │   ├── sentiment_analyzer.py # Text sentiment analysis
│   │   └── topic_modeler.py      # Topic clustering
│   ├── app/                      # Application logic
│   │   ├── tai_calculator.py     # Tech Anxiety Index calculation
│   │   ├── anomaly_detector.py   # Anomaly detection system
│   │   ├── forecast_engine.py    # Forecasting models
│   │   ├── export_engine.py      # Data export functionality
│   │   ├── data_loader.py        # Data loading and caching
│   │   └── ui_components.py      # Reusable UI components
│   ├── models/                   # Data models and schemas
│   │   ├── schemas.py            # Pydantic data models
│   │   └── schema_migration.py   # Schema versioning
│   ├── utils/                    # Utilities
│   │   ├── logging.py            # Logging configuration
│   │   ├── fallback_data.py      # Sample data generation
│   │   └── fallback_data_simple.py
│   └── config.py                 # Configuration management
├── pages/                        # Streamlit pages
│   ├── homepage.py               # Main dashboard
│   ├── explore.py                # Time series explorer
│   ├── events.py                 # Event timeline
│   ├── correlations.py           # Correlation analysis
│   ├── explainability.py         # Index explanation
│   ├── alerts.py                 # Anomaly alerts
│   ├── forecasting.py            # Prediction interface
│   └── export.py                 # Export functionality
├── data/                         # Data storage
│   ├── sample/                   # Fallback CSV data
│   └── cache/                    # Cached API responses
├── tests/                        # Test suite
│   ├── test_*_properties.py      # Property-based tests
│   ├── test_schemas.py           # Schema validation tests
│   └── test_api_fallback.py      # Fallback system tests
├── docs/                         # Documentation
├── logs/                         # Application logs
├── exports/                      # Generated exports
├── notebooks/                    # Data exploration
├── main.py                       # Application entry point
├── streamlit_app.py              # Streamlit configuration
├── requirements.txt              # Python dependencies
├── requirements-prod.txt         # Production dependencies
├── Dockerfile                    # Docker configuration
├── docker-compose.yml            # Docker Compose setup
├── Makefile                      # Build automation
└── deploy.sh / deploy.bat        # Deployment scripts
```

## 🧪 Testing

### Running Tests

```bash
# Run all tests
pytest tests/ -v

# Run property-based tests only
pytest tests/test_*_properties.py -v

# Run with coverage
pytest tests/ -v --cov=src --cov-report=html

# Run specific test file
pytest tests/test_tai_properties.py -v
```

### Test Categories

- **Property-Based Tests**: 37 correctness properties using Hypothesis
- **Unit Tests**: Component-specific functionality tests
- **Integration Tests**: End-to-end workflow validation
- **Schema Tests**: Data validation and migration tests

## 🚀 Deployment

### Production Deployment

1. **Docker (Recommended)**:
   ```bash
   # Production deployment
   make deploy-prod
   
   # Or manually
   docker-compose -f docker-compose.yml up -d
   ```

2. **Cloud Platforms**:
   - **Heroku**: Use `Dockerfile` with web process
   - **AWS ECS**: Deploy with provided Docker configuration
   - **Google Cloud Run**: Use containerized deployment
   - **Azure Container Instances**: Deploy with Docker Compose

3. **Server Deployment**:
   ```bash
   # Install production dependencies
   pip install -r requirements-prod.txt
   
   # Run with production settings
   streamlit run main.py --server.port 8501 --server.address 0.0.0.0
   ```

### Environment-Specific Configuration

- **Development**: Use `requirements.txt` with all dependencies
- **Production**: Use `requirements-prod.txt` for minimal footprint
- **Testing**: Additional test dependencies in `requirements.txt`

## 🔍 Usage Guide

### 1. Homepage Dashboard
- View current Tech Anxiety Index value
- Explore key drivers with pie chart visualization
- See spike annotations with primary causes
- Monitor data freshness indicators

### 2. Time Series Explorer
- Analyze TAI and component trends over time
- Use synchronized zoom and brush controls
- Click spikes to see contributing factors
- Apply date range filters

### 3. Event Timeline
- Browse major tech events chronologically
- Filter by event categories (AI, layoffs, policy)
- View detailed event information
- Identify correlations with TAI spikes

### 4. Correlation Analysis
- Examine relationships between metrics
- Adjust correlation thresholds
- View statistical significance
- Export correlation matrices

### 5. Explainability Panel
- Understand TAI calculation methodology
- Adjust component weights interactively
- View confidence intervals
- Access documentation and sources

### 6. Anomaly Alerts
- Monitor recent anomaly detections
- Configure detection thresholds
- View contextual information
- Access historical anomaly logs

### 7. Forecasting
- Generate 7-14 day predictions
- View confidence intervals
- Assess model performance
- Export forecast data

### 8. Data Export
- Export time series data as CSV
- Generate PNG chart snapshots
- Include metadata and sources
- Download with descriptive filenames

## 🛠️ Development

### Setting Up Development Environment

```bash
# Clone repository
git clone <repository-url>
cd tech-anxiety-dashboard

# Setup development environment
make setup-dev

# Run in development mode
make dev-run

# Run tests
make test
```

### Code Quality

```bash
# Format code
black src/ tests/

# Lint code
flake8 src/ tests/

# Type checking
mypy src/
```

### Adding New Data Sources

1. Create ETL module in `src/etl/`
2. Implement standardized interface
3. Add fallback data in `data/sample/`
4. Update schema in `src/models/schemas.py`
5. Add tests in `tests/`

## 📈 Performance

### System Requirements

- **Minimum**: 4GB RAM, 2 CPU cores, 10GB storage
- **Recommended**: 8GB RAM, 4 CPU cores, 20GB storage
- **Production**: 16GB RAM, 8 CPU cores, 50GB storage

### Optimization

- Data caching reduces API calls by 80%
- Incremental processing for large datasets
- Lazy loading for ML models
- Efficient memory management for time series

## 🔒 Security

### Data Privacy
- No personal data collection
- API keys stored in environment variables
- Local data processing only
- Optional data anonymization

### Production Security
- Non-root Docker user
- Environment variable validation
- Input sanitization
- Rate limiting for APIs

## 🐛 Troubleshooting

### Common Issues

1. **Application won't start**:
   - Check Python version (3.8+ required)
   - Verify all dependencies installed
   - Check port 8501 availability

2. **API errors**:
   - Verify API keys in `.env` file
   - Check API rate limits
   - Application will fallback to sample data

3. **Memory issues**:
   - Reduce `MAX_RECORDS_PER_SOURCE` in config
   - Increase Docker memory allocation
   - Clear cache directory

4. **Slow performance**:
   - Check internet connection for API calls
   - Clear old cache files
   - Reduce forecast periods

### Getting Help

- Check logs in `logs/` directory
- Review error messages in terminal
- Verify configuration in `.env` file
- Test with sample data first

## 📚 Documentation

- [Architecture Guide](docs/architecture.md) - System design and data flow
- [API Documentation](docs/api.md) - External API integration details
- [Configuration Guide](docs/configuration.md) - Advanced configuration options
- [Demo Guide](demo.md) - Screenshots and usage examples

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

### Development Guidelines

- Follow PEP 8 style guidelines
- Add tests for new functionality
- Update documentation for changes
- Ensure all tests pass before submitting

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Data Sources**: Google Trends, NewsAPI, Reddit, layoffs.fyi, FRED
- **ML Models**: HuggingFace Transformers, BERTopic, Prophet
- **Framework**: Streamlit, Plotly, Pandas
- **Testing**: Pytest, Hypothesis

## 📞 Support

For questions, issues, or contributions:
- Open an issue on GitHub
- Check existing documentation
- Review troubleshooting guide
- Test with sample data first