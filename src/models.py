import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder, LabelEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, confusion_matrix, roc_curve, classification_report
import joblib

def load_and_split_data(df, target_col='is_canceled', test_size=0.2, random_state=42):
    """
    Tách dữ liệu thành tập train và test.
    
    Args:
        df (pd.DataFrame): DataFrame chứa dữ liệu.
        target_col (str): Tên cột target.
        test_size (float): Tỷ lệ tập test.
        random_state (int): Random seed.
        
    Returns:
        X_train, X_test, y_train, y_test
    """
    # Loại bỏ các cột không dùng cho training (ví dụ: reservation_status gây data leakage)
    drop_cols = ['reservation_status', 'reservation_status_date', target_col]
    
    # Chỉ giữ lại các cột có trong df
    drop_cols = [col for col in drop_cols if col in df.columns]
    
    X = df.drop(columns=drop_cols)
    y = df[target_col]
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size, random_state=random_state, stratify=y)
    
    return X_train, X_test, y_train, y_test

def get_preprocessor(numerical_cols, categorical_cols):
    """
    Tạo pipeline tiền xử lý dữ liệu.
    
    Args:
        numerical_cols (list): Danh sách các cột số.
        categorical_cols (list): Danh sách các cột phân loại.
        
    Returns:
        ColumnTransformer: Preprocessor pipeline.
    """
    # Pipeline cho biến số: Điền giá trị thiếu bằng mean, sau đó chuẩn hóa
    numeric_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='mean')),
        ('scaler', StandardScaler())
    ])

    # Pipeline cho biến phân loại: Điền giá trị thiếu bằng 'missing', sau đó One-Hot Encoding
    # handle_unknown='ignore' để tránh lỗi khi gặp category mới trong tập test
    categorical_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='constant', fill_value='missing')),
        ('onehot', OneHotEncoder(handle_unknown='ignore', sparse_output=False))
    ])

    preprocessor = ColumnTransformer(
        transformers=[
            ('num', numeric_transformer, numerical_cols),
            ('cat', categorical_transformer, categorical_cols)
        ])
    
    return preprocessor

def train_model(X_train, y_train, preprocessor, model_type='random_forest', params=None):
    """
    Huấn luyện mô hình.
    
    Args:
        X_train, y_train: Dữ liệu huấn luyện.
        preprocessor: Pipeline tiền xử lý.
        model_type (str): Loại mô hình ('logistic', 'random_forest').
        params (dict): Tham số cho mô hình.
        
    Returns:
        pipeline: Pipeline đã huấn luyện (bao gồm preprocessing và model).
    """
    if params is None:
        params = {}
        
    if model_type == 'logistic':
        clf = LogisticRegression(random_state=42, max_iter=1000, **params)
    elif model_type == 'random_forest':
        clf = RandomForestClassifier(random_state=42, **params)
    else:
        raise ValueError(f"Model type '{model_type}' not supported.")
    
    pipeline = Pipeline(steps=[('preprocessor', preprocessor),
                               ('classifier', clf)])
    
    pipeline.fit(X_train, y_train)
    return pipeline

def evaluate_model(model, X_test, y_test, model_name="Model"):
    """
    Đánh giá mô hình và in ra các metrics.
    
    Args:
        model: Pipeline đã huấn luyện.
        X_test, y_test: Dữ liệu kiểm tra.
        model_name (str): Tên mô hình để hiển thị.
        
    Returns:
        dict: Dictionary chứa các metrics.
    """
    y_pred = model.predict(X_test)
    y_pred_proba = model.predict_proba(X_test)[:, 1]
    
    acc = accuracy_score(y_test, y_pred)
    prec = precision_score(y_test, y_pred)
    rec = recall_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred)
    auc = roc_auc_score(y_test, y_pred_proba)
    
    print(f"--- {model_name} Evaluation ---")
    print(f"Accuracy:  {acc:.4f}")
    print(f"Precision: {prec:.4f}")
    print(f"Recall:    {rec:.4f}")
    print(f"F1 Score:  {f1:.4f}")
    print(f"ROC AUC:   {auc:.4f}")
    print("\nClassification Report:\n")
    print(classification_report(y_test, y_pred))
    
    return {
        'model': model_name,
        'accuracy': acc,
        'precision': prec,
        'recall': rec,
        'f1': f1,
        'auc': auc,
        'y_test': y_test,
        'y_pred': y_pred,
        'y_pred_proba': y_pred_proba
    }

def plot_confusion_matrix(y_test, y_pred, model_name="Model"):
    """Vẽ Confusion Matrix."""
    cm = confusion_matrix(y_test, y_pred)
    plt.figure(figsize=(6, 5))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', cbar=False)
    plt.title(f'Confusion Matrix - {model_name}')
    plt.ylabel('True Label')
    plt.xlabel('Predicted Label')
    plt.tight_layout()
    plt.show()

def plot_roc_curve(y_test, y_pred_proba, model_name="Model"):
    """Vẽ ROC Curve."""
    fpr, tpr, _ = roc_curve(y_test, y_pred_proba)
    auc = roc_auc_score(y_test, y_pred_proba)
    
    plt.figure(figsize=(8, 6))
    plt.plot(fpr, tpr, label=f'{model_name} (AUC = {auc:.2f})')
    plt.plot([0, 1], [0, 1], 'k--')
    plt.xlabel('False Positive Rate')
    plt.ylabel('True Positive Rate')
    plt.title(f'ROC Curve - {model_name}')
    plt.legend(loc='lower right')
    plt.tight_layout()
    plt.show()

def plot_feature_importance(model, numerical_cols, categorical_cols, top_n=10):
    """
    Vẽ biểu đồ mức độ quan trọng của các đặc trưng (chỉ áp dụng cho Tree-based models).
    """
    # Lấy feature names từ preprocessor
    preprocessor = model.named_steps['preprocessor']
    
    # Tên cột số
    num_names = numerical_cols
    
    # Tên cột phân loại sau khi One-Hot
    cat_names = preprocessor.named_transformers_['cat']['onehot'].get_feature_names_out(categorical_cols)
    
    feature_names = np.r_[num_names, cat_names]
    
    # Lấy importances
    if hasattr(model.named_steps['classifier'], 'feature_importances_'):
        importances = model.named_steps['classifier'].feature_importances_
        
        # Tạo DataFrame
        feature_imp = pd.DataFrame({'feature': feature_names, 'importance': importances})
        feature_imp = feature_imp.sort_values('importance', ascending=False).head(top_n)
        
        plt.figure(figsize=(10, 6))
        sns.barplot(x='importance', y='feature', hue='feature', data=feature_imp, palette='viridis', legend=False)
        plt.title(f'Top {top_n} Feature Importance')
        plt.tight_layout()
        plt.show()
    else:
        print("Mô hình không hỗ trợ feature_importances_")
