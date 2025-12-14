# Tech Anxiety Dashboard - Demo Guide

## Overview

This demo guide provides a comprehensive walkthrough of the Tech Anxiety Dashboard features with sample screenshots and usage examples. The dashboard measures and visualizes public stress and anxiety related to technology adoption through an interactive web interface.

## Getting Started

### Initial Setup

1. **Launch the Application**
   ```bash
   # Using Docker (recommended)
   ./deploy.sh
   
   # Or locally
   ./run.sh
   ```

2. **Access the Dashboard**
   - Open your browser to `http://localhost:8501`
   - The application loads with sample data if no API keys are configured
   - All features are fully functional with synthetic data

### Navigation

The dashboard uses a sidebar navigation with the following pages:
- 🏠 **Homepage** - Main dashboard with current TAI value
- 📊 **Explore** - Time series analysis and data exploration
- 📅 **Events** - Timeline of major technology events
- 🔗 **Correlations** - Correlation matrix between metrics
- 🔍 **Explainability** - TAI calculation methodology
- 🚨 **Alerts** - Anomaly detection and alerts
- 📈 **Forecasting** - Predictive analytics
- 📤 **Export** - Data and chart export functionality

## Feature Walkthrough

### 1. Homepage Dashboard

**Purpose**: Provides an at-a-glance view of current technology anxiety levels.

**Key Features**:
- **Current TAI Value**: Large, prominent display of the Tech Anxiety Index (0-100 scale)
- **Key Drivers Pie Chart**: Visual breakdown of components contributing to the current index
- **Spike Annotations**: Automatic identification and explanation of recent spikes
- **Data Freshness**: Timestamps showing when data was last updated
- **Quick Stats**: Summary metrics for each data source

**Sample Usage**:
```
Current Tech Anxiety Index: 67.3
Last Updated: 2024-12-14 10:30 AM

Key Drivers:
- News Sentiment: 35% (negative coverage of AI layoffs)
- Social Media: 28% (increased discussion of job displacement)
- Layoff Activity: 22% (major tech company announcements)
- Economic Indicators: 10% (tech stock volatility)
- Search Trends: 5% (AI-related search spikes)

Recent Spike: December 12, 2024
Primary Cause: Major AI company announced 15% workforce reduction
```

**Interactive Elements**:
- Click on pie chart segments to drill down into specific components
- Hover over the TAI value to see confidence intervals
- Use the refresh button to update with latest data

### 2. Explore Page - Time Series Analysis

**Purpose**: Deep dive into historical trends and patterns across all metrics.

**Key Features**:
- **Synchronized Charts**: Multiple time series plots that zoom and pan together
- **Interactive Timeline**: Brush and zoom controls for detailed analysis
- **Spike Investigation**: Click on spikes to see contributing factors
- **Component Breakdown**: Individual charts for each TAI component
- **Date Range Selection**: Flexible time period filtering

**Sample Analysis Workflow**:

1. **Overview Analysis**:
   - Load the page to see all metrics over the past year
   - Identify major spikes and trends in the TAI line chart
   - Notice correlation patterns between different components

2. **Spike Investigation**:
   - Click on a major spike (e.g., March 2024 spike reaching TAI 85)
   - Modal popup shows:
     ```
     Spike Details - March 15, 2024
     TAI Value: 85.2 (+23.4 from previous day)
     
     Contributing Factors:
     - News: "OpenAI announces GPT-5 with human-level reasoning"
     - Social: 340% increase in job security discussions
     - Layoffs: 3 major companies announced AI-driven restructuring
     - Economic: Tech stock index dropped 8.2%
     ```

3. **Correlation Analysis**:
   - Zoom into specific time periods using brush selection
   - Observe how news sentiment leads social media sentiment by 1-2 days
   - Notice layoff announcements correlate with economic indicator changes

**Interactive Controls**:
- **Zoom**: Click and drag to select time ranges
- **Pan**: Shift+click and drag to move along timeline
- **Reset**: Double-click to return to full view
- **Sync Toggle**: Enable/disable chart synchronization

### 3. Events Timeline

**Purpose**: Chronological view of major technology events and their impact on anxiety levels.

**Key Features**:
- **Event Categories**: AI releases, layoffs, policy changes, economic events
- **Impact Correlation**: Visual indicators showing events that correlate with TAI spikes
- **Detailed Information**: Rich context for each event
- **Filtering**: Toggle event types on/off
- **Search**: Find specific events or companies

**Sample Event Entries**:

```
🤖 AI Release - November 30, 2023
ChatGPT-4 Turbo Launch
Impact: TAI +12.3 points over 3 days
Details: OpenAI released ChatGPT-4 Turbo with enhanced capabilities,
leading to widespread discussion about AI replacing knowledge workers.
Correlation: High (0.87) with social media anxiety metrics

💼 Layoffs - January 15, 2024  
Amazon Announces 18,000 Job Cuts
Impact: TAI +8.7 points same day
Details: Largest tech layoff announcement in company history,
citing "economic uncertainty and over-hiring during pandemic."
Correlation: Very High (0.94) with layoff intensity score

📜 Policy - June 8, 2024
EU AI Act Implementation
Impact: TAI +5.2 points over 1 week
Details: European Union begins enforcing comprehensive AI regulations,
creating uncertainty for tech companies operating in Europe.
Correlation: Moderate (0.62) with news sentiment
```

**Interactive Features**:
- **Event Filtering**: Toggle checkboxes to show/hide event categories
- **Timeline Navigation**: Scroll or use date picker to navigate
- **Event Details**: Click events for expanded information
- **Impact Visualization**: Color-coded correlation strength indicators

### 4. Correlation Analysis

**Purpose**: Understand relationships between different metrics and identify leading indicators.

**Key Features**:
- **Dynamic Correlation Matrix**: Real-time correlation calculations
- **Color Coding**: Visual representation of correlation strength and direction
- **Statistical Significance**: P-values and confidence intervals
- **Threshold Filtering**: Adjust minimum correlation thresholds
- **Hover Details**: Detailed statistics on mouse hover

**Sample Correlation Matrix**:

```
                    TAI   News  Social Layoffs Economic Trends
TAI                1.00   0.78   0.82   0.71    0.45    0.33
News Sentiment     0.78   1.00   0.65   0.52    0.38    0.41
Social Sentiment   0.82   0.65   1.00   0.58    0.29    0.47
Layoff Intensity   0.71   0.52   0.58   1.00    0.61    0.22
Economic Stress    0.45   0.38   0.29   0.61    1.00    0.18
Search Trends      0.33   0.41   0.47   0.22    0.18    1.00

Key Insights:
- Social sentiment has strongest correlation with TAI (0.82)
- News sentiment leads social sentiment by 1-2 days
- Economic indicators correlate most with layoff activity
- Search trends are weakly correlated with other metrics
```

**Interactive Analysis**:
- **Threshold Slider**: Adjust to highlight only strong correlations (>0.5)
- **Time Period**: Select different time windows for correlation analysis
- **Hover Information**: 
  ```
  News ↔ Social Sentiment
  Correlation: 0.65
  P-value: < 0.001 (highly significant)
  Confidence Interval: [0.58, 0.71]
  Sample Size: 365 days
  ```

### 5. Explainability Panel

**Purpose**: Transparent view of TAI calculation methodology with interactive weight adjustment.

**Key Features**:
- **Formula Display**: Complete mathematical formula with current weights
- **Interactive Weights**: Sliders to adjust component importance
- **Real-time Recalculation**: Immediate TAI updates as weights change
- **Confidence Intervals**: Uncertainty measures for the index
- **Documentation**: Detailed methodology and data source information

**TAI Calculation Display**:

```
Tech Anxiety Index Calculation

Formula:
TAI = Σ(weight_i × normalized_component_i) × 100

Current Weights:
┌─────────────────────┬────────┬─────────────────────────────────┐
│ Component           │ Weight │ Slider                          │
├─────────────────────┼────────┼─────────────────────────────────┤
│ News Sentiment      │  0.25  │ ████████████▌                   │
│ Social Sentiment    │  0.30  │ ███████████████                 │
│ Layoff Intensity    │  0.20  │ ██████████                      │
│ Economic Stress     │  0.15  │ ███████▌                        │
│ Search Trends       │  0.10  │ █████                           │
└─────────────────────┴────────┴─────────────────────────────────┘

Current TAI: 67.3 ± 4.2 (95% confidence interval: 63.1 - 71.5)

Normalization Method:
Each component is normalized using rolling z-score:
normalized_value = (current_value - rolling_mean_30d) / rolling_std_30d

Data Sources:
- News: NewsAPI, GDELT (sentiment via RoBERTa model)
- Social: Reddit API (r/technology, r/artificial, etc.)
- Layoffs: layoffs.fyi, company announcements
- Economic: FRED API (unemployment, consumer confidence)
- Trends: Google Trends API (AI, automation keywords)
```

**Interactive Weight Adjustment**:
- Move sliders to adjust component weights (must sum to 1.0)
- See immediate TAI recalculation and visualization updates
- Compare different weighting schemes for sensitivity analysis
- Save custom weight configurations for different use cases

### 6. Alerts and Anomaly Detection

**Purpose**: Monitor unusual patterns and receive notifications about significant changes.

**Key Features**:
- **Recent Anomalies**: List of latest 6 detected anomalies
- **Severity Levels**: Color-coded importance (Low, Medium, High, Critical)
- **Contextual Information**: Potential causes and contributing factors
- **Threshold Configuration**: Adjustable sensitivity settings
- **Historical Log**: Complete anomaly history with search and filtering

**Sample Anomaly Alerts**:

```
🔴 CRITICAL ANOMALY - December 12, 2024, 2:30 PM
TAI Spike: 67.3 → 84.1 (+16.8 points in 4 hours)
Z-Score: 3.2 (threshold: 2.0)
Duration: 6 hours and ongoing

Potential Causes:
- Major AI company announced 15% workforce reduction (2:00 PM)
- Viral social media thread about AI job displacement (+2,400 comments)
- Tech stock index dropped 5.8% in after-hours trading
- Google Trends: "AI layoffs" searches increased 340%

🟡 MEDIUM ANOMALY - December 10, 2024, 9:15 AM  
TAI Drop: 72.1 → 58.4 (-13.7 points in 2 hours)
Z-Score: -2.4
Duration: 3 hours

Potential Causes:
- Positive earnings report from major tech company
- Government announcement of AI research funding
- Decreased negative sentiment in tech forums

🟢 LOW ANOMALY - December 8, 2024, 4:45 PM
TAI Fluctuation: Normal range exceeded by 1.2 standard deviations
Z-Score: 2.1
Duration: 45 minutes
```

**Configuration Options**:
- **Sensitivity Threshold**: 1.5 (very sensitive) to 3.0 (only major anomalies)
- **Minimum Duration**: 15 minutes to 4 hours
- **Component Filters**: Enable/disable anomaly detection for specific components
- **Notification Settings**: Email alerts, webhook integrations

### 7. Forecasting

**Purpose**: Predictive analytics for anticipating future anxiety trends.

**Key Features**:
- **7-14 Day Predictions**: Short-term forecasting with confidence intervals
- **Model Performance**: Accuracy metrics and validation results
- **Scenario Analysis**: What-if predictions with different assumptions
- **Trend Decomposition**: Seasonal patterns and underlying trends

**Sample Forecast Display**:

```
Tech Anxiety Index Forecast
Prediction Period: December 15-28, 2024

┌────────────┬─────────┬─────────────────────────────────┬─────────────┐
│ Date       │ TAI     │ Confidence Interval (95%)       │ Trend       │
├────────────┼─────────┼─────────────────────────────────┼─────────────┤
│ Dec 15     │  65.2   │ [61.8, 68.6]                   │ ↓ Declining │
│ Dec 16     │  63.7   │ [59.9, 67.5]                   │ ↓ Declining │
│ Dec 17     │  62.1   │ [57.8, 66.4]                   │ ↓ Declining │
│ Dec 18     │  61.8   │ [57.2, 66.4]                   │ → Stable    │
│ Dec 19     │  62.3   │ [57.4, 67.2]                   │ ↑ Rising    │
│ Dec 20     │  63.9   │ [58.7, 69.1]                   │ ↑ Rising    │
│ Dec 21     │  65.4   │ [59.8, 71.0]                   │ ↑ Rising    │
└────────────┴─────────┴─────────────────────────────────┴─────────────┘

Model Performance (Last 30 Days):
- Mean Absolute Error: 3.2 points
- Root Mean Square Error: 4.7 points  
- Accuracy within ±5 points: 78%
- Accuracy within ±10 points: 94%

Key Forecast Insights:
- Gradual decline expected through mid-December
- Potential uptick before holidays due to seasonal patterns
- High uncertainty around December 20-21 (holiday effect)
- No major anomalies predicted in forecast period
```

**Interactive Features**:
- **Forecast Horizon**: Adjust prediction period (7, 10, or 14 days)
- **Confidence Levels**: Toggle 68%, 95%, and 99% confidence intervals
- **Component Forecasts**: Individual predictions for each TAI component
- **Scenario Planning**: Adjust assumptions for different economic conditions

### 8. Export Functionality

**Purpose**: Generate downloadable data and visualizations for external use.

**Key Features**:
- **CSV Data Export**: Time series data with metadata
- **PNG Chart Export**: High-resolution visualization snapshots
- **Batch Export**: Multiple charts and datasets simultaneously
- **Custom Time Ranges**: Flexible date selection for exports
- **Metadata Inclusion**: Data sources, calculation methods, timestamps

**Export Options**:

1. **CSV Data Export**:
   ```
   File: tech_anxiety_data_2024-01-01_to_2024-12-14.csv
   
   Columns:
   - date: YYYY-MM-DD format
   - tai_value: Tech Anxiety Index (0-100)
   - tai_lower_ci: Lower confidence interval
   - tai_upper_ci: Upper confidence interval
   - news_sentiment: News sentiment component (-1 to 1)
   - social_sentiment: Social media sentiment (-1 to 1)
   - layoff_intensity: Layoff activity score (0-1)
   - economic_stress: Economic stress indicator (0-1)
   - search_trends: Google Trends score (0-100)
   - data_source: 'api' or 'fallback'
   - calculation_timestamp: When TAI was calculated
   
   Metadata (header comments):
   # Tech Anxiety Dashboard Export
   # Generated: 2024-12-14 15:30:00 UTC
   # Data Sources: NewsAPI, Reddit, FRED, Google Trends
   # Calculation Method: Weighted z-score normalization
   # Component Weights: News(0.25), Social(0.30), Layoffs(0.20), Economic(0.15), Trends(0.10)
   ```

2. **PNG Chart Export**:
   - **Homepage Dashboard**: Complete dashboard snapshot (1920x1080)
   - **Time Series Charts**: Individual or combined plots (1600x900)
   - **Correlation Matrix**: Heatmap visualization (1200x1200)
   - **Event Timeline**: Chronological event display (1800x600)
   - **Custom Charts**: User-selected visualizations

**Export Workflow**:
1. Select export type (CSV, PNG, or both)
2. Choose date range using calendar picker
3. Select specific components or charts
4. Configure export options (resolution, format)
5. Click "Generate Export" button
6. Download files with descriptive names

**Sample Export Filenames**:
```
tai_dashboard_2024-12-14_15-30.png
tai_timeseries_2024-01-01_to_2024-12-14.csv
correlation_matrix_2024-Q4.png
anomaly_alerts_2024-12.csv
forecast_2024-12-15_to_2024-12-28.csv
```

## Advanced Usage Scenarios

### Research Use Case: Academic Study

**Scenario**: Researcher studying the impact of AI announcements on public anxiety.

**Detailed Workflow**:

1. **Initial Data Assessment**:
   - Navigate to Homepage to assess current TAI baseline (e.g., TAI = 58.3)
   - Check data freshness indicators (last updated: 2 hours ago)
   - Review key drivers pie chart to understand current composition

2. **Historical Data Collection**:
   - Go to Export page
   - Select date range: January 1, 2022 to December 14, 2024
   - Choose "All Components" for comprehensive dataset
   - Export as CSV with metadata inclusion enabled
   - Download file: `tai_complete_2022-2024_research.csv` (2.3MB)

3. **Event Timeline Analysis**:
   - Navigate to Events page
   - Filter for "AI Releases" category only
   - Identify major announcements:
     - ChatGPT launch (Nov 30, 2022): TAI spike +15.2 points
     - GPT-4 release (Mar 14, 2023): TAI spike +18.7 points  
     - Claude 2 launch (Jul 11, 2023): TAI spike +8.3 points
     - Gemini announcement (Dec 6, 2023): TAI spike +12.1 points

4. **Impact Measurement**:
   - Use Explore page with synchronized charts
   - Zoom into each announcement date ±7 days
   - Measure pre/post announcement TAI changes
   - Document spike duration and recovery patterns
   - Export individual event charts as PNG for publication

5. **Correlation Analysis**:
   - Navigate to Correlations page
   - Analyze relationships during AI announcement periods
   - Key findings:
     - News sentiment leads social sentiment by 1.2 days (r=0.73)
     - Social sentiment correlates strongest with TAI (r=0.84)
     - Economic indicators show delayed response (3-5 days)

6. **Statistical Validation**:
   - Export correlation matrices for each event period
   - Use Forecasting page to validate predictive accuracy
   - Document model performance metrics for methodology section

**Research Outputs**:
- 15 high-resolution charts for publication
- Complete dataset with 1,095 daily observations
- Statistical correlation matrices for 4 major events
- Methodology documentation from Explainability panel

### Business Use Case: Tech Company PR Strategy

**Scenario**: PR team at major tech company planning AI product announcement timing to minimize public anxiety impact.

**Detailed Workflow**:

1. **Current Baseline Assessment**:
   - Homepage Dashboard Analysis:
     - Current TAI: 72.1 (High Anxiety - unfavorable for announcements)
     - Key drivers: Layoffs (35%), News sentiment (28%), Social media (22%)
     - Recent spike: December 10 (+14.2 points from competitor layoffs)
   - Recommendation: Delay announcement until TAI drops below 60

2. **Historical Impact Analysis**:
   - Events Timeline Research:
     - Similar AI announcements in past 2 years
     - Average TAI impact: +8.5 points for major AI releases
     - Recovery time: 5-7 days to return to baseline
     - Worst case: GPT-4 announcement (+18.7 points, 12-day recovery)
     - Best case: Smaller model updates (+2.3 points, 2-day recovery)

3. **Optimal Timing Identification**:
   - Forecasting Analysis:
     - 14-day forecast shows TAI declining to 58.2 by December 20
     - Confidence interval: [54.1, 62.3] - acceptable range
     - Holiday period (Dec 22-Jan 2): Reduced media attention
     - Recommendation: Announce December 20-21 for minimal impact

4. **Pre-Announcement Monitoring**:
   - Alerts Configuration:
     - Set anomaly threshold to 1.5 (more sensitive)
     - Monitor for unexpected TAI spikes 48 hours before announcement
     - Track competitor activities that might affect baseline
   - Contingency Planning:
     - If TAI exceeds 65 within 24 hours: Delay announcement
     - If major negative event occurs: Reassess timing

5. **Announcement Day Execution**:
   - Real-time Monitoring Dashboard:
     - Hour 0 (9 AM): TAI baseline 57.8 - proceed with announcement
     - Hour 2 (11 AM): TAI 59.1 (+1.3) - normal initial response
     - Hour 6 (3 PM): TAI 62.4 (+4.6) - within expected range
     - Hour 12 (9 PM): TAI 64.2 (+6.4) - peak response, monitoring continues

6. **Post-Announcement Analysis**:
   - Impact Assessment (7 days post):
     - Peak TAI: 66.8 (+9.0 from baseline) - better than average
     - Recovery time: 4 days to return below 60 - faster than expected
     - Component analysis: News sentiment recovered first, social media lagged
   - Success Metrics:
     - 23% lower impact than historical average for similar announcements
     - 40% faster recovery time due to optimal timing
     - Positive ROI: Reduced negative coverage by estimated $2.3M value

**Strategic Insights Gained**:
- Holiday periods reduce announcement impact by ~30%
- Pre-existing high anxiety amplifies new announcement effects
- Social media sentiment takes 2-3x longer to recover than news sentiment
- Economic stress indicators are leading predictors of announcement impact

**Actionable Recommendations**:
- Establish TAI monitoring as standard pre-announcement protocol
- Create decision matrix: TAI < 55 (proceed), 55-65 (caution), >65 (delay)
- Develop messaging strategies tailored to current anxiety drivers
- Build 2-week buffer into announcement schedules for timing flexibility

### Policy Use Case: Government Technology Regulation

**Scenario**: EU policy maker assessing optimal timing for comprehensive AI regulation announcement to maximize public support while minimizing economic disruption.

**Comprehensive Policy Analysis Workflow**:

1. **Public Sentiment Landscape Analysis**:
   - Current State Assessment (Homepage):
     - TAI: 69.4 (High) - Public anxiety favorable for regulation
     - Social sentiment: -0.42 (negative) - Strong support for intervention
     - News coverage: 67% negative on AI job displacement
     - Search trends: "AI regulation" up 240% in past month
   - Interpretation: High anxiety creates political opportunity for regulation

2. **Economic Context Integration**:
   - Correlation Analysis Findings:
     - TAI correlates 0.61 with unemployment rate (3-month lag)
     - Consumer confidence inversely correlates -0.58 with TAI
     - Tech stock volatility correlates 0.43 with TAI (same-day)
   - Current Economic Indicators:
     - EU unemployment: 6.2% (stable)
     - Consumer confidence: 89.3 (below average)
     - Tech sector: -12% YTD performance
   - Policy Implication: Economic conditions support regulatory intervention

3. **Historical Regulatory Impact Analysis**:
   - Past Regulation Events (Events Timeline):
     - GDPR announcement (2016): TAI decreased -8.2 points (positive reception)
     - Digital Services Act (2020): TAI decreased -5.7 points
     - AI Act preliminary (2021): TAI decreased -12.1 points (strong support)
   - Pattern Recognition:
     - Comprehensive regulations reduce anxiety more than piecemeal approaches
     - Clear implementation timelines improve public confidence
     - Industry consultation periods maintain business confidence

4. **Stakeholder Impact Modeling**:
   - Explainability Panel Analysis:
     - Current TAI composition: Social media (32%), News (28%), Layoffs (25%)
     - Weight sensitivity analysis: Social media weight +0.1 → TAI +3.2 points
     - Component interactions: News sentiment leads social by 1.8 days
   - Stakeholder Mapping:
     - Public (high anxiety): Strongly supports regulation
     - Industry (moderate anxiety): Prefers clear guidelines over uncertainty
     - Investors (high volatility): Wants regulatory certainty

5. **Optimal Timing Strategy**:
   - Forecasting Analysis (14-day horizon):
     - TAI projected to remain 65-75 range (sustained high anxiety)
     - No major competing events scheduled
     - Economic indicators stable through forecast period
   - Strategic Timing Recommendation:
     - Announce regulation framework: January 15 (post-holiday attention)
     - Implementation timeline: 18-month phased approach
     - Industry consultation: 6-month period to maintain business confidence

6. **Communication Strategy Development**:
   - Message Framing Based on Current Drivers:
     - Primary message: "Protecting workers while enabling innovation"
     - Address layoff concerns: "Regulation creates new job categories"
     - Economic messaging: "Regulatory certainty attracts investment"
   - Channel Strategy:
     - Social media: Address job displacement fears directly
     - News media: Emphasize economic benefits and innovation protection
     - Industry: Focus on level playing field and competitive advantages

7. **Implementation Monitoring Plan**:
   - Real-time Impact Tracking:
     - TAI monitoring during announcement week
     - Component-level analysis to identify messaging effectiveness
     - Anomaly detection for unexpected negative reactions
   - Success Metrics:
     - Target: TAI reduction of 8-12 points within 30 days
     - Social sentiment improvement to -0.2 or better
     - Tech stock stability (volatility <20%)
     - Public approval rating >60% for regulation

**Policy Outcomes Achieved**:

*Week 1 Post-Announcement*:
- TAI decreased from 69.4 to 61.2 (-8.2 points) - within target range
- Social sentiment improved from -0.42 to -0.28
- News coverage shifted 45% positive (from 33% negative majority)
- Tech stocks stabilized with +2.3% recovery

*Month 1 Results*:
- Sustained TAI reduction to 58.7 (-10.7 from baseline)
- Public approval for AI regulation: 67% (exceeded target)
- Industry compliance planning: 89% of major companies engaged
- Economic impact: Minimal disruption, some sectors showed growth

**Strategic Lessons Learned**:
- High public anxiety creates political mandate for comprehensive regulation
- Clear implementation timelines reduce both public and industry anxiety
- Proactive communication addressing specific anxiety drivers improves outcomes
- Economic stability during announcement period crucial for success
- Social media sentiment recovery lags news sentiment by 5-7 days

**Replicable Framework for Future Policy Decisions**:
1. Monitor TAI for 4+ weeks to establish baseline and trends
2. Analyze component drivers to understand public concerns
3. Use correlation analysis to assess economic timing
4. Review historical precedents for similar policy interventions
5. Develop targeted messaging for each anxiety component
6. Set quantitative success metrics before announcement
7. Implement real-time monitoring during policy rollout

## Troubleshooting Common Issues

### Data Loading Problems

**Issue**: "No data available" message on dashboard
**Solution**: 
1. Check internet connection for API access
2. Verify API keys in `.env` file
3. Restart application to reload sample data
4. Check logs for specific error messages

### Performance Issues

**Issue**: Slow chart loading or unresponsive interface
**Solution**:
1. Reduce date range for analysis
2. Clear browser cache and refresh
3. Check system memory usage
4. Restart application if memory usage is high

### Export Failures

**Issue**: Export generation fails or produces empty files
**Solution**:
1. Ensure sufficient disk space for exports
2. Check date range validity (not future dates)
3. Verify data availability for selected time period
4. Try smaller date ranges for large exports

## Tips for Effective Usage

### Dashboard Navigation
- Use keyboard shortcuts: `Ctrl+R` to refresh, `F11` for fullscreen
- Bookmark specific pages with URL parameters for quick access
- Use browser zoom (Ctrl+/Ctrl-) for better visibility on different screens

### Data Analysis
- Start with broad time ranges, then zoom into specific periods
- Use correlation analysis to identify relationships before detailed investigation
- Cross-reference anomalies with external events for validation
- Export data regularly for offline analysis and backup

### Performance Optimization
- Close unused browser tabs to free memory
- Use smaller date ranges for faster processing
- Clear application cache periodically
- Monitor system resources during heavy analysis

This demo guide provides a comprehensive overview of all dashboard features. For additional support, refer to the troubleshooting section in the main README or check the application logs for detailed error information.