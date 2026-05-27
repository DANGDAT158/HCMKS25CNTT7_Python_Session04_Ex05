tong_doanh_thu = 0
so_hoa_don = 0
so_hoa_don_lon = 0

while True:
    gia_tri = int(input("Nhập giá trị hóa đơn: "))
    tong_doanh_thu = tong_doanh_thu + gia_tri
    so_hoa_don += 1
    if gia_tri >= 1000000:
        so_hoa_don_lon += 1
    lua_chon = input("Có muốn nhập tiếp không? (C/K): ")
    if lua_chon in ['K', 'k']:
        break

print("--- BÁO CÁO DOANH THU CUỐI NGÀY ---")
print( "Tổng số hóa đơn:", so_hoa_don)
print( "Tổng doanh thu:", tong_doanh_thu)
print("Số hóa đơn lớn:", so_hoa_don_lon)
if so_hoa_don > 0:
    ty_le = (so_hoa_don_lon / so_hoa_don) * 100
else:
    ty_le = 0
print("Tỷ lệ hóa đơn lớn:", ty_le, "%")