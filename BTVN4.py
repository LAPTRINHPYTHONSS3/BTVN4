# Hệ thống Kiosk Nhập liệu Nhân sự Số
for i in range(1, 4):
    print(f"\n--- Nhập thông tin nhân sự thứ {i} ---")
    ma_nv = input("Nhập mã nhân viên: ")
    ho_ten = input("Nhập họ và tên: ")
    phong_ban = input("Nhập phòng ban: ")

    # Xử lý bẫy dữ liệu: .strip() xóa khoảng trắng ở 2 đầu
    if not ma_nv.strip() or not ho_ten.strip():
        print("❌ Cảnh báo: Mã nhân viên hoặc Họ tên không được để trống!")
    else:
        # In phiếu hồ sơ khi dữ liệu hợp lệ
        print("-" * 30)
        print("PHIẾU HỒ SƠ ĐIỆN TỬ")
        print(f"Mã NV    : {ma_nv.strip()}")
        print(f"Họ và tên: {ho_ten.strip()}")
        print(f"Phòng ban: {phong_ban.strip() if phong_ban.strip() else 'Chưa xác định'}")
        print("-" * 30)

print("\nĐã hoàn tất nhập liệu cho 3 nhân sự.")