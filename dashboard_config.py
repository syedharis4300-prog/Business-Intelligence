"""
Configuration Module for AI Business Intelligence Dashboard
Centralized configuration management for the dashboard
"""

import os
from typing import Dict, Any
from dataclasses import dataclass


@dataclass
class ModelConfig:
    """Machine Learning Model Configuration"""
    
    # RandomForest Regresssor (Sales Prediction)
    sales_model_n_estimators: int = 100
    sales_model_max_depth: int = None
    sales_model_min_samples_split: int = 2
    sales_model_min_samples_leaf: int = 1
    sales_model_random_state: int = 42
    
    # RandomForest Classifier (Churn Prediction)
    churn_model_n_estimators: int = 100
    churn_model_max_depth: int = None
    churn_model_min_samples_split: int = 2
    churn_model_min_samples_leaf: int = 1
    churn_model_random_state: int = 42
    
    # Train/Test Split
    test_size: float = 0.2
    validation_split: float = 0.2
    
    # Cross-validation
    cv_folds: int = 5
    
    # Feature Scaling
    use_scaling: bool = True
    scaling_method: str = "standard"  # standard, minmax, robust


@dataclass
class APIConfig:
    """OpenAI API Configuration"""
    
    # API Settings
    api_model: str = "gpt-3.5-turbo"
    api_timeout: int = 30
    api_max_retries: int = 3
    api_retry_delay: float = 1.0
    
    # Temperature & Parameters
    temperature: float = 0.7
    max_tokens_insights: int = 500
    max_tokens_recommendations: int = 400
    
    # Prompt Settings
    use_custom_prompts: bool = True
    enable_caching: bool = True
    
    # Fallback Strategy
    use_fallback_insights: bool = True


@dataclass
class DataConfig:
    """Data Configuration"""
    
    # File Paths
    startups_file: str = "50_Startups.csv"
    churn_file: str = "WA_Fn-UseC_-Telco-Customer-Churn.csv"
    boston_file: str = "Boston-house-price-data.csv"
    
    # Data Processing
    handle_missing: str = "mean"  # mean, median, drop
    remove_duplicates: bool = True
    handle_outliers: bool = False
    outlier_threshold: float = 3.0
    
    # Data Types
    categorical_threshold: int = 10  # Auto-categorize columns with < n unique values


@dataclass
class UIConfig:
    """User Interface Configuration"""
    
    # Page Settings
    page_title: str = "AI Business Intelligence Dashboard"
    page_icon: str = "📊"
    layout: str = "wide"  # wide, centered
    initial_sidebar_state: str = "expanded"  # expanded, collapsed
    
    # Theme
    theme: str = "light"  # light, dark, auto
    
    # Features
    enable_data_preview: bool = True
    enable_export: bool = True
    show_performance_metrics: bool = True
    show_feature_importance: bool = True
    
    # Cache Settings
    cache_enabled: bool = True
    cache_ttl: int = 3600  # seconds


@dataclass
class VisualizationConfig:
    """Visualization Configuration"""
    
    # Chart Settings
    default_chart_height: int = 400
    default_chart_width: int = None  # None = full width
    
    # Colors
    primary_color: str = "#1f77b4"
    secondary_color: str = "#ff7f0e"
    accent_color: str = "#2ca02c"
    error_color: str = "#d62728"
    
    # Plotly Template
    plotly_template: str = "plotly"  # plotly, plotly_dark, ggplot2
    
    # Interactive Features
    enable_hover: bool = True
    enable_zoom: bool = True
    enable_pan: bool = True
    show_gridlines: bool = True


@dataclass
class LoggingConfig:
    """Logging Configuration"""
    
    # Logging
    enable_logging: bool = True
    log_level: str = "INFO"  # DEBUG, INFO, WARNING, ERROR, CRITICAL
    log_file: str = "dashboard.log"
    log_max_size: int = 10485760  # 10MB
    
    # Metrics Logging
    log_predictions: bool = True
    log_user_queries: bool = True
    log_api_calls: bool = False  # Be careful with API keys


@dataclass
class SecurityConfig:
    """Security Configuration"""
    
    # API Key Management
    require_api_key: bool = False
    allow_env_api_key: bool = True
    allow_secrets_file: bool = True
    
    # Data Protection
    encrypt_sensitive_data: bool = False
    anonymize_data: bool = False
    
    # Access Control
    enable_authentication: bool = False
    allowed_users: list = None


class DashboardConfig:
    """Main Configuration Manager"""
    
    def __init__(self):
        """Initialize configuration from environment and defaults"""
        self.model = ModelConfig()
        self.api = APIConfig()
        self.data = DataConfig()
        self.ui = UIConfig()
        self.visualization = VisualizationConfig()
        self.logging = LoggingConfig()
        self.security = SecurityConfig()
        
        # Load from environment variables if available
        self._load_from_environment()
    
    def _load_from_environment(self):
        """Load configuration from environment variables"""
        
        # API Configuration
        if os.getenv('OPENAI_MODEL'):
            self.api.api_model = os.getenv('OPENAI_MODEL')
        
        if os.getenv('OPENAI_TIMEOUT'):
            self.api.api_timeout = int(os.getenv('OPENAI_TIMEOUT'))
        
        if os.getenv('DASHBOARD_THEME'):
            self.ui.theme = os.getenv('DASHBOARD_THEME')
        
        if os.getenv('LOG_LEVEL'):
            self.logging.log_level = os.getenv('LOG_LEVEL')
    
    def to_dict(self) -> Dict[str, Dict[str, Any]]:
        """Convert configuration to dictionary"""
        return {
            'model': self.model.__dict__,
            'api': self.api.__dict__,
            'data': self.data.__dict__,
            'ui': self.ui.__dict__,
            'visualization': self.visualization.__dict__,
            'logging': self.logging.__dict__,
            'security': self.security.__dict__,
        }
    
    def validate(self) -> bool:
        """Validate configuration"""
        errors = []
        
        # Validate model config
        if self.model.test_size <= 0 or self.model.test_size >= 1:
            errors.append("test_size must be between 0 and 1")
        
        if self.model.cv_folds < 2:
            errors.append("cv_folds must be >= 2")
        
        # Validate API config
        if self.api.temperature < 0 or self.api.temperature > 2:
            errors.append("API temperature should be between 0 and 2")
        
        if self.api.api_timeout < 5:
            errors.append("API timeout should be at least 5 seconds")
        
        # Validate data config
        if self.data.outlier_threshold <= 0:
            errors.append("outlier_threshold must be positive")
        
        if errors:
            print("Configuration Validation Errors:")
            for error in errors:
                print(f"  - {error}")
            return False
        
        return True
    
    def print_summary(self):
        """Print configuration summary"""
        print("\n" + "=" * 60)
        print("Dashboard Configuration Summary")
        print("=" * 60)
        
        print("\n📊 MODEL CONFIGURATION:")
        print(f"  - Sales Model: RandomForest ({self.model.sales_model_n_estimators} estimators)")
        print(f"  - Churn Model: RandomForest ({self.model.churn_model_n_estimators} estimators)")
        print(f"  - Train/Test Split: {(1-self.model.test_size)*100:.0f}/{self.model.test_size*100:.0f}")
        print(f"  - CV Folds: {self.model.cv_folds}")
        
        print("\n🤖 API CONFIGURATION:")
        print(f"  - Model: {self.api.api_model}")
        print(f"  - Temperature: {self.api.temperature}")
        print(f"  - Timeout: {self.api.api_timeout}s")
        print(f"  - Fallback Insights: {self.api.use_fallback_insights}")
        
        print("\n📁 DATA CONFIGURATION:")
        print(f"  - Startups File: {self.data.startups_file}")
        print(f"  - Churn File: {self.data.churn_file}")
        print(f"  - Missing Value Strategy: {self.data.handle_missing}")
        print(f"  - Remove Duplicates: {self.data.remove_duplicates}")
        
        print("\n🎨 UI CONFIGURATION:")
        print(f"  - Layout: {self.ui.layout}")
        print(f"  - Theme: {self.ui.theme}")
        print(f"  - Cache Enabled: {self.ui.cache_enabled}")
        
        print("\n📊 VISUALIZATION:")
        print(f"  - Chart Height: {self.visualization.default_chart_height}px")
        print(f"  - Template: {self.visualization.plotly_template}")
        
        print("\n🔒 SECURITY:")
        print(f"  - Require API Key: {self.security.require_api_key}")
        print(f"  - Authentication: {self.security.enable_authentication}")
        
        print("\n📝 LOGGING:")
        print(f"  - Enabled: {self.logging.enable_logging}")
        print(f"  - Level: {self.logging.log_level}")
        
        print("=" * 60 + "\n")


# Global configuration instance
config = DashboardConfig()


# Configuration Examples
def example_custom_model_config():
    """Example: Custom model configuration"""
    from bi_dashboard_utils import ModelEvaluator
    
    # Create custom config
    config = DashboardConfig()
    
    # Adjust parameters
    config.model.sales_model_n_estimators = 200
    config.model.churn_model_max_depth = 15
    config.model.cv_folds = 10
    
    # Validate
    if config.validate():
        config.print_summary()
        return config
    else:
        print("Configuration validation failed")
        return None


def example_api_config():
    """Example: API configuration"""
    
    config = DashboardConfig()
    
    # Custom API settings
    config.api.temperature = 0.5  # More deterministic
    config.api.max_tokens_insights = 300  # Shorter insights
    config.api.api_timeout = 60  # Longer timeout
    
    if config.validate():
        print("API Configuration Valid")
        return config
    
    return None


def example_visualization_config():
    """Example: Visualization configuration"""
    
    config = DashboardConfig()
    
    # Custom visualization
    config.visualization.default_chart_height = 500
    config.visualization.plotly_template = "plotly_dark"
    config.visualization.primary_color = "#FF6B6B"
    
    return config


if __name__ == "__main__":
    # Load and validate configuration
    config = DashboardConfig()
    
    if config.validate():
        config.print_summary()
        print("✓ Configuration is valid and ready to use")
    else:
        print("✗ Configuration validation failed")
