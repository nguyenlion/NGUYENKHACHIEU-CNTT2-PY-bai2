print("--- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN ---")
name_patient = input("Nhập tên bệnh nhân : ")
# Áp dụng ép kiểu dữ liệu từ str sang float ngay khi người dùng nhập vào
weight = float(input("Nhập cân nặng bệnh nhân : "))

print("--- KIỂM TRA DỮ LIỆU LƯU TRỮ ---")
print("Bệnh nhân : ", name_patient)
print("Cân nặng đã nhập : ", weight)

# Trưởng nhóm IT viết thêm dòng này để kiểm tra dữ liệu của cân nặng
print("CẢNH BÁO - Kiểu dữ liệu đang lưu là : ", type(weight))

# Mặc định trong ngôn ngữ lập trình Python, hàm input() được thiết kế để tiếp nhận dữ 
# liệu từ luồng nhập chuẩn (bàn phím) và luôn luôn trả về dữ liệu đó dưới dạng một chuỗi 
# ký tự (String - <class 'str'>).

# Chỉ ra nguyên nhân tại sao dữ liệu nhập là số nhưng lại được lưu dưới dạng chuỗi
# Nguyên nhân cốt lõi dẫn đến sai sót nghiêm trọng về mặt lưu trữ này là do thiếu công 
# đoạn ép kiểu dữ liệu (Type Casting) sau khi tiếp nhận dữ liệu đầu vào.