
list_nv = {
"id": int,
"name": "",
"salary":float,
}

while True:
    print("quan ly nhan su - staff manager")
    print("1.them moi nhan vien")
    print("2.danh sach nhan vien")
    print("3.tim kiem nhan vien (theo ma)")
    print("4.xoa nhan vien khoi he thong")
    print("5.thoat chuong trinh")

    choice = int(input("moi ban nhap lua chon"))

    match choice:
        case 1:
            for i in (list_nv):
                id_nv = int(input("nhap id nhan vien "))
                name_nv = input("nhap ten nhan vien ")
                if name_nv == "" :
                    print("ten nhan vien khong duoc de trong ")
                    continue
                salary_nv = float(input("nhap muc luong nhan vien "))
                if (salary_nv < 0 or salary_nv == ""):
                    print("nhap lai")
                print(f"them nhan vien thanh cong")
            
        case 2:
            if list_nv == "":
                print("chua co du lieu nhan su")
  
                
        case 5:
            print("thoat chuong trinh")
            break

        case _:
            print("lua chon khong hop le")
