"""CLI bảng giá khuyến mãi Co.opmart."""
from khuyen_mai import add_item, change_price, cheapest_items, make_items, merge_sort_items

def show_menu():
    print("===== CO.OPMART - KHUYẾN MÃI CUỐI TUẦN =====")
    print("1. Xem bảng giá (thấp đến cao)")
    print("2. Thêm sản phẩm")
    print("3. Đổi giá")
    print("4. Xem k sản phẩm rẻ nhất")
    print("5. Thoát")

def display_items(items):
    for index, (name, price) in enumerate(items, start=1):
        print(f"{index}. {name} - {price} đ")

def read_price():
    raw_price = input("Giá (đồng): ")
    try:
        return int(raw_price)
    except (TypeError, ValueError):
        return None

def main():
    items = make_items()
    show_menu()
    while True:
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            display_items(merge_sort_items(items))
            
        elif choice == "2":
            name = input("Tên sản phẩm: ")
            price = read_price()
            success, message = add_item(items, name, price)
            print(message if success else f"Lỗi: {message}")
            
        elif choice == "3":
            name = input("Tên sản phẩm: ")
            price = read_price()
            success, message = change_price(items, name, price)
            print(message if success else f"Lỗi: {message}")
            
        elif choice == "4":
            raw_k = input("Số sản phẩm cần xem: ")
            try:
                k = int(raw_k)
            except (TypeError, ValueError):
                k = None
            
            result, error = cheapest_items(items, k)
            
            if error:
                print(f"Lỗi: {error}")
            else:
                display_items(result)
                
        elif choice == "5":
            print(f"Đã thoát. Có {len(items)} sản phẩm.")
            break
        else:
            print("Lỗi: Chọn chức năng từ 1 đến 5")
        print("\n[menu chính]")
        print("1. Xem bảng giá (thấp đến cao)")
        print("2. Thêm sản phẩm")
        print("3. Đổi giá")
        print("4. Xem k sản phẩm rẻ nhất")
        print("5. Thoát")

if __name__ == "__main__":
    main()