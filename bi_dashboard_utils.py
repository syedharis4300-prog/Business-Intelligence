"""
AI Business Intelligence Dashboard - Utility Module
Provides helper functions for data processing, ML models, and AI integration
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.model_selection import cross_val_score
from typing import Tuple, Dict, Any, List
import warnings
warnings.filterwarnings('ignore')


class DataProcessor:
    """Handle data cleaning and preprocessing"""
    
    @staticmethod
    def load_and_validate(filepath: str) -> pd.DataFrame:
        """Load and validate CSV file"""
        try:
            df = pd.read_csv(filepath)
            print(f"✓ Loaded {filepath}: {df.shape[0]} rows, {df.shape[1]} columns")
            return df
        except Exception as e:
            print(f"✗ Error loading {filepath}: {e}")
            return None
    
    @staticmethod
    def missing_value_analysis(df: pd.DataFrame) -> Dict[str, int]:
        """Analyze missing values in dataset"""
        missing = df.isnull().sum()
        return missing[missing > 0].to_dict() if missing.sum() > 0 else {}
    
    @staticmethod
    def handle_missing_values(df: pd.DataFrame, strategy: str = 'mean') -> pd.DataFrame:
        """Handle missing values in dataset"""
        df = df.copy()
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        
        if strategy == 'mean':
            df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].mean())
        elif strategy == 'median':
            df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].median())
        elif strategy == 'drop':
            df = df.dropna()
        
        return df
    
    @staticmethod
    def encode_categorical(df: pd.DataFrame) -> Tuple[pd.DataFrame, Dict]:
        """Encode categorical variables"""
        df = df.copy()
        encoders = {}
        
        categorical_cols = df.select_dtypes(include=['object']).columns
        
        for col in categorical_cols:
            le = LabelEncoder()
            df[col] = le.fit_transform(df[col].astype(str))
            encoders[col] = le
        
        return df, encoders
    
    @staticmethod
    def scale_features(X: pd.DataFrame) -> Tuple[pd.DataFrame, StandardScaler]:
        """Scale numeric features"""
        scaler = StandardScaler()
        X_scaled = pd.DataFrame(
            scaler.fit_transform(X),
            columns=X.columns,
            index=X.index
        )
        return X_scaled, scaler
    
    @staticmethod
    def feature_statistics(df: pd.DataFrame) -> Dict[str, Dict[str, float]]:
        """Generate feature statistics"""
        stats = {}
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        
        for col in numeric_cols:
            stats[col] = {
                'mean': float(df[col].mean()),
                'median': float(df[col].median()),
                'std': float(df[col].std()),
                'min': float(df[col].min()),
                'max': float(df[col].max()),
                'skewness': float(df[col].skew()),
                'kurtosis': float(df[col].kurtosis())
            }
        
        return stats


class ModelEvaluator:
    """Evaluate and validate ML models"""
    
    @staticmethod
    def regression_metrics(y_true: np.ndarray, y_pred: np.ndarray) -> Dict[str, float]:
        """Calculate regression metrics"""
        from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
        
        mse = mean_squared_error(y_true, y_pred)
        rmse = np.sqrt(mse)
        mae = mean_absolute_error(y_true, y_pred)
        r2 = r2_score(y_true, y_pred)
        
        return {
            'MSE': float(mse),
            'RMSE': float(rmse),
            'MAE': float(mae),
            'R2': float(r2),
            'MAPE': float(np.mean(np.abs((y_true - y_pred) / y_true)) * 100)
        }
    
    @staticmethod
    def classification_metrics(y_true: np.ndarray, y_pred: np.ndarray) -> Dict[str, float]:
        """Calculate classification metrics"""
        from sklearn.metrics import (
            accuracy_score, precision_score, recall_score, f1_score,
            roc_auc_score, confusion_matrix
        )
        
        metrics = {
            'Accuracy': float(accuracy_score(y_true, y_pred)),
            'Precision': float(precision_score(y_true, y_pred, average='weighted', zero_division=0)),
            'Recall': float(recall_score(y_true, y_pred, average='weighted', zero_division=0)),
            'F1-Score': float(f1_score(y_true, y_pred, average='weighted', zero_division=0))
        }
        
        if len(np.unique(y_true)) == 2:
            try:
                metrics['ROC-AUC'] = float(roc_auc_score(y_true, y_pred))
            except:
                pass
        
        return metrics
    
    @staticmethod
    def cross_validation_score(model, X: pd.DataFrame, y: pd.Series, cv: int = 5) -> Dict[str, float]:
        """Perform cross-validation"""
        scores = cross_val_score(model, X, y, cv=cv, scoring='neg_mean_squared_error')
        rmse_scores = np.sqrt(-scores)
        
        return {
            'mean_rmse': float(rmse_scores.mean()),
            'std_rmse': float(rmse_scores.std()),
            'min_rmse': float(rmse_scores.min()),
            'max_rmse': float(rmse_scores.max())
        }


class InsightGenerator:
    """Generate business insights from data"""
    
    @staticmethod
    def generate_summary_stats(df: pd.DataFrame) -> str:
        """Generate summary statistics as text"""
        summary = f"""
        Dataset Summary:
        - Total Records: {len(df):,}
        - Total Features: {df.shape[1]}
        - Numeric Features: {df.select_dtypes(include=[np.number]).shape[1]}
        - Categorical Features: {df.select_dtypes(include=['object']).shape[1]}
        - Missing Values: {df.isnull().sum().sum()}
        - Duplicate Rows: {df.duplicated().sum()}
        """
        return summary.strip()
    
    @staticmethod
    def identify_outliers(df: pd.DataFrame, threshold: float = 3.0) -> Dict[str, List[int]]:
        """Identify outliers using Z-score method"""
        from scipy import stats
        
        outliers = {}
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        
        for col in numeric_cols:
            z_scores = np.abs(stats.zscore(df[col].dropna()))
            outlier_indices = np.where(z_scores > threshold)[0].tolist()
            if outlier_indices:
                outliers[col] = outlier_indices
        
        return outliers
    
    @staticmethod
    def correlation_analysis(df: pd.DataFrame, top_n: int = 5) -> Dict[str, float]:
        """Analyze feature correlations"""
        numeric_df = df.select_dtypes(include=[np.number])
        corr_matrix = numeric_df.corr()
        
        # Get top correlations (excluding 1.0 diagonal)
        corr_pairs = {}
        for i in range(len(corr_matrix.columns)):
            for j in range(i+1, len(corr_matrix.columns)):
                col1, col2 = corr_matrix.columns[i], corr_matrix.columns[j]
                corr_value = corr_matrix.iloc[i, j]
                pair_name = f"{col1} vs {col2}"
                corr_pairs[pair_name] = float(corr_value)
        
        # Sort and return top N
        sorted_pairs = sorted(
            corr_pairs.items(),
            key=lambda x: abs(x[1]),
            reverse=True
        )
        
        return dict(sorted_pairs[:top_n])
    
    @staticmethod
    def trend_analysis(series: pd.Series) -> Dict[str, Any]:
        """Analyze trends in a time series"""
        analysis = {
            'mean': float(series.mean()),
            'median': float(series.median()),
            'std_dev': float(series.std()),
            'trend': 'increasing' if series.iloc[-1] > series.iloc[0] else 'decreasing',
            'volatility': float(series.std() / series.mean()) if series.mean() != 0 else 0
        }
        return analysis


class ChurnPredictor:
    """Specialized churn prediction utilities"""
    
    @staticmethod
    def identify_risk_segments(df: pd.DataFrame, churn_col: str = 'Churn') -> Dict[str, float]:
        """Identify customer segments with high churn risk"""
        if churn_col not in df.columns:
            return {}
        
        risk_segments = {}
        categorical_cols = df.select_dtypes(include=['object']).columns
        
        for col in categorical_cols:
            if col != churn_col:
                churn_by_segment = (
                    (df[df[churn_col] == 'Yes'].groupby(col).size() / 
                     df.groupby(col).size() * 100)
                    .sort_values(ascending=False)
                )
                if len(churn_by_segment) > 0:
                    risk_segments[col] = churn_by_segment.to_dict()
        
        return risk_segments
    
    @staticmethod
    def retention_value_analysis(df: pd.DataFrame, value_col: str, churn_col: str = 'Churn') -> Dict[str, float]:
        """Analyze value of at-risk customers"""
        if value_col not in df.columns or churn_col not in df.columns:
            return {}
        
        at_risk = df[df[churn_col] == 'Yes']
        retained = df[df[churn_col] == 'No']
        
        return {
            'at_risk_avg_value': float(at_risk[value_col].mean()) if len(at_risk) > 0 else 0,
            'retained_avg_value': float(retained[value_col].mean()) if len(retained) > 0 else 0,
            'at_risk_total_value': float(at_risk[value_col].sum()),
            'potential_loss': float(at_risk[value_col].sum()) if len(at_risk) > 0 else 0
        }


class SalesPredictor:
    """Specialized sales prediction utilities"""
    
    @staticmethod
    def forecast_summary(predictions: np.ndarray, actuals: np.ndarray = None) -> Dict[str, float]:
        """Generate forecast summary"""
        summary = {
            'forecast_mean': float(predictions.mean()),
            'forecast_std': float(predictions.std()),
            'forecast_min': float(predictions.min()),
            'forecast_max': float(predictions.max()),
            'forecast_range': float(predictions.max() - predictions.min())
        }
        
        if actuals is not None:
            summary['accuracy_score'] = float(
                1 - np.abs(predictions - actuals).mean() / np.abs(actuals).mean()
            )
        
        return summary
    
    @staticmethod
    def scenario_analysis(model, base_case: Dict[str, float], scenarios: Dict[str, Dict[str, float]]) -> Dict[str, float]:
        """Analyze different business scenarios"""
        results = {}
        
        for scenario_name, changes in scenarios.items():
            case = base_case.copy()
            case.update(changes)
            prediction = model.predict([list(case.values())])[0]
            results[scenario_name] = float(prediction)
        
        return results


# Example usage functions
def example_data_processing():
    """Example: Data processing workflow"""
    processor = DataProcessor()
    
    # Load data
    df = processor.load_and_validate("50_Startups.csv")
    
    # Check missing values
    missing = processor.missing_value_analysis(df)
    print(f"Missing values: {missing}")
    
    # Handle missing values
    df = processor.handle_missing_values(df, strategy='mean')
    
    # Get statistics
    stats = processor.feature_statistics(df)
    
    return df, stats


def example_model_evaluation():
    """Example: Model evaluation workflow"""
    from sklearn.ensemble import RandomForestRegressor
    from sklearn.model_selection import train_test_split
    
    # Load and prepare data
    processor = DataProcessor()
    df = processor.load_and_validate("50_Startups.csv")
    
    evaluator = ModelEvaluator()
    
    # Train model
    X = df.drop('Profit', axis=1)
    y = df['Profit']
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
    
    model = RandomForestRegressor()
    model.fit(X_train, y_train)
    
    # Evaluate
    y_pred = model.predict(X_test)
    metrics = evaluator.regression_metrics(y_test.values, y_pred)
    cv_scores = evaluator.cross_validation_score(model, X_train, y_train)
    
    return metrics, cv_scores


if __name__ == "__main__":
    print("AI Business Intelligence Dashboard - Utility Module")
    print("Import this module to use utility classes and functions")
