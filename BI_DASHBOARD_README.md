# 🚀 AI-Powered Business Intelligence Dashboard

A comprehensive business intelligence platform featuring machine learning predictions, AI-generated insights, and natural language query capabilities.

## 📋 Features

### 1. **Sales Prediction** 📈
- RandomForest regression model for sales forecasting
- Real-time prediction with custom inputs
- Model performance metrics (R², RMSE)
- Feature importance analysis
- Actual vs. Predicted visualizations

### 2. **Customer Churn Analysis** 👥
- Customer churn prediction using RandomForest classifier
- Churn rate analytics and distribution
- Risk factor identification
- Confusion matrix visualization
- Key churn drivers analysis

### 3. **AI-Generated Insights** 🤖
- OpenAI integration for automated business intelligence
- Intelligent pattern recognition
- Data-driven recommendations
- Fallback rule-based insights when API unavailable

### 4. **Natural Language Queries** 💬
- Ask business questions in plain English
- Context-aware responses
- Multi-dataset support
- Related visualization generation

### 5. **Interactive Dashboard** 📊
- Real-time visualizations with Plotly
- Multi-page navigation
- Key metrics and KPIs
- Data exploration tools

## 🔧 Installation

### Step 1: Install Dependencies
```bash
pip install -r dashboard_requirements.txt
```

### Step 2: Prepare Data Files
Ensure the following CSV files are in the same directory as `BusinessDashboard.py`:
- `50_Startups.csv` - Sales prediction data
- `WA_Fn-UseC_-Telco-Customer-Churn.csv` - Customer churn data
- `Boston-house-price-data.csv` (optional) - Additional analysis data

### Step 3: Configure OpenAI API (Optional)
To enable AI insights and recommendations:

1. Create a `.streamlit/secrets.toml` file in your project directory
2. Add your OpenAI API key:
```toml
openai_api_key = "your-api-key-here"
```

Alternatively, set the environment variable:
```bash
export OPENAI_API_KEY="your-api-key-here"
```

## 🚀 Running the Dashboard

```bash
streamlit run BusinessDashboard.py
```

The dashboard will open at `http://localhost:8501`

## 📊 Usage Guide

### Home Page
Overview of dashboard features and demonstrated skills.

### Sales Prediction
- View model performance metrics
- Analyze feature importance
- Make custom predictions by adjusting input parameters
- Explore residuals and prediction accuracy

### Churn Analysis
- Monitor customer churn metrics
- Identify high-risk factors
- View confusion matrix for model validation
- Access churn distribution analysis

### AI Insights
- Select a dataset for analysis
- Generate automated business insights using AI
- Receive AI-powered recommendations
- Preview data summaries

### Natural Language Queries
- Ask questions about your business data
- Get instant answers in plain language
- View related visualizations
- Support for multiple domains:
  - Profit and revenue metrics
  - Customer churn and retention
  - Data trends and patterns
  - Predictions and forecasts

## 🎯 Technical Stack

### Machine Learning
- **scikit-learn**: ML algorithms (RandomForest, Logistic Regression)
- **pandas/numpy**: Data manipulation and numerical computing
- **scipy**: Statistical analysis

### AI & NLP
- **OpenAI API**: GPT-3.5-turbo for insights and recommendations
- **python-dotenv**: Secure credential management

### Visualization
- **Streamlit**: Interactive web dashboard framework
- **Plotly**: Advanced interactive charts and graphs
- **Matplotlib/Seaborn**: Statistical visualizations

### Data Processing
- **pandas**: Data wrangling and analysis
- **numpy**: Numerical operations
- **scikit-learn**: Data preprocessing and scaling

## 📈 Model Details

### Sales Prediction Model
- **Algorithm**: RandomForest Regressor (100 estimators)
- **Test/Train Split**: 80/20
- **Metrics**: R² score, RMSE
- **Input Features**: Revenue, R&D spend, Marketing spend, State
- **Target**: Profit prediction

### Churn Prediction Model
- **Algorithm**: RandomForest Classifier (100 estimators)
- **Test/Train Split**: 80/20
- **Metrics**: Accuracy, Precision, Recall, F1-Score
- **Input Features**: Contract type, tenure, monthly charges, total charges
- **Target**: Churn probability (Yes/No)

## 🤖 AI Integration

### Insights Generation
When OpenAI API is available:
- Analyzes data summaries and patterns
- Generates 3-4 business insights
- Contextualizes predictions

### Recommendations
When OpenAI API is available:
- Provides actionable recommendations
- Considers current insights and predictions
- Professional, strategy-focused advice

### Fallback Mechanism
If OpenAI API is unavailable or not configured:
- Dashboard uses rule-based insights
- Pattern detection algorithms
- Statistical analysis
- No functionality loss, just less AI-powered

## 🔒 Security Best Practices

1. **API Keys**: Never commit `.streamlit/secrets.toml` to version control
2. **Data**: Ensure sensitive customer data is anonymized
3. **Deployment**: Use environment variables for production
4. **Access Control**: Implement authentication for shared dashboards

## 📊 Example Queries

### Sales Prediction
- "What will our profits be?"
- "Show sales forecasting"
- "Predict revenue trends"

### Churn Analysis
- "What is the churn rate?"
- "Which factors cause customer loss?"
- "How many customers are at risk?"

### General Analytics
- "What are key metrics?"
- "Show data distribution"
- "Compare segments"

## 🔧 Customization

### Adding New Datasets
1. Add CSV file to directory
2. Update `load_data()` function to include new dataset
3. Create custom preprocessing functions
4. Add visualization pages as needed

### Modifying Models
1. Edit model training functions
2. Adjust hyperparameters (n_estimators, max_depth, etc.)
3. Add cross-validation for better evaluation
4. Implement ensemble methods

### Extending Insights
1. Modify `generate_ai_insights()` prompt
2. Add domain-specific analysis
3. Include custom metrics
4. Enhance recommendation logic

## 🐛 Troubleshooting

### OpenAI API Error
- Check API key in secrets.toml
- Verify API key has correct permissions
- Check internet connection
- Review API usage and limits

### Data Not Loading
- Ensure CSV files are in correct directory
- Check file names match exactly
- Verify CSV format and encoding (UTF-8)
- Check file permissions

### Model Training Issues
- Verify data contains expected columns
- Check for missing values
- Ensure sufficient data points
- Review feature compatibility

## 📚 Skills Demonstrated

✅ **Machine Learning**: Feature engineering, model training, hyperparameter tuning
✅ **Python**: OOP, functional programming, data processing
✅ **NLP**: Natural language processing, AI API integration
✅ **Data Visualization**: Interactive charts, real-time dashboards
✅ **Streamlit**: Multi-page apps, caching, state management
✅ **OpenAI APIs**: Integration, prompt engineering, fallback strategies
✅ **Scikit-learn**: Classification, regression, model evaluation
✅ **Pandas**: Data manipulation, cleaning, aggregation

## 📝 Future Enhancements

- [ ] Time series forecasting with ARIMA/Prophet
- [ ] Deep learning models (LSTM, Neural Networks)
- [ ] Advanced NLP with intent classification
- [ ] Real-time data streaming
- [ ] Database integration (PostgreSQL/MongoDB)
- [ ] Authentication and role-based access
- [ ] Export reports as PDF/Excel
- [ ] A/B testing framework
- [ ] Advanced anomaly detection
- [ ] Automated model retraining pipeline

## 📧 Support

For issues or questions:
1. Check troubleshooting section
2. Review Streamlit documentation
3. Verify data format and structure
4. Check OpenAI API status

## 📄 License

This project is provided as-is for educational and commercial use.

---

**Created with ❤️ using Python, Streamlit, and OpenAI APIs**
