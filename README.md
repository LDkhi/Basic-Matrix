# Basic-Matrix / Ứng dụng Hỗ trợ Tính toán Ma trận Cơ bản

Repo này là dự án cá nhân của Lê Duy Khôi-B26DCCN335, lập trình về tính toán ma trận cơ bản như hạng, định thức, ma trận chuyển vị và ma trận nghịch đảo

## Tính năng

- **Phép toán ma trận cốt lõi:** Hỗ trợ tính ma trận chuyển vị ($A^T$), tìm hạng của ma trận, tính định thức và kiểm tra tính khả nghịch.
- **Giao diện trực quan (`gui.py`):** Nhập liệu dạng lưới (*Grid*), hiển thị kết quả rõ ràng và xử lý tự động các trường hợp ngoại lệ (ma trận không vuông, ma trận suy biến, dữ liệu nhập sai định dạng).

## Công nghệ sử dụng

- **Ngôn ngữ:** Python 3
- **Giao diện (GUI):** Tkinter / `ttk`

## Cài đặt và Chạy ứng dụng

### Yêu cầu hệ thống
- Đã cài đặt **Python 3.x** trên máy tính.
- Dự án chỉ sử dụng thư viện chuẩn của Python (`tkinter`), không yêu cầu cài đặt thêm thư viện ngoài.

### Các bước thực hiện

1. **Tải mã nguồn (Clone repository):**
   ```bash
   git clone https://github.com/LDkhi/Basic-Matrix.git
   cd Basic-Matrix
   ```

   > **Lưu ý cho người dùng Linux (Ubuntu/Debian):** Nếu máy bạn chưa có sẵn `tkinter`, hãy cài đặt bằng lệnh:
   > ```bash
   > sudo apt-get install python3-tk
   > ```

2. **Chạy ứng dụng:**
   ```bash
   python gui.py
   ```
   *(Hoặc `python3 gui.py` tùy vào cấu hình môi trường của bạn)*
