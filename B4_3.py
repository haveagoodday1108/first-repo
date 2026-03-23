# Đơn giá từng loại phòng
l1=1260000
l2=1550000
l3=1830000
l4=1830000
l5=2120000
l6=2120000
l7=2540000
l8=4800000

# Input
loai=eval(input("\nNhập loại phòng (từ 1 đến 8): "))
so_dem=eval(input("Nhập sô đêm: ")) 

# Process
if loai not in (1,2,3,4,5,6,7,8) or so_dem<=0:
    print("Loại phòng hoặc số đêm không hợp lệ")
    print("\n")
else:
    tien=0
    # Tính tiền không giảm giá (cũng là tiền nếu ở 1 đêm)
    if loai==1:
        tien=l1*so_dem
    if loai==2:
        tien=l2*so_dem
    if loai==3:
        tien=l3*so_dem
    if loai==4:
        tien=l4*so_dem
    if loai==5:
        tien=l5*so_dem
    if loai==6:
        tien=l6*so_dem
    if loai==7:
        tien=l7*so_dem
    if loai==8:
        tien=l8*so_dem
    
    # Tính tiền nhiều hơn 1 đêm
    if 2<=so_dem<=3:
        tien*=0.75
    elif so_dem>=4:
        tien*=0.7
    
    # Output
    print(f"Thành tiền: {tien:,.0f} VNĐ")
    print("\n")