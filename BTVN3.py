# Dữ liệu đầu vào : nhận họ và tên, mã bệnh án, khoa / phòng khám chỉ định
# Đầu ra : in phiếu khám bệnh với đầy đủ thông tin đã nhập theo kiểu :
# Bệnh nhân : [Họ tên] - Mã BA: [Mã bệnh án] - Chuyển tới L [Khoa/Phòng khám]
# Giải pháp : 
name = str(input("Nhập họ và tên: "))
id = str(input("Nhập mã bệnh án: "))
new_room = str(input("Nhập tên khoa / phòng khám chỉ định: "))
print("Phiếu khám bệnh")
print("Bệnh nhân : ",name, "- Mã BA : ",id, "- Chuyển tới : ",new_room)