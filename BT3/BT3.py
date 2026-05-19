name = input('Họ và tên bệnh nhân: ').strip()
if not name:
    print('LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!')
    quit()
 
age = int(input('Tuổi của bệnh nhân: '))
if age < 0 or age > 150:
    print('LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!')
    quit()
    
if age < 6:
    print('ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi')
elif age >= 80:
    print('ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa')
else:
    print('KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh')