# PHÂN TÍCH THỊ TRƯỜNG – TradingView Display Demo

## Phạm vi bản thử nghiệm 0.1.0
- Hiển thị TradingView Advanced Chart widget trong ứng dụng.
- Chọn nhóm Crypto, Forex, Cổ phiếu, Chỉ số, Hàng hóa/Năng lượng, ETF.
- Nhập mã TradingView theo dạng `EXCHANGE:SYMBOL`, chọn khung thời gian và giao diện sáng/tối.
- Không có backend, không tải/cào dữ liệu TradingView, không đăng nhập thay người dùng, không phân tích AI, không BUY/SELL, không API Key.

## Lưu ý về nguồn dữ liệu
Ứng dụng dùng TradingView Advanced Chart Widget được nhúng theo tài liệu chính thức. Danh sách nhóm thị trường chỉ là các mã mẫu để chọn nhanh; không đảm bảo mọi mã đều có dữ liệu miễn phí hoặc có sẵn ở mọi khu vực. Người dùng có thể nhập mã khác theo định dạng TradingView. Một số thị trường/dữ liệu có thể bị giới hạn bởi nhà cung cấp hoặc gói dịch vụ.

## Windows – tạo EXE
Yêu cầu: Windows 10/11 64-bit, Python 3.11 hoặc 3.12, kết nối Internet.
1. Giải nén toàn bộ thư mục dự án.
2. Mở `windows\\build_windows.bat`.
3. File đầu ra: `dist\\PHAN_TICH_THI_TRUONG.exe`.

PyInstaller không phải công cụ cross-compiler; phải build EXE trên Windows. Máy Windows đích cần truy cập Internet để tải widget TradingView.

## Android – tạo APK
Yêu cầu: Android Studio bản ổn định, JDK 17, Android SDK Platform 35, kết nối Internet.
1. Mở thư mục `android` bằng Android Studio.
2. Chờ Gradle Sync và cài SDK Platform 35 nếu Android Studio yêu cầu.
3. Chọn Build > Build Bundle(s) / APK(s) > Build APK(s).
4. APK debug thường nằm tại `android/app/build/outputs/apk/debug/app-debug.apk`.

Có thể cài APK debug lên thiết bị thử nghiệm. Phát hành rộng rãi cần cấu hình ký số release riêng.

## Chạy thử giao diện web
Mở `index.html` bằng trình duyệt hiện đại có Internet. Nếu widget không tải, kiểm tra mạng, DNS, trình chặn quảng cáo, chính sách WebView hoặc tình trạng dịch vụ TradingView.

## Cấu trúc
- `index.html`: giao diện dùng chung và widget TradingView.
- `windows/main.py`: vỏ ứng dụng desktop Qt WebEngine.
- `windows/build_windows.bat`: script build EXE trên Windows.
- `android/`: dự án Android Kotlin + Jetpack Compose + WebViewAssetLoader.

## Giới hạn và minh bạch
Đây là ứng dụng hiển thị widget, không phải ứng dụng chính thức của TradingView. Dữ liệu và quyền truy cập do TradingView quyết định. Ứng dụng không sao chép hay cung cấp feed dữ liệu độc lập. Hãy giữ nguyên liên kết/nhãn ghi công TradingView trong widget.
