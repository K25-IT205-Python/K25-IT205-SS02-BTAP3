# Phân tích Input/Output:
# Input: Họ và tên bệnh nhân (str). Tuổi bệnh nhân (int).
# Output: Phiếu khám bệnh điện tử gồm: Tên, Tuổi, Kết quả phân luồng.
# Hoặc thông báo lỗi nếu dữ liệu không hợp lệ.
# Giải pháp: Kiểm tra dữ liệu đầu vào trước khi phân luồng:
#             - Nếu tên bị bỏ trống hoặc chỉ toàn khoảng trắng → báo lỗi.
#             - Nếu tuổi < 0 hoặc > 150 → báo lỗi.
#         Nếu dữ liệu hợp lệ → áp dụng cấu trúc if-elif-else để phân loại:
#             - Tuổi < 6 → Ưu tiên bệnh nhi.
#             - Tuổi ≥ 80 → Ưu tiên người cao tuổi.
#             - Tuổi từ 6 đến 79 → Khám thường.

print("--- HỆ THỐNG PHÂN LUỒN BỆNH NHÂM")
patient_name = input("Nhập họ tên bệnh nhân :")
patient_age = int(input("Nhập tuổi bệnh nhân :"))   
# Kiểm tra tính hợp lệ của dữ liệu đầu vào
if not patient_name.strip():
    print("Lỗi: Tên bệnh nhân không được để trống.") 
elif patient_age < 0 or patient_age > 150:
    print(" Tuổi bệnh nhân phải từ 0 đến 150!!!!")
else:
    # Phân luồng bệnh nhân dựa trên tuổi
    if patient_age < 6:
        print(f"Phiếu khám bệnh điện tử: Tên: {patient_name}, Tuổi: {patient_age}, ƯU TIÊN: Bệnh nhi -Chuyển phòng khám Nhi.")
    elif patient_age >= 80:
        print(f"Phiếu khám bệnh điện tử: Tên: {patient_name}, Tuổi: {patient_age}, ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăng, chuyển phòng khám Lão khoa.")
    else:
        print(f"Phiếu khám bệnh điện tử: Tên: {patient_name}, Tuổi: {patient_age}, KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh.")
