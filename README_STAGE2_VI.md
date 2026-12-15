# Giai đoạn 2 – Build EXE và APK tự động

Đã bổ sung workflow `.github/workflows/build-release.yml` để tạo hai gói thử nghiệm trên runner phù hợp:

- Windows runner: `PHAN_TICH_THI_TRUONG.exe` (Windows x64).
- Ubuntu runner + Android SDK: `app-debug.apk` (APK debug để cài thử).

## Cách lấy hai file

1. Tạo một repository GitHub và tải toàn bộ thư mục dự án này lên.
2. Mở tab **Actions**.
3. Chọn **Build Windows EXE and Android APK**.
4. Chọn **Run workflow** và chờ cả hai job hoàn tất.
5. Tải hai artifact `PHAN_TICH_THI_TRUONG-Windows-EXE` và `PHAN_TICH_THI_TRUONG-Android-APK` ở trang kết quả chạy workflow.

Workflow cũng chạy khi push một tag bắt đầu bằng `v`, ví dụ `v0.1.0`.

## Kiểm tra mã nguồn cục bộ

Chạy:

```bash
python tests/check_project.py
```

## Phạm vi bản thử nghiệm

Ứng dụng chỉ nhúng TradingView Advanced Chart Widget; không crawl dữ liệu, không đăng nhập hộ, không phát tín hiệu BUY/SELL và không yêu cầu API Key. Cần Internet để tải widget. APK trong workflow là bản debug phục vụ thử nghiệm, không phải bản phát hành Play Store.
