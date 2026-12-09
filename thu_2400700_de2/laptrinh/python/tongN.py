while True:
    try:
        n = int(input("Nhap so nguyen duong N: "))
        if n > 0:
            break
        else:
            print("N phai lon hon 0. Vui long nhap lai!")
    except ValueError:
        print("Khong hop le. Vui long nhap so nguyen!")

tong = sum(range(1, n + 1))
print("Tong tu 1 den", n, "la:", tong)

if tong % 2 == 0:
    print("Tong la so chan")
else:
    print("Tong la so le")
