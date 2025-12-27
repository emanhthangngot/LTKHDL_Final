# Hotel Booking Demand

## 1. Tổng quan dự án và thông tin nhóm

### 1.1. Tổng quan dự án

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

### 1.2. Thông tin nhóm

- **Môn học:** Lập trình cho khoa học dữ liệu
- **Giảng viên lý thuyết:** Phạm Trọng Nghĩa
- **Giảng viên thực hành**: Lê Nhựt Nam & Nguyễn Thanh Tình
- **Thành viên nhóm:**
  - Lê Xuân Trí - 23120099
  - Trần Hữu Kim Thành - 23120166
  - Nguyễn Hồ Anh Tuấn - 23120185
- **Học kỳ:** 1 - **Năm học**: 2025-2026

## 2. Nguồn dữ liệu và mô tả

### 2.1. Nguồn dữ liệu

- **Nền tảng:** Kaggle
- **Tên dataset:** Hotel Booking Demand
- **Link:** https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand
- **Tác giả nghiên cứu gốc:** Nuno Antonio, Ana de Almeida, Luis Nunes (Đại học
  Porto, Bồ Đào Nha)
- **Công bố:** 2019 - Bài báo _"Hotel booking demand datasets"_ (https://www.sciencedirect.com/science/article/pii/S2352340918315191) trên tạp chí
  Data in Brief
- **Giấy phép:** CC BY 4.0 (Creative Commons Attribution 4.0 International)

### 2.2. Mô tả dataset

Dataset chứa thông tin chi tiết về **119,390 booking** từ hai khách sạn ở Bồ Đào Nha trong giai đoạn **01/07/2015 -
31/08/2017**:

- **Resort Hotel (H1):** Khách sạn nghỉ dưỡng tại vùng Algarve
- **City Hotel (H2):** Khách sạn thành phố tại Lisbon

**Đặc điểm dữ liệu:**

- **Số thuộc tính:** 32 features
- **Loại dữ liệu:** Dữ liệu hoạt động thực tế từ Property Management System
  (PMS)

### 2.3. Các nhóm thuộc tính chính

**1. Thông tin booking cơ bản**

- `hotel`: Loại khách sạn (Resort/City Hotel)
- `is_canceled`: Trạng thái hủy phòng (0/1)
- `lead_time`: Số ngày từ lúc đặt đến ngày nhận phòng

**2. Thời gian và lưu trú**

- `arrival_date_year`, `arrival_date_month`, `arrival_date_week_number`,
  `arrival_date_day_of_month`
- `stays_in_weekend_nights`, `stays_in_week_nights`

**3. Thông tin khách hàng**

- `adults`, `children`, `babies`: Số lượng người lớn, trẻ em, trẻ sơ sinh
- `country`: Quốc tịch
- `customer_type`: Loại khách hàng
- `is_repeated_guest`: Khách hàng quay lại

**4. Kênh phân phối & Phân khúc thị trường**

- `market_segment`: Phân khúc thị trường 
- `distribution_channel`: Kênh phân phối

**5. Loại hình đặt cọc và giá cả**

- `adr`: Average Daily Rate - Giá phòng trung bình mỗi đêm
- `deposit_type`: Loại đặt cọc (No Deposit, Non Refund, Refundable)
- `meal`: Loại gói ăn đặt trước

**6. Phòng và dịch vụ**

- `reserved_room_type`, `assigned_room_type`: Loại phòng đặt và được gán
- `total_of_special_requests`: Số lượng yêu cầu đặc biệt
- `required_car_parking_spaces`: Số chỗ đỗ xe

## 3. Danh sách các câu hỏi nghiên cứu

Đồ án gồm **6 câu hỏi nghiên cứu** được chia thành 2 nhóm chính:

### 3.1. Nhóm 1: Phân tích thống kê mô tả (Câu hỏi 1 - 3)

**Câu hỏi 1: Phân tích ADR theo mùa**

- Mức giá phòng trung bình (ADR) thay đổi như thế nào theo mùa đối với City
  Hotel và Resort Hotel?
- Sự khác biệt này gợi ý điều gì cho chiến lược tối ưu doanh thu theo từng giai
  đoạn?

**Câu hỏi 2: Phân tích Lead Time**

- Lead time phân bố như thế nào theo từng kênh phân phối và phân khúc thị
  trường?
- Có mối liên hệ nào giữa lead time dài và tỷ lệ hủy phòng cao hơn không?

**Câu hỏi 3: Đánh giá hiệu quả Market Segment**

- Phân khúc thị trường (Market Segment) nào mang lại hiệu quả kinh doanh tối ưu
  nhất?
- Đánh giá dựa trên 3 yếu tố: Reward (ADR cao), Risk (tỷ lệ hủy thấp), Volume
  (quy mô lớn)

### 3.2. Nhóm 2: Machine Learning (Câu hỏi 4 - 6)

**Câu hỏi 4: Dự đoán Booking Cancellation (Classification)**

- Xây dựng mô hình phân loại để dự đoán khả năng một booking sẽ bị hủy
- **Algorithms:** Logistic Regression, Decision Tree, Random Forest
- **Metrics:** Accuracy, Precision, Recall, F1-score, ROC-AUC
- **Ứng dụng:** Hỗ trợ quyết định về overbooking, deposit policy, resource
  planning

**Câu hỏi 5: Dự đoán ADR (Regression)**

- Xây dựng mô hình hồi quy để dự đoán giá phòng trung bình (ADR)
- **Algorithms:** Linear Regression, Decision Tree Regressor, Random Forest
  Regressor
- **Metrics:** MAE, MSE, RMSE, R²
- **Ứng dụng:** Dynamic pricing, revenue optimization, competitive pricing
  strategy

**Câu hỏi 6: Phân loại khách hàng (Clustering)**

- Phân loại khách hàng thành các nhóm đặc trưng theo hành vi tiêu dùng
- **Algorithm:** K-Means Clustering
- **Features:** ADR (mức chi trả), Lead Time (thói quen đặt trước), Total Nights
  (thời gian lưu trú)
- **Methods:** Elbow Method, Silhouette Score
- **Ứng dụng:** Personalized marketing, targeted promotions, customer
  relationship management

## 4. Tổng quan các phát hiện chính 

### 4.1. Phát hiện từ quá trình phân tích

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

### 4.2. Phát hiện từ kết quả của các Machine Learning Models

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

- Phân khúc thành 4 nhóm khách hàng chính:
  - **Budget Short-Stay**: ADR thấp, lead time ngắn, lưu trú ngắn
  - **Premium Planners**: ADR cao, lead time dài, lưu trú vừa phải
  - **Last-Minute Guests**: ADR trung bình, lead time rất ngắn
  - **Long-Stay Value**: ADR thấp-trung bình, lưu trú dài
- Mỗi segment yêu cầu chiến lược marketing và pricing khác nhau

## 5. Giải thích cấu trúc thư mục trên GitHub 

```
LTKHDL_Final/
│
├── notebooks/                              # Jupyter notebooks theo quy trình phân tích
│   ├── 01_data_collection.ipynb           # Mô tả quá trình thu thập dữ liệu
│   ├── 02_data_exploration.ipynb          # EDA - Khám phá và trực quan hóa dữ liệu
│   ├── 03_question_formulation.ipynb      # Xây dựng 6 câu hỏi nghiên cứu
│   ├── 04_data_analysis.ipynb             # Phân tích chi tiết các câu hỏi trong notebook 3
│   └── 05_project_summary.ipynb           # Tổng kết kết quả và insights
│
├── data/                                   # Thư mục chứa dữ liệu
│   ├── raw/                               # Dữ liệu gốc
│   │   └── hotel_bookings.csv             # Dataset ban đầu (119,390 records)
│   └── processed/                         # Dữ liệu đã xử lý thô
│       └── hotel_bookings_cleaned.csv     # Dataset sau cleaning 
│
├── src/                                    # Python modules (source code)
│   ├── __init__.py                        # Package initialization
│   ├── utils.py                           # Utility functions (nếu có)
│   └── models.py                          # ML functions (nếu có)
│
├── requirements.txt                        # Python dependencies
├── .gitignore                             # Git ignore rules
└── README.md                              # Tài liệu mô tả đồ án (file này)
```

### 5.1. Mô tả sơ lược các notebooks

**01_data_collection.ipynb**

- Giới thiệu dataset và nguồn dữ liệu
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
- Giải thích động lực và lợi ích của mỗi câu hỏi
- Xác định các bên quan tâm
- Liên kết câu hỏi với các quyết định kinh doanh thực tế

**04_data_analysis.ipynb**

- Trả lời chi tiết 6 câu hỏi nghiên cứu
- Phân tích thống kê cho Câu hỏi 1 - 3
- Xây dựng và đánh giá các mô hình học máy cho Questions 4-6

**05_project_summary.ipynb**

- Tổng hợp insights từ tất cả các phân tích
- Đánh giá hạn chế của đồ án
- Đề xuất hướng nghiên cứu tiếp theo
- Phản tư của từng thành viên

## 6. Hướng dẫn cách chạy đồ án

### 6.1. Yêu cầu hệ thống

- **Python:** 3.8 trở lên (khuyến nghị Python 3.9 hoặc 3.10)
- **Jupyter Notebook** đã được cài đặt
- **Dung lượng:** ~50MB cho data và outputs

### 6.2. Bước 1: Truy cập repository GitHub của đồ án

1. Trong thư mục nộp bài, mở file **`repository.txt`**
2. File này chứa **đường dẫn GitHub repository chính thức của đồ án**
3. Truy cập đường link này bằng trình duyệt để xem source code của toàn bộ dự án

```
https://github.com/emanhthangngot/LTKHDL_Final
```

### 6.3. Bước 2: Clone repository về máy

Tại thư mục muốn lưu project, mở Terminal / Command Prompt và chạy:

```bash
git clone https://github.com/emanhthangngot/LTKHDL_Final.git
```

Sau đó di chuyển vào thư mục dự án: `cd LTKHDL_Final`

### 6.2. Bước 3: Chuẩn bị dữ liệu

- Dataset đã được bao gồm trong thư mục `data/raw/hotel_bookings.csv`
- Nếu chưa có, tải về từ:
  https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand
- Đặt file `hotel_bookings.csv` vào thư mục `data/raw/`

### 6.3. Bước 4: Cài đặt dependencies

Cài đặt các thư viện cần thiết:

```bash
pip install -r requirements.txt
```

### 6.4. Bước 5: Khởi động Jupyter Notebook

Mở terminal/command prompt tại thư mục dự án và chạy lệnh:

```bash
python -m notebook
```

Jupyter Notebook sẽ tự động mở trên trình duyệt web

### 6.5. Bước 6: Truy cập notebooks

Trên giao diện web của Jupyter Notebook:

1. Click vào thư mục `notebooks/`
2. Chọn notebook muốn chạy (file `.ipynb`)

### 6.6. Bước 7: Chạy notebooks theo thứ tự

**Thứ tự thực hiện:**

1. **`01_data_collection.ipynb`** - Tìm hiểu về dataset và nguồn dữ liệu
2. **`02_data_exploration.ipynb`** - EDA và data cleaning (tạo file processed
   data)
3. **`03_question_formulation.ipynb`** - Đọc hiểu 6 câu hỏi nghiên cứu
4. **`04_data_analysis.ipynb`** - Phân tích và xây dựng ML models
5. **`05_project_summary.ipynb`** - Xem tổng kết và insights

**Cách chạy từng notebook:**

- **Option 1:** Click vào từng cell và nhấn `Ctrl + Enter` để chạy lần lượt từng cell một.
- **Option 2:** Click menu `Kernel > Restart Kernel and Run All Cells...` để chạy toàn bộ notebook.

### 6.7. Lưu ý quan trọng

- **Notebook 02** sẽ tạo file `data/processed/hotel_bookings_cleaned.csv` - chạy
  notebook này trước các notebook phân tích khác
- **Notebook 04** có thể mất **5 - 10 phút** để chạy hoàn toàn do training nhiều
  ML models
- **Luôn chạy các cells theo thứ tự từ trên xuống dưới**
- Nếu thiếu thư viện, cài đặt trực tiếp trong notebook cell:
  `!pip install [tên_thư_viện]`

## 7. Danh sách dependencies 

Các thư viện Python cần thiết được liệt kê trong `requirements.txt`:

### 7.1. Core Libraries

**pandas**

- **Mục đích:** Thao tác và phân tích dữ liệu dạng bảng
- **Sử dụng trong đồ án:**
  - Đọc/ghi CSV files
  - Data cleaning và preprocessing
  - Groupby operations và aggregations
  - Feature engineering

**numpy**

- **Mục đích:** Tính toán số học và mảng đa chiều
- **Sử dụng trong đồ án:**
  - Các phép toán toán học
  - Array manipulations
  - Statistical calculations
  - Hỗ trợ pandas và scikit-learn

### 7.2. Visualization Libraries

**matplotlib**

- **Mục đích:** Thư viện vẽ đồ thị cơ bản
- **Sử dụng trong đồ án:**
  - Line plots, bar charts, scatter plots
  - Customizing visualizations
  - Subplot layouts

**seaborn**

- **Mục đích:** Trực quan hóa thống kê nâng cao 
- **Sử dụng trong đồ án:**
  - Heatmaps cho correlation matrix
  - Distribution plots (histograms, KDE)
  - Box plots 
  - Count plots cho categorical data
  - Pair plots cho feature relationships

### 7.3. Machine Learning Library

**scikit-learn**

- **Mục đích:** Thư viện Machine Learning toàn diện
- **Sử dụng trong đồ án:**
  - **Preprocessing:** StandardScaler, LabelEncoder, OneHotEncoder
  - **Model Selection:** train_test_split, cross_validation
  - **Classification Models:** LogisticRegression, DecisionTreeClassifier,
    RandomForestClassifier
  - **Regression Models:** LinearRegression, DecisionTreeRegressor,
    RandomForestRegressor
  - **Clustering:** KMeans
  - **Metrics:** accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, mean_squared_error, r2_score, silhouette_score

### 7.4. Cài đặt

Cài đặt tất cả dependencies cùng lúc:

```bash
pip install -r requirements.txt
```

Hoặc cài đặt từng thư viện riêng lẻ:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn
```

### 7.5. Version compatibility

- Dự án được phát triển và test với Python 3.9+
- Các thư viện tương thích với nhau (latest stable versions)
- Nếu gặp vấn đề về compatibility, có thể chỉ định version cụ thể trong
  `requirements.txt`
  