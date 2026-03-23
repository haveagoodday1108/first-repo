# Đơn giá từng bậc
dg_b1=1728
dg_b2=1786
dg_b3=2074
dg_b4=2612
dg_b5=2919
dg_b6=3015

# Độ chênh lệch số kw giữa các bậc
bac_nho=50
bac_lon=100

# Input
sokw=eval(input("\nSố kw tiêu thụ: "))

# Process
tien=0
if sokw<=50:
    tien=sokw*dg_b1
elif sokw<=100:
    tien=(dg_b1*bac_nho)+(sokw-bac_nho)*dg_b2
elif sokw<=200:
    tien=(dg_b1*bac_nho)+(dg_b2*bac_nho)+(sokw-bac_lon)*dg_b3
elif sokw<=300:
    tien=(dg_b1*bac_nho)+(dg_b2*bac_nho)+(dg_b3*bac_lon)+(sokw-2*bac_lon)*dg_b4
elif sokw<=400:
    tien=(dg_b1*bac_nho)+(dg_b2*bac_nho)+(dg_b3*bac_lon)+(dg_b4*bac_lon)+(sokw-3*bac_lon)*dg_b5
else:
    tien=(dg_b1*bac_nho)+(dg_b2*bac_nho)+(dg_b3*bac_lon)+(dg_b4*bac_lon)+(dg_b5*bac_lon)+(sokw-4*bac_lon)*dg_b5

# Output
print(f"Tiền điện phải trả: {tien:,.0f} đồng")
print("\n")