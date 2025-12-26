<!-- @format -->

# Hotel Booking Demand

## 1. Project overview and team info

### Tổng quan dự án

Dự án này tập trung vào phân tích **nhu cầu đặt phòng khách sạn** (Hotel Booking
Demand) trong ngành du lịch - khách sạn. Mục tiêu chính là khám phá các yếu tố
ảnh hưởng đến hành vi đặt phòng của khách hàng, từ đó xây dựng các mô hình dự
báo hỗ trợ quyết định kinh doanh.

**Các mục tiêu cụ thể:**

- Phân tích **xu hướng giá phòng** (ADR - Average Daily Rate) theo mùa và loại
  khách sạn
- Nghiên cứu mối quan hệ giữa **lead time** (thời gian đặt trước) và **tỷ lệ hủy
  phòng**
- Đánh giá hiệu quả kinh doanh của các **market segment** khác nhau
- Xây dựng mô hình **dự đoán hủy phòng** (Classification)
- Xây dựng mô hình **dự đoán giá phòng** (Regression)
- **Phân khúc khách hàng** theo hành vi tiêu dùng (Clustering)

**Phương pháp nghiên cứu:**

- Phân tích thống kê mô tả (Descriptive Statistics)
- Khám phá dữ liệu (Exploratory Data Analysis - EDA)
- Machine Learning: Classification, Regression, Clustering

### Thông tin nhóm

- **Môn học:** LẬP TRÌNH CHO KHOA HỌC DỮ LIỆU
- **Giảng viên:** PHẠM TRỌNG NGHĨA
- **Giảng viên thực hành**: LÊ NHỰT NAM & NGUYỄN THANH TÌNH
- **Thành viên nhóm:**
  - LÊ XUÂN TRÍ - 23120099
  - NGUYỄN HỒ ANH TUẤN - 23120166
  - TRẦN HỮU KIM THÀNH - 23120185
- **Học kỳ:** 1 - **Năm học**: 2025-2026

## 2. Dataset source and description

### Nguồn dữ liệu

- **Nền tảng:** Kaggle
- **Tên dataset:** Hotel Booking Demand
- **Link:** https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand
- **Tác giả nghiên cứu gốc:** Nuno Antonio, Ana de Almeida, Luis Nunes (Đại học
  Porto, Bồ Đào Nha)
- **Công bố:** 2019 - Bài báo _"Hotel booking demand datasets"_ trên tạp chí
  Data in Brief
- **Giấy phép:** CC BY 4.0 (Creative Commons Attribution 4.0 International)

### Mô tả dataset

Dataset chứa thông tin chi tiết về **119,390 booking** (sau khi làm sạch còn
**87,396 records**) từ hai khách sạn ở Bồ Đào Nha trong giai đoạn **01/07/2015 -
31/08/2017**:

- **Resort Hotel (H1):** Khách sạn nghỉ dưỡng tại vùng Algarve
- **City Hotel (H2):** Khách sạn thành phố tại Lisbon

**Đặc điểm dữ liệu:**

- **Số lượng:** 87,396 bản ghi (đã xử lý)
- **Số thuộc tính:** 32 features
- **Loại dữ liệu:** Dữ liệu hoạt động thực tế từ Property Management System
  (PMS)

### Các nhóm thuộc tính chính

**1. Thông tin booking cơ bản**

- `hotel`: Loại khách sạn (Resort/City Hotel)
- `is_canceled`: Trạng thái hủy phòng (0/1)
- `lead_time`: Số ngày từ lúc đặt đến ngày nhận phòng

**2. Thời gian và lưu trú**

- `arrival_date_year`, `arrival_date_month`, `arrival_date_week_number`,
  `arrival_date_day_of_month`
- `stays_in_weekend_nights`, `stays_in_week_nights`

**3. Thông tin khách hàng**

- `adults`, `children`, `babies`: Số lượng khách
- `country`: Quốc gia xuất phát
- `customer_type`: Loại khách hàng
- `is_repeated_guest`: Khách hàng quay lại

**4. Kênh phân phối & Market**

- `market_segment`: Phân khúc thị trường (Online TA, Offline TA/TO, Direct,
  Corporate, Groups, etc.)
- `distribution_channel`: Kênh phân phối (Direct, Corporate, TA/TO, GDS)

**5. Giá và thanh toán**

- `adr`: Average Daily Rate - Giá phòng trung bình mỗi đêm
- `deposit_type`: Loại đặt cọc (No Deposit, Non Refund, Refundable)
- `meal`: Loại gói ăn

**6. Phòng và dịch vụ**

- `reserved_room_type`, `assigned_room_type`: Loại phòng đặt và được gán
- `total_of_special_requests`: Số lượng yêu cầu đặc biệt
- `required_car_parking_spaces`: Số chỗ đỗ xe

## 3. Research questions list

Dự án nghiên cứu **6 câu hỏi** được chia thành 2 nhóm chính:

### Nhóm 1: Phân tích thống kê mô tả (Questions 1-3)

**Question 1: Phân tích ADR theo mùa**

- Mức giá phòng trung bình (ADR) thay đổi như thế nào theo mùa đối với City
  Hotel và Resort Hotel?
- Sự khác biệt này gợi ý điều gì cho chiến lược tối ưu doanh thu theo từng giai
  đoạn?

**Question 2: Phân tích Lead Time**

- Lead time phân bố như thế nào theo từng kênh phân phối và phân khúc thị
  trường?
- Có mối liên hệ nào giữa lead time dài và tỷ lệ hủy phòng cao hơn không?

**Question 3: Đánh giá hiệu quả Market Segment**

- Phân khúc thị trường (Market Segment) nào mang lại hiệu quả kinh doanh tối ưu
  nhất?
- Đánh giá dựa trên 3 yếu tố: Reward (ADR cao), Risk (tỷ lệ hủy thấp), Volume
  (quy mô lớn)

### Nhóm 2: Machine Learning (Questions 4-6)

**Question 4: Dự đoán Booking Cancellation (Classification)**

- Xây dựng mô hình phân loại để dự đoán khả năng một booking sẽ bị hủy
- **Algorithms:** Logistic Regression, Decision Tree, Random Forest
- **Metrics:** Accuracy, Precision, Recall, F1-score, ROC-AUC
- **Ứng dụng:** Hỗ trợ quyết định về overbooking, deposit policy, resource
  planning

**Question 5: Dự đoán ADR (Regression)**

- Xây dựng mô hình hồi quy để dự đoán giá phòng trung bình (ADR)
- **Algorithms:** Linear Regression, Decision Tree Regressor, Random Forest
  Regressor
- **Metrics:** MAE, MSE, RMSE, R²
- **Ứng dụng:** Dynamic pricing, revenue optimization, competitive pricing
  strategy

**Question 6: Phân khúc khách hàng (Clustering)**

- Phân loại khách hàng thành các nhóm đặc trưng theo hành vi tiêu dùng
- **Algorithm:** K-Means Clustering
- **Features:** ADR (mức chi trả), Lead Time (thói quen đặt trước), Total Nights
  (thời gian lưu trú)
- **Methods:** Elbow Method, Silhouette Score
- **Ứng dụng:** Personalized marketing, targeted promotions, customer
  relationship management

## 4. Key findings summary

### Phát hiện từ Exploratory Data Analysis (EDA)

**1. Phân tích ADR và mùa vụ**

- ADR có sự biến động rõ rệt theo mùa, với giá cao nhất vào các tháng hè
  (June-August)
- Resort Hotel có ADR biến động mạnh hơn City Hotel, phản ánh đặc thù nghỉ dưỡng
  theo mùa
- City Hotel duy trì mức giá ổn định hơn quanh năm nhờ phục vụ khách công tác

**2. Lead Time và Cancellation**

- Lead time có phân phối lệch phải với nhiều booking đặt rất sớm (>300 ngày)
- Tồn tại mối tương quan dương giữa lead time dài và tỷ lệ hủy phòng cao
- Các kênh Online Travel Agent (OTA) có lead time dài hơn nhưng tỷ lệ hủy cũng
  cao hơn
- Bookings không yêu cầu deposit có nguy cơ hủy cao gấp nhiều lần

**3. Market Segment Performance**

- Online TA mang lại volume lớn nhất nhưng có risk cao (cancellation rate cao)
- Direct và Corporate segments có ADR và độ tin cậy tốt (low cancellation)
- Groups segment có ADR thấp nhưng booking size lớn và ổn định

### Kết quả Machine Learning Models

**4. Cancellation Prediction (Classification)**

- Random Forest cho kết quả tốt nhất với các features quan trọng nhất:
  - `deposit_type`: No Deposit có rủi ro hủy rất cao
  - `lead_time`: Thời gian đặt trước càng dài, rủi ro càng cao
  - `total_of_special_requests`: Càng nhiều yêu cầu đặc biệt, khả năng giữ
    booking càng cao
  - `previous_cancellations`: Lịch sử hủy phòng là chỉ báo mạnh
- Model có thể hỗ trợ hiệu quả việc ra quyết định về overbooking và deposit
  policy

**5. ADR Prediction (Regression)**

- Random Forest Regressor đạt hiệu suất tốt với R² score cao
- Yếu tố ảnh hưởng mạnh nhất đến giá:
  - `arrival_date_month`: Mùa vụ là yếu tố quan trọng nhất
  - `hotel`: Loại khách sạn (Resort vs City)
  - `reserved_room_type`: Loại phòng cao cấp
  - `market_segment` và `distribution_channel`
- Model có thể hỗ trợ dynamic pricing strategy

**6. Customer Segmentation (Clustering)**

- Phân khúc thành 3-4 nhóm khách hàng chính:
  - **Budget Short-Stay**: ADR thấp, lead time ngắn, lưu trú ngắn
  - **Premium Planners**: ADR cao, lead time dài, lưu trú vừa phải
  - **Last-Minute Guests**: ADR trung bình, lead time rất ngắn
  - **Long-Stay Value**: ADR thấp-trung bình, lưu trú dài
- Mỗi segment yêu cầu chiến lược marketing và pricing khác nhau

## 5. File structure explanation

```
LTKHDL_Final/
│
├── notebooks/                              # Jupyter notebooks theo quy trình phân tích
│   ├── 01_data_collection.ipynb           # Thu thập và mô tả dữ liệu
│   ├── 02_data_exploration.ipynb          # EDA - Khám phá và trực quan hóa dữ liệu
│   ├── 03_question_formulation.ipynb      # Xây dựng 6 câu hỏi nghiên cứu
│   ├── 04_data_analysis.ipynb             # Phân tích chi tiết và ML models
│   └── 05_project_summary.ipynb           # Tổng kết kết quả và insights
│
├── data/                                   # Thư mục chứa dữ liệu
│   ├── raw/                               # Dữ liệu gốc
│   │   └── hotel_bookings.csv             # Dataset ban đầu (119,390 records)
│   └── processed/                         # Dữ liệu đã xử lý
│       └── hotel_bookings.csv             # Dataset sau cleaning (87,396 records)
│
├── src/                                    # Python modules (source code)
│   ├── __init__.py                        # Package initialization
│   ├── utils.py                           # Utility functions
│   └── models.py                          # ML model definitions
│
├── requirements.txt                        # Python dependencies
├── .gitignore                             # Git ignore rules
└── README.md                              # Tài liệu dự án (file này)
```

### Mô tả chi tiết các notebooks

**01_data_collection.ipynb**

- Giới thiệu dataset và nguồn dữ liệu
- Mô tả 32 features và ý nghĩa
- Giải thích quy trình thu thập dữ liệu từ PMS
- Thông tin về license và quyền sử dụng

**02_data_exploration.ipynb**

- Kiểm tra cấu trúc và chất lượng dữ liệu
- Phát hiện và xử lý missing values, outliers
- Phân tích phân phối các biến quan trọng
- Trực quan hóa mối quan hệ giữa các features
- Thống kê mô tả cho từng nhóm biến

**03_question_formulation.ipynb**

- Định nghĩa rõ ràng 6 câu hỏi nghiên cứu
- Giải thích động cơ và lợi ích của mỗi câu hỏi
- Xác định stakeholders quan tâm
- Liên kết câu hỏi với các quyết định kinh doanh thực tế

**04_data_analysis.ipynb**

- Trả lời chi tiết 6 câu hỏi nghiên cứu
- Phân tích thống kê cho Questions 1-3
- Xây dựng và đánh giá ML models cho Questions 4-6
- Feature engineering và preprocessing
- Model comparison và feature importance analysis

**05_project_summary.ipynb**

- Tổng hợp insights từ tất cả các phân tích
- Đưa ra khuyến nghị cho business decisions
- Đánh giá hạn chế và điểm mạnh của dự án
- Đề xuất hướng nghiên cứu tiếp theo

## 6. How to run instructions

### Yêu cầu hệ thống

- **Python:** 3.8 trở lên (khuyến nghị Python 3.9 hoặc 3.10)
- **Jupyter Notebook** đã được cài đặt
- **RAM:** Tối thiểu 4GB (khuyến nghị 8GB để chạy ML models)
- **Dung lượng:** ~500MB cho data và outputs

### Bước 1: Chuẩn bị dữ liệu

- Dataset đã được bao gồm trong thư mục `data/raw/hotel_bookings.csv`
- Nếu chưa có, tải về từ:
  https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand
- Đặt file `hotel_bookings.csv` vào thư mục `data/raw/`

### Bước 2: Cài đặt dependencies

Cài đặt các thư viện cần thiết:

```bash
pip install -r requirements.txt
```

### Bước 3: Khởi động Jupyter Notebook

Mở terminal/command prompt tại thư mục dự án và chạy lệnh:

```bash
python -m notebook
```

Jupyter Notebook sẽ tự động mở trên trình duyệt web (thường tại địa chỉ
`http://localhost:8888`)

### Bước 4: Truy cập notebooks

Trên giao diện web của Jupyter Notebook:

1. Click vào thư mục `notebooks/`
2. Chọn notebook muốn chạy (file `.ipynb`)

### Bước 5: Chạy notebooks theo thứ tự

**Thứ tự thực hiện:**

1. **`01_data_collection.ipynb`** - Tìm hiểu về dataset và nguồn dữ liệu
2. **`02_data_exploration.ipynb`** - EDA và data cleaning (tạo file processed
   data)
3. **`03_question_formulation.ipynb`** - Đọc hiểu 6 câu hỏi nghiên cứu
4. **`04_data_analysis.ipynb`** - Phân tích và xây dựng ML models ⚠️ (notebook
   chính, mất nhiều thời gian nhất)
5. **`05_project_summary.ipynb`** - Xem tổng kết và insights

**Cách chạy từng notebook:**

- **Option 1:** Click vào từng cell và nhấn `Shift + Enter` để chạy lần lượt
- **Option 2:** Click menu `Cell > Run All` để chạy toàn bộ notebook

### Lưu ý quan trọng

- **Notebook 02** sẽ tạo file `data/processed/hotel_bookings.csv` - chạy
  notebook này trước các notebook phân tích khác
- **Notebook 04** có thể mất **5-15 phút** để chạy hoàn toàn do training nhiều
  ML models
- **Luôn chạy các cells theo thứ tự từ trên xuống dưới**
- Nếu thiếu thư viện, cài đặt trực tiếp trong notebook cell:
  `!pip install [tên_thư_viện]`

## 7. Dependencies list

Các thư viện Python cần thiết được liệt kê trong `requirements.txt`:

### Core Libraries

**pandas**

- **Mục đích:** Thao tác và phân tích dữ liệu dạng bảng
- **Sử dụng trong dự án:**
  - Đọc/ghi CSV files
  - Data cleaning và preprocessing
  - Groupby operations và aggregations
  - Feature engineering

**numpy**

- **Mục đích:** Tính toán số học và mảng đa chiều
- **Sử dụng trong dự án:**
  - Các phép toán toán học
  - Array manipulations
  - Statistical calculations
  - Hỗ trợ pandas và scikit-learn

### Visualization Libraries

**matplotlib**

- **Mục đích:** Thư viện vẽ đồ thị cơ bản
- **Sử dụng trong dự án:**
  - Line plots, bar charts, scatter plots
  - Customizing visualizations
  - Subplot layouts

**seaborn**

- **Mục đích:** Trực quan hóa thống kê nâng cao (dựa trên matplotlib)
- **Sử dụng trong dự án:**
  - Heatmaps cho correlation matrix
  - Distribution plots (histograms, KDE)
  - Box plots và violin plots
  - Count plots cho categorical data
  - Pair plots cho feature relationships

### Machine Learning Library

**scikit-learn**

- **Mục đích:** Thư viện Machine Learning toàn diện
- **Sử dụng trong dự án:**
  - **Preprocessing:** StandardScaler, LabelEncoder, OneHotEncoder
  - **Model Selection:** train_test_split, cross_validation
  - **Classification Models:** LogisticRegression, DecisionTreeClassifier,
    RandomForestClassifier
  - **Regression Models:** LinearRegression, DecisionTreeRegressor,
    RandomForestRegressor
  - **Clustering:** KMeans
  - **Metrics:** accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, mean_squared_error, r2_score, silhouette_score

### Cài đặt

Cài đặt tất cả dependencies cùng lúc:

```bash
pip install -r requirements.txt
```

Hoặc cài đặt từng thư viện riêng lẻ:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn
```

### Version compatibility

- Dự án được phát triển và test với Python 3.9+
- Các thư viện tương thích với nhau (latest stable versions)
- Nếu gặp vấn đề về compatibility, có thể chỉ định version cụ thể trong
  `requirements.txt`

---

## 8. Future Work

Các hướng phát triển tiếp theo cho dự án:

### 1. Nâng cao Machine Learning Models

**Advanced Algorithms**

- Thử nghiệm **XGBoost** và **LightGBM** cho cancellation prediction và ADR
  prediction
- Áp dụng **Neural Networks** (MLP) để so sánh với tree-based models
- Ensemble methods kết hợp nhiều models (Stacking, Voting Classifier)

**Hyperparameter Tuning**

- Sử dụng GridSearchCV hoặc RandomizedSearchCV để tối ưu parameters
- Bayesian Optimization cho efficient tuning
- Cross-validation nâng cao (Stratified K-Fold)

### 2. Feature Engineering nâng cao

**Tạo features mới**

- **Temporal features:** Day of week, weekend indicator, season categories
- **Interaction features:** Lead_time × Market_segment, ADR × Hotel_type
- **Aggregate features:** Historical booking patterns per customer
- **Ratio features:** Cancellation rate by country, ADR relative to market
  average

**Feature Selection**

- Recursive Feature Elimination (RFE)
- Feature importance analysis từ tree models
- Correlation analysis để loại bỏ multicollinearity

### 3. Time Series Analysis

**Dự báo nhu cầu theo thời gian**

- ARIMA/SARIMA models cho seasonal demand forecasting
- Prophet (Facebook) cho dự báo booking volume
- LSTM networks cho multi-step ahead prediction
- Phân tích xu hướng dài hạn và tính mùa vụ

### 4. Tích hợp External Data

**Mở rộng nguồn dữ liệu**

- **Weather data:** Ảnh hưởng của thời tiết đến booking patterns
- **Events calendar:** Festivals, conferences, holidays ảnh hưởng đến demand
- **Economic indicators:** GDP, exchange rates, tourism statistics
- **Competitor pricing:** So sánh giá với competitors trong khu vực

### 5. Deep Dive vào Customer Analytics

**Customer Lifetime Value (CLV)**

- Tính toán CLV cho từng customer segment
- Churn prediction cho repeated guests
- Recommendation system cho room types và services

**Advanced Segmentation**

- Hierarchical Clustering để tìm sub-segments
- DBSCAN cho anomaly detection trong customer behavior
- RFM Analysis (Recency, Frequency, Monetary) adaptation

### 6. Visualization & Dashboard

**Interactive Dashboards**

- Xây dựng dashboard với **Plotly Dash** hoặc **Streamlit**
- Real-time monitoring của KPIs
- Interactive filters cho dynamic exploration
- Geospatial visualization cho customer origins

### 7. Model Deployment

**Production-Ready System**

- Deploy models as REST API (Flask/FastAPI)
- Containerization với Docker
- CI/CD pipeline cho model updates
- Model monitoring và A/B testing

**Web Application**

- User interface cho revenue managers
- Prediction tool cho booking cancellation probability
- Dynamic pricing recommendation engine

### 8. Nghiên cứu chuyên sâu

**Academic Extensions**

- Causal inference analysis (không chỉ correlation)
- Fairness và bias detection trong ML models
- Explainable AI (SHAP values, LIME) cho model interpretability
- Multi-objective optimization cho pricing strategy

### 9. Data Quality & Engineering

**Cải thiện data pipeline**

- Automated data validation và quality checks
- Handling concept drift trong production
- Data versioning và experiment tracking (MLflow, DVC)
- Scalable data processing với PySpark cho datasets lớn hơn

---

**Ghi chú:** Các hướng phát triển trên được sắp xếp theo thứ tự ưu tiên và độ
phức tạp. Có thể chọn một hoặc nhiều hướng tùy theo mục tiêu và resources có
sẵn.
