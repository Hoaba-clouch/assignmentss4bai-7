# Course Management API

Đây là một API đơn giản được xây dựng bằng FastAPI để quản lý danh sách các khóa học. API này cho phép người dùng xem toàn bộ danh sách khóa học, lọc các khóa học theo hình thức học hoặc nhóm, và xem chi tiết một khóa học cụ thể.

## Tính năng

*   **Lấy danh sách khóa học**: Xem toàn bộ các khóa học có sẵn.
*   **Lọc khóa học**: Lọc các khóa học dựa trên các tiêu chí như hình thức học (`online`/`offline`) và nhóm khóa học (`backend`/`frontend`).
*   **Xem chi tiết khóa học**: Truy xuất thông tin chi tiết của một khóa học bằng ID của nó.

## Cài đặt và Chạy chương trình

Để chạy ứng dụng này, bạn cần cài đặt Python (phiên bản 3.7+ được khuyến nghị) và các thư viện cần thiết.

### 1. Cài đặt môi trường

Clone repository này hoặc tạo các file `main.py` và `README.md` thủ công.

### 2. Cài đặt thư viện

Sử dụng `pip` để cài đặt FastAPI và Uvicorn:

```bash
pip install "fastapi[all]" uvicorn
```

### 3. Chạy ứng dụng

Mở terminal trong thư mục chứa file `main.py` và chạy lệnh sau:

```bash
uvicorn main:app --reload
```

*   `main`: Tên của file Python (ví dụ: `main.py`).
*   `app`: Tên của đối tượng `FastAPI` đã khởi tạo trong file `main.py`.
*   `--reload`: Tự động tải lại server khi có thay đổi trong mã nguồn (hữu ích cho việc phát triển).

Sau khi chạy thành công, bạn sẽ thấy thông báo server đang chạy tại một địa chỉ, ví dụ: `http://127.0.0.1:8000`.

## Sử dụng API

Bạn có thể truy cập tài liệu API tương tác bằng Swagger UI tại:

*   **Swagger UI**: `http://127.0.0.1:8000/docs`

Dưới đây là các endpoints được hỗ trợ:

### 1. GET /courses

*   **Mô tả**: Trả về toàn bộ danh sách khóa học.
*   **Ví dụ Response**:
    ```json
    {
      "message": "Lấy danh sách khóa học thành công",
      "data": [
        {
          "id": 1,
          "name": "Python Basic",
          "category": "backend",
          "price": 3000000,
          "mode": "online"
        }
      ]
    }
    ```

### 2. GET /courses/search

*   **Mô tả**: Lọc khóa học theo hình thức (`mode`) hoặc nhóm (`category`). Có thể kết hợp cả hai.
*   **Query Parameters**:
    *   `mode` (string, optional): "online" hoặc "offline"
    *   `category` (string, optional): "backend" hoặc "frontend"
*   **Ví dụ Request**:
    *   `GET /courses/search?mode=online`
    *   `GET /courses/search?category=backend`
    *   `GET /courses/search?mode=online&category=frontend`
*   **Ví dụ Response (cho `/courses/search?mode=online`)**:
    ```json
    {
      "message": "Lấy danh sách khóa học thành công",
      "data": [
        {
          "id": 1,
          "name": "Python Basic",
          "category": "backend",
          "price": 3000000,
          "mode": "online"
        },
        {
          "id": 3,
          "name": "Web Frontend",
          "category": "frontend",
          "price": 4000000,
          "mode": "online"
        }
      ]
    }
    ```

### 3. GET /courses/{course_id}

*   **Mô tả**: Lấy chi tiết một khóa học dựa trên ID.
*   **Path Parameter**:
    *   `course_id` (integer, required): ID của khóa học.
*   **Ví dụ Request**:
    *   `GET /courses/1`
*   **Ví dụ Response (tìm thấy)**:
    ```json
    {
      "message": "Tìm thấy khóa học",
      "data": {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
      }
    }
    ```
*   **Ví dụ Response (không tìm thấy)**:
    ```json
    {
      "message": "Không tìm thấy khóa học"
    }
    ```
