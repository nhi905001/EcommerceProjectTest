# Saucedemo Test Automation Project

Dự án test automation cho website https://www.saucedemo.com/ sử dụng Python, Selenium và Pytest.

## 📋 Mục Lục

- [Tổng Quan](#tổng-quan)
- [Cấu Trúc Dự Án](#cấu-trúc-dự-án)
- [Yêu Cầu Hệ Thống](#yêu-cầu-hệ-thống)
- [Cài Đặt](#cài-đặt)
- [Chạy Test](#chạy-test)
- [Các Tính Năng Được Test](#các-tính-năng-được-test)
- [Báo Cáo Test](#báo-cáo-test)
- [Troubleshooting](#troubleshooting)

## 🎯 Tổng Quan

Dự án này thực hiện kiểm thử tự động các tính năng chính của website Saucedemo, bao gồm:

- ✅ Đăng nhập (Login)
- ✅ Thêm sản phẩm vào giỏ hàng
- ✅ Xóa sản phẩm khỏi giỏ hàng
- ✅ Sắp xếp sản phẩm
- ✅ Quy trình thanh toán (Checkout)

## 📁 Cấu Trúc Dự Án

```
NguyenVuHuy/
├── pages/                      # Page Object Model
│   ├── __init__.py
│   ├── base_page.py           # Base class cho tất cả page objects
│   ├── login_page.py          # Page object cho trang đăng nhập
│   ├── products_page.py       # Page object cho trang sản phẩm
│   ├── cart_page.py           # Page object cho trang giỏ hàng
│   └── checkout_page.py       # Page object cho trang thanh toán
├── tests/                      # Test cases
│   ├── __init__.py
│   ├── test_login.py          # Tests cho đăng nhập
│   ├── test_add_to_cart.py    # Tests cho thêm vào giỏ hàng
│   ├── test_remove_from_cart.py # Tests cho xóa khỏi giỏ hàng
│   ├── test_product_sorting.py  # Tests cho sắp xếp sản phẩm
│   └── test_checkout.py       # Tests cho quy trình thanh toán
├── reports/                    # Thư mục chứa báo cáo HTML (tự động tạo)
├── conftest.py                # Pytest fixtures và configuration
├── pytest.ini                 # Pytest configuration
├── requirements.txt           # Python dependencies
└── README.md                  # Tài liệu này
```

## 💻 Yêu Cầu Hệ Thống

- Python 3.8 trở lên
- Google Chrome (phiên bản mới nhất)
- Kết nối Internet

## 🚀 Cài Đặt

### 1. Clone hoặc tải project về máy

```bash
cd NguyenVuHuy
```

### 2. Tạo môi trường ảo (khuyến nghị)

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Cài đặt dependencies

```bash
pip install -r requirements.txt
```

## 🧪 Chạy Test

### Chạy tất cả test cases

```bash
pytest
```

### Chạy test theo nhóm chức năng

**Test đăng nhập:**

```bash
pytest -m login
```

**Test giỏ hàng:**

```bash
pytest -m cart
```

**Test sắp xếp sản phẩm:**

```bash
pytest -m sorting
```

**Test checkout:**

```bash
pytest -m checkout
```

**Chỉ chạy smoke tests:**

```bash
pytest -m smoke
```

### Chạy test từ một file cụ thể

```bash
pytest tests/test_login.py
```

### Chạy một test case cụ thể

```bash
pytest tests/test_login.py::TestLogin::test_successful_login_with_valid_credentials
```

### Chạy test với report chi tiết

```bash
pytest -v --html=reports/report.html --self-contained-html
```

### Chạy test ở chế độ headless (không hiển thị browser)

Mở file `conftest.py` và bỏ comment dòng:

```python
chrome_options.add_argument("--headless")
```

## 📝 Các Tính Năng Được Test

### 1. Login Functionality (test_login.py)

- ✅ Đăng nhập thành công với thông tin hợp lệ
- ✅ Đăng nhập thất bại với username hợp lệ, password không hợp lệ
- ✅ Đăng nhập thất bại với username không hợp lệ, password hợp lệ
- ✅ Đăng nhập thất bại với cả hai không hợp lệ
- ✅ Đăng nhập với username trống
- ✅ Đăng nhập với password trống
- ✅ Đăng nhập với cả hai trống
- ✅ Đăng nhập với tài khoản bị khóa

### 2. Add to Cart (test_add_to_cart.py)

- ✅ Thêm một sản phẩm vào giỏ hàng
- ✅ Xác minh số lượng trên badge giỏ hàng
- ✅ Kiểm tra sản phẩm hiển thị trong trang giỏ hàng
- ✅ Thêm nhiều sản phẩm khác nhau
- ✅ Thêm tất cả sản phẩm

### 3. Remove from Cart (test_remove_from_cart.py)

- ✅ Xóa sản phẩm từ trang giỏ hàng
- ✅ Xác minh cart badge được cập nhật
- ✅ Xóa sản phẩm từ trang danh mục
- ✅ Xóa nhiều sản phẩm
- ✅ Xóa và thêm lại cùng một sản phẩm

### 4. Product Sorting (test_product_sorting.py)

- ✅ Sắp xếp theo tên A-Z
- ✅ Sắp xếp theo tên Z-A
- ✅ Sắp xếp theo giá thấp đến cao
- ✅ Sắp xếp theo giá cao đến thấp
- ✅ Kiểm tra sắp xếp không ảnh hưởng giỏ hàng
- ✅ Chuyển đổi giữa các tùy chọn sắp xếp

### 5. Checkout Process (test_checkout.py)

- ✅ Hoàn tất checkout với một sản phẩm
- ✅ Hoàn tất checkout với nhiều sản phẩm
- ✅ Xác minh tính toán giá trên trang overview
- ✅ Checkout với First Name trống
- ✅ Checkout với Last Name trống
- ✅ Checkout với Postal Code trống
- ✅ Checkout với tất cả fields trống
- ✅ Hủy bỏ checkout
- ✅ Quay lại trang sản phẩm sau khi hoàn tất

## 📊 Báo Cáo Test

Sau khi chạy test, báo cáo HTML sẽ được tạo tự động tại:

```
reports/report.html
```

Mở file này bằng trình duyệt để xem báo cáo chi tiết với:

- Tổng số test cases
- Số lượng pass/fail
- Thời gian thực thi
- Chi tiết lỗi (nếu có)

## 👤 Thông Tin Đăng Nhập

Website: https://www.saucedemo.com/

**Tài khoản test hợp lệ:**

- Username: `standard_user`
- Password: `secret_sauce`

**Các username khác:**

- `locked_out_user` - Tài khoản bị khóa
- `problem_user` - Có vấn đề về sản phẩm
- `performance_glitch_user` - Có độ trễ performance
- `error_user` - Gây ra lỗi
- `visual_user` - Có vấn đề về UI

Password cho tất cả: `secret_sauce`

## 🛠️ Công Nghệ Sử Dụng

- **Python** - Ngôn ngữ lập trình
- **Selenium WebDriver** - Automation framework
- **Pytest** - Testing framework
- **Page Object Model** - Design pattern
- **Selenium Manager** - Tự động quản lý ChromeDriver (built-in)

## 📌 Lưu Ý

1. Đảm bảo Chrome browser đã được cài đặt
2. Kết nối internet ổn định khi chạy test
3. WebDriver Manager sẽ tự động tải ChromeDriver phù hợp với phiên bản Chrome
4. Có thể điều chỉnh implicit wait timeout trong `conftest.py` nếu cần

## 🐛 Troubleshooting

### Các Lỗi Thường Gặp

**📘 Xem chi tiết đầy đủ trong file `TROUBLESHOOTING.md`**

**Lỗi: WinError 193 - ChromeDriver**

```bash
# ĐÃ SỬA: Dự án sử dụng Selenium Manager (không cần WebDriver Manager)
# Nếu vẫn gặp lỗi, xóa cache và chạy lại:
rmdir /s /q %USERPROFILE%\.wdm  # Windows
rm -rf ~/.wdm  # Mac/Linux
pytest
```

**Lỗi: pytest not recognized**

```bash
# Activate virtual environment trước:
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux
pytest
```

**Lỗi: Element not found**

- Kiểm tra kết nối internet
- Tăng implicit wait timeout trong conftest.py
- Kiểm tra xem website có thay đổi cấu trúc không

**Test chạy chậm**

- Bật chế độ headless trong conftest.py
- Giảm implicit wait timeout

**Xem thêm các lỗi khác trong `TROUBLESHOOTING.md`**

## 📞 Hỗ Trợ

Nếu gặp vấn đề, vui lòng:

1. Kiểm tra lại các bước cài đặt
2. Đảm bảo tất cả dependencies đã được cài đặt
3. Kiểm tra version Python và Chrome
4. Xem log chi tiết trong terminal

## 📈 Kết Quả Mong Đợi

Khi chạy đầy đủ test suite, bạn sẽ thấy:

- **Tổng số test cases**: ~40+ tests
- **Thời gian chạy**: ~5-10 phút (tùy thuộc vào máy và mạng)
- **Expected pass rate**: 100% (nếu website hoạt động bình thường)

---

**Tác giả**: Nguyen Vu Huy  
**Ngày tạo**: November 2025  
**Version**: 1.0.0
