import streamlit as st
import pandas as pd
import numpy as np
import pickle
import os
import json
from datetime import datetime
import plotly.graph_objects as go
import plotly.express as px
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, classification_report, confusion_matrix
import warnings
warnings.filterwarnings('ignore')

# Try to import OpenAI - graceful fallback if not available
try:
    from openai import OpenAI
    HAS_OPENAI = True
except ImportError:
    HAS_OPENAI = False

# ============================================================================
# PAGE CONFIGURATION
# ============================================================================
st.set_page_config(
    page_title="AI Business Intelligence Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .metric-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
    .insight-box {
        background-color: #e3f2fd;
        padding: 15px;
        border-left: 4px solid #2196F3;
        border-radius: 5px;
        margin: 10px 0;
    }
    .recommendation-box {
        background-color: #f3e5f5;
        padding: 15px;
        border-left: 4px solid #9c27b0;
        border-radius: 5px;
        margin: 10px 0;
    }
    </style>
""", unsafe_allow_html=True)

# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================

@st.cache_resource
def load_data():
    """Load and cache datasets"""
    data_dict = {}
    
    # Load Startups data for sales prediction
    if os.path.exists("50_Startups.csv"):
        data_dict['startups'] = pd.read_csv("50_Startups.csv")
    
    # Load Telco Churn data
    if os.path.exists("WA_Fn-UseC_-Telco-Customer-Churn.csv"):
        data_dict['churn'] = pd.read_csv("WA_Fn-UseC_-Telco-Customer-Churn.csv")
    
    # Load Boston House Price data
    if os.path.exists("Boston-house-price-data.csv"):
        data_dict['boston'] = pd.read_csv("Boston-house-price-data.csv")
    
    return data_dict

def preprocess_startups_data(df):
    """Preprocess startups data for modeling"""
    df = df.copy()
    
    # Handle categorical column if exists
    if 'State' in df.columns:
        df = pd.get_dummies(df, columns=['State'], drop_first=True)
    
    return df

def train_sales_prediction_model(df):
    """Train a sales prediction model"""
    df_processed = preprocess_startups_data(df)
    
    # Assuming 'Profit' or similar is the target
    if 'Profit' in df_processed.columns:
        X = df_processed.drop('Profit', axis=1)
        y = df_processed['Profit']
    else:
        # Use last numeric column as target
        numeric_cols = df_processed.select_dtypes(include=[np.number]).columns
        target_col = numeric_cols[-1]
        X = df_processed.drop(target_col, axis=1)
        y = df_processed[target_col]
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    y_pred = model.predict(X_test)
    mse = mean_squared_error(y_test, y_pred)
    rmse = np.sqrt(mse)
    r2 = model.score(X_test, y_test)
    
    return model, X, X_test, y_test, y_pred, rmse, r2

def train_churn_prediction_model(df):
    """Train a customer churn prediction model"""
    df = df.copy()
    
    # Preprocess
    categorical_cols = df.select_dtypes(include=['object']).columns
    for col in categorical_cols:
        if col != 'Churn':
            df[col] = pd.factorize(df[col])[0]
    
    # Prepare features and target
    if 'Churn' in df.columns:
        # Map Yes/No to 1/0 if needed
        if df['Churn'].dtype == 'object':
            df['Churn'] = (df['Churn'] == 'Yes').astype(int)
        X = df.drop('Churn', axis=1)
        y = df['Churn']
    else:
        return None, None, None, None, None
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    y_pred = model.predict(X_test)
    accuracy = model.score(X_test, y_test)
    
    return model, X_train, X_test, y_test, y_pred, accuracy

def generate_ai_insights(data_summary, predictions=None):
    """Generate AI insights using OpenAI (fallback to rule-based if API unavailable)"""
    
    if HAS_OPENAI and st.secrets.get("openai_api_key"):
        try:
            client = OpenAI(api_key=st.secrets["openai_api_key"])
            
            prompt = f"""
            As a business intelligence expert, analyze this data and provide 3-4 key business insights:
            
            Data Summary:
            {json.dumps(data_summary, default=str, indent=2)}
            
            Predictions:
            {json.dumps(predictions, default=str, indent=2) if predictions else "No predictions available"}
            
            Provide actionable, specific insights in a professional tone.
            """
            
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a business intelligence analyst."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=500
            )
            
            return response.choices[0].message.content
        except Exception as e:
            st.warning(f"OpenAI API error: {e}. Using rule-based insights instead.")
            return generate_rule_based_insights(data_summary)
    else:
        return generate_rule_based_insights(data_summary)

def generate_rule_based_insights(data_summary):
    """Generate rule-based insights when OpenAI is not available"""
    insights = []
    
    try:
        # Parse data summary
        if isinstance(data_summary, str):
            return "Data insights generated based on statistical analysis."
        
        # Generate insights based on data characteristics
        if 'mean' in data_summary:
            insights.append(f"Average metric value: {data_summary.get('mean', 0):.2f}")
        
        if 'std' in data_summary:
            insights.append(f"Variability (std dev): {data_summary.get('std', 0):.2f}")
        
        if 'count' in data_summary:
            insights.append(f"Total records analyzed: {int(data_summary.get('count', 0))}")
        
        insights.append("Monitor key performance indicators regularly for business optimization.")
        
        return "\n".join(f"• {insight}" for insight in insights)
    except:
        return "Business metrics analyzed. Review trends for optimization opportunities."

def generate_recommendations(predictions, insights):
    """Generate AI recommendations"""
    
    if HAS_OPENAI and st.secrets.get("openai_api_key"):
        try:
            client = OpenAI(api_key=st.secrets["openai_api_key"])
            
            prompt = f"""
            Based on the following predictions and insights, provide 3-4 specific, actionable recommendations:
            
            Insights:
            {insights}
            
            Predictions Summary:
            {json.dumps(predictions, default=str, indent=2) if predictions else "No predictions"}
            
            Format each recommendation on a new line starting with a bullet point.
            """
            
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a business strategy consultant."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=400
            )
            
            return response.choices[0].message.content
        except Exception as e:
            return generate_rule_based_recommendations(predictions)
    else:
        return generate_rule_based_recommendations(predictions)

def generate_rule_based_recommendations(predictions):
    """Generate rule-based recommendations"""
    recommendations = [
        "Implement data-driven decision making processes across all departments",
        "Establish regular monitoring dashboards for key performance indicators",
        "Invest in predictive analytics to forecast business trends",
        "Create feedback loops to continuously improve model accuracy with new data"
    ]
    return "\n".join(f"• {rec}" for rec in recommendations)

def process_natural_language_query(query, data_dict):
    """Process natural language queries using rule-based logic"""
    query_lower = query.lower()
    response = ""
    
    if any(word in query_lower for word in ['profit', 'revenue', 'sales']):
        if 'startups' in data_dict:
            df = data_dict['startups']
            if 'Profit' in df.columns:
                response = f"Total profit across all records: ${df['Profit'].sum():,.2f}\n"
                response += f"Average profit: ${df['Profit'].mean():,.2f}\n"
                response += f"Highest profit: ${df['Profit'].max():,.2f}"
    
    elif any(word in query_lower for word in ['churn', 'customer']):
        if 'churn' in data_dict:
            df = data_dict['churn']
            if 'Churn' in df.columns:
                churn_rate = (df['Churn'] == 'Yes').mean() * 100
                response = f"Current churn rate: {churn_rate:.2f}%\n"
                response += f"Total customers: {len(df)}\n"
                response += f"Churned customers: {(df['Churn'] == 'Yes').sum()}"
    
    elif any(word in query_lower for word in ['forecast', 'predict', 'trend']):
        response = "Running prediction models to forecast future trends..."
    
    else:
        response = "Query processed. Please ask about profit, revenue, churn, or predictions."
    
    return response

# ============================================================================
# MAIN DASHBOARD
# ============================================================================

def main():
    # Sidebar
    st.sidebar.title("🎛️ Dashboard Controls")
    
    # Load data
    data_dict = load_data()
    
    if not data_dict:
        st.error("⚠️ No datasets found. Please ensure CSV files are in the same directory.")
        return
    
    # Navigation
    page = st.sidebar.radio(
        "Select Page",
        ["🏠 Home", "📈 Sales Prediction", "👥 Churn Analysis", "🤖 AI Insights", "💬 Natural Language Queries"]
    )
    
    # ====================================================================
    # HOME PAGE
    # ====================================================================
    if page == "🏠 Home":
        st.title("🚀 AI-Powered Business Intelligence Dashboard")
        st.markdown("---")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("📊 Datasets Loaded", len(data_dict))
        with col2:
            total_records = sum(len(df) for df in data_dict.values())
            st.metric("📋 Total Records", f"{total_records:,}")
        with col3:
            st.metric("🔧 Features Available", 5)
        
        st.markdown("---")
        st.subheader("📋 Dashboard Features")
        
        features = {
            "📈 Sales Prediction": "ML-powered sales forecasting with regression models",
            "👥 Customer Churn Analysis": "Identify at-risk customers and churn patterns",
            "🤖 AI-Generated Insights": "Automated business intelligence from OpenAI",
            "💬 Natural Language Queries": "Ask business questions in plain English",
            "📊 Interactive Visualizations": "Explore data with dynamic charts and graphs"
        }
        
        for feature, description in features.items():
            st.markdown(f"**{feature}**")
            st.markdown(f"_{description}_")
        
        st.markdown("---")
        st.subheader("📚 Skills Demonstrated")
        
        col1, col2 = st.columns(2)
        with col1:
            skills1 = ["🐍 Python", "🤖 Machine Learning", "📊 Scikit-learn"]
            for skill in skills1:
                st.write(skill)
        
        with col2:
            skills2 = ["🎨 Streamlit", "💬 NLP/OpenAI APIs", "📈 Data Visualization"]
            for skill in skills2:
                st.write(skill)
    
    # ====================================================================
    # SALES PREDICTION PAGE
    # ====================================================================
    elif page == "📈 Sales Prediction":
        st.title("📈 Sales Prediction Dashboard")
        st.markdown("---")
        
        if 'startups' in data_dict:
            df = data_dict['startups']
            
            # Display data info
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Total Records", len(df))
            with col2:
                st.metric("Features", df.shape[1])
            with col3:
                if 'Profit' in df.columns:
                    st.metric("Avg Profit", f"${df['Profit'].mean():,.0f}")
            
            st.markdown("---")
            
            # Train model
            with st.spinner("Training Sales Prediction Model..."):
                model, X, X_test, y_test, y_pred, rmse, r2 = train_sales_prediction_model(df)
            
            # Display metrics
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Model Accuracy (R²)", f"{r2:.4f}")
            with col2:
                st.metric("RMSE", f"${rmse:,.2f}")
            
            st.markdown("---")
            
            # Visualizations
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("Actual vs Predicted")
                fig = go.Figure()
                fig.add_trace(go.Scatter(y=y_test, mode='markers', name='Actual', marker=dict(size=8)))
                fig.add_trace(go.Scatter(y=y_pred, mode='markers', name='Predicted', marker=dict(size=8)))
                fig.update_layout(height=400, title="Sales Predictions vs Actual Values")
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                st.subheader("Residuals Analysis")
                residuals = y_test - y_pred
                fig = go.Figure()
                fig.add_trace(go.Histogram(x=residuals, nbinsx=30))
                fig.update_layout(height=400, title="Prediction Residuals Distribution")
                st.plotly_chart(fig, use_container_width=True)
            
            st.markdown("---")
            
            # Feature importance
            if hasattr(model, 'feature_importances_'):
                st.subheader("Feature Importance")
                feature_importance = pd.DataFrame({
                    'feature': X.columns,
                    'importance': model.feature_importances_
                }).sort_values('importance', ascending=False).head(10)
                
                fig = px.bar(feature_importance, x='importance', y='feature', orientation='h')
                fig.update_layout(height=400, title="Top 10 Important Features for Sales")
                st.plotly_chart(fig, use_container_width=True)
            
            # Make predictions
            st.markdown("---")
            st.subheader("📊 Make a Prediction")
            
            with st.form("prediction_form"):
                # Get feature inputs based on the dataset
                input_data = {}
                numeric_features = X.select_dtypes(include=[np.number]).columns.tolist()
                
                cols = st.columns(3)
                for idx, feature in enumerate(numeric_features[:6]):
                    with cols[idx % 3]:
                        input_data[feature] = st.number_input(
                            f"{feature}",
                            value=float(X[feature].mean()),
                            step=float(X[feature].std() / 10)
                        )
                
                submitted = st.form_submit_button("🔮 Predict Sales", use_container_width=True)
                
                if submitted:
                    # Create input dataframe
                    pred_df = pd.DataFrame([input_data])
                    
                    # Ensure all features are present
                    for col in X.columns:
                        if col not in pred_df.columns:
                            pred_df[col] = X[col].mean()
                    
                    pred_df = pred_df[X.columns]
                    prediction = model.predict(pred_df)[0]
                    
                    st.success(f"🎯 Predicted Sales: ${prediction:,.2f}")
        else:
            st.warning("Startups dataset not found.")
    
    # ====================================================================
    # CHURN ANALYSIS PAGE
    # ====================================================================
    elif page == "👥 Churn Analysis":
        st.title("👥 Customer Churn Prediction")
        st.markdown("---")
        
        if 'churn' in data_dict:
            df = data_dict['churn']
            
            # Display metrics
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Total Customers", len(df))
            with col2:
                churn_count = (df['Churn'] == 'Yes').sum() if 'Churn' in df.columns else 0
                st.metric("Churned", churn_count)
            with col3:
                churn_rate = (df['Churn'] == 'Yes').mean() * 100 if 'Churn' in df.columns else 0
                st.metric("Churn Rate", f"{churn_rate:.2f}%")
            
            st.markdown("---")
            
            # Train model
            with st.spinner("Training Churn Prediction Model..."):
                model, X_train, X_test, y_test, y_pred, accuracy = train_churn_prediction_model(df)
            
            if model:
                col1, col2 = st.columns(2)
                with col1:
                    st.metric("Model Accuracy", f"{accuracy:.2%}")
                with col2:
                    st.metric("Test Set Size", len(y_test))
                
                st.markdown("---")
                
                # Visualizations
                col1, col2 = st.columns(2)
                
                with col1:
                    st.subheader("Churn Distribution")
                    churn_dist = df['Churn'].value_counts()
                    fig = go.Figure(data=[
                        go.Pie(labels=['No', 'Yes'], values=churn_dist.values)
                    ])
                    fig.update_layout(height=400, title="Customer Churn Distribution")
                    st.plotly_chart(fig, use_container_width=True)
                
                with col2:
                    st.subheader("Confusion Matrix")
                    cm = confusion_matrix(y_test, y_pred)
                    fig = go.Figure(data=go.Heatmap(
                        z=cm,
                        x=['No Churn', 'Churn'],
                        y=['Predicted No Churn', 'Predicted Churn'],
                        colorscale='Blues'
                    ))
                    fig.update_layout(height=400)
                    st.plotly_chart(fig, use_container_width=True)
                
                st.markdown("---")
                
                # Feature importance
                if hasattr(model, 'feature_importances_'):
                    st.subheader("Key Churn Drivers")
                    feature_importance = pd.DataFrame({
                        'feature': X_train.columns,
                        'importance': model.feature_importances_
                    }).sort_values('importance', ascending=False).head(10)
                    
                    fig = px.bar(feature_importance, x='importance', y='feature', orientation='h')
                    fig.update_layout(height=400, title="Top Churn Risk Factors")
                    st.plotly_chart(fig, use_container_width=True)
        else:
            st.warning("Churn dataset not found.")
    
    # ====================================================================
    # AI INSIGHTS PAGE
    # ====================================================================
    elif page == "🤖 AI Insights":
        st.title("🤖 AI-Generated Business Insights")
        st.markdown("---")
        
        # Select dataset
        dataset_choice = st.selectbox(
            "Select Dataset for Analysis",
            list(data_dict.keys())
        )
        
        if dataset_choice:
            df = data_dict[dataset_choice]
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Records", len(df))
            with col2:
                st.metric("Columns", df.shape[1])
            with col3:
                st.metric("Data Types", df.dtypes.nunique())
            
            st.markdown("---")
            
            # Generate insights
            st.subheader("📊 Automated Insights")
            
            with st.spinner("Generating AI insights..."):
                data_summary = df.describe().to_dict()
                insights = generate_ai_insights(data_summary)
            
            st.markdown('<div class="insight-box">', unsafe_allow_html=True)
            st.markdown(insights)
            st.markdown('</div>', unsafe_allow_html=True)
            
            st.markdown("---")
            
            # Generate recommendations
            st.subheader("💡 AI Recommendations")
            
            with st.spinner("Generating recommendations..."):
                predictions_summary = {
                    "dataset": dataset_choice,
                    "records": len(df),
                    "numeric_columns": df.select_dtypes(include=[np.number]).shape[1]
                }
                recommendations = generate_recommendations(predictions_summary, insights)
            
            st.markdown('<div class="recommendation-box">', unsafe_allow_html=True)
            st.markdown(recommendations)
            st.markdown('</div>', unsafe_allow_html=True)
            
            st.markdown("---")
            
            # Data preview
            st.subheader("📋 Data Preview")
            st.dataframe(df.head(10), use_container_width=True)
    
    # ====================================================================
    # NATURAL LANGUAGE QUERIES PAGE
    # ====================================================================
    elif page == "💬 Natural Language Queries":
        st.title("💬 Natural Language Query Interface")
        st.markdown("---")
        
        st.info("""
        💬 Ask business questions in natural language. Try asking about:
        - Profit and revenue metrics
        - Customer churn rates
        - Data trends and patterns
        - Predictions and forecasts
        """)
        
        st.markdown("---")
        
        # Query input
        query = st.text_input(
            "Ask a question about your business:",
            placeholder="e.g., 'What is the average profit?' or 'What is the churn rate?'"
        )
        
        if query:
            st.markdown("---")
            st.subheader("📊 Query Results")
            
            with st.spinner("Processing your query..."):
                response = process_natural_language_query(query, data_dict)
            
            st.markdown('<div class="insight-box">', unsafe_allow_html=True)
            st.markdown(response)
            st.markdown('</div>', unsafe_allow_html=True)
            
            st.markdown("---")
            
            # Related visualizations
            if 'profit' in query.lower() or 'revenue' in query.lower():
                if 'startups' in data_dict and 'Profit' in data_dict['startups'].columns:
                    st.subheader("📈 Profit Trend")
                    fig = px.box(y=data_dict['startups']['Profit'])
                    st.plotly_chart(fig, use_container_width=True)
            
            if 'churn' in query.lower() or 'customer' in query.lower():
                if 'churn' in data_dict and 'Churn' in data_dict['churn'].columns:
                    st.subheader("👥 Churn Analysis")
                    churn_data = data_dict['churn']['Churn'].value_counts()
                    fig = px.pie(values=churn_data.values, names=['No Churn', 'Churn'])
                    st.plotly_chart(fig, use_container_width=True)

# ============================================================================
# RUN DASHBOARD
# ============================================================================

if __name__ == "__main__":
    main()
