m500_4c=11000
m500_7c=12000 
km30_4c=17000
km30_7c=19600
km31_4c=14500
km31_7c=17100

loai=eval(input("\nNhập loại xe taxi (4 hoặc 7 chỗ): "))

if loai not in (4,7):
    print('Không tìm thấy loại xe này')
else:
    sokm=eval(input("Nhập số km đã đi: "))
    tg_cho=eval(input("Nhập thời gian xe chờ (phút): "))
    tien_dc=0
    if loai==4:
        if sokm <= 0.5:
            tien_dc=sokm*m500_4c
        elif sokm <= 30:
            tien_dc=m500_4c+(sokm-0.5)*km30_4c
        else:
            tien_dc=m500_4c+km30_4c*29.5+(sokm-30)*km31_4c
    else:
        if sokm <= 0.5:
            tien_dc=sokm*m500_7c
        elif sokm <= 30:
            tien_dc=m500_7c+(sokm-0.5)*km30_7c
        else:
            tien_dc=m500_7c+km30_7c*29.5+(sokm-30)*km31_7c
    
    tien_cho=0
    if tg_cho>5:
        tien_cho=(tg_cho-5)*750

print('~'*20,'THANH TOÁN','~'*20)
print(f"Tiền chờ: {tien_cho:,.0f} đồng")
print(f"Tiền di chuyển: {tien_dc:,.0f} đồng")
print(f"Tiền cước: {tien_dc+tien_cho:,.0f} đồng")
print('\n')