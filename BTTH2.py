import functools

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5",
]


def display_product_labels():
    global product_list
    print("\n--- DANH SÁCH TEM NHÃN ---")

    for item in product_list:
        try:
            parts = item.split("-")
            if len(parts) < 4:
                raise IndexError

            product_id = parts[0]
            product_name = parts[1]
            price_str = parts[2]
            rating_str = parts[3]

            if not price_str.isdigit():
                print(f"Bỏ qua sản phẩm {product_id} do sai định dạng giá tiền")
                continue

            price_val = int(price_str)

            product_dict = {
                "id": f"{product_id:<10}",
                "name": f"{product_name:<25}",
                "price": f"{price_val:,} VND",
                "rating": f"{rating_str}*",
            }

            label_template = "Mã: {id} | Tên: {name} | Giá: {price} | Rating: {rating}"
            print(label_template.format_map(product_dict))

        except IndexError:
            error_id = item.split("-")[0] if "-" in item else "Unknown"
            print(f"Bỏ qua sản phẩm {error_id} do sai cấu trúc dữ liệu")


def sort_products_smartly():
    global product_list
    print("\n--- SẮP XẾP SẢN PHẨM ---")

    valid_products = []
    for item in product_list:
        try:
            parts = item.split("-")
            if len(parts) < 4:
                raise IndexError
            if not parts[2].isdigit():
                raise ValueError
            valid_products.append(item)
        except (IndexError, ValueError):
            error_id = item.split("-")[0] if "-" in item else "Unknown"
            print(f"Phát hiện lỗi dữ liệu! Bỏ qua {error_id} khi sắp xếp")

    valid_products.sort(
        key=lambda x: (-float(x.split("-")[3]), int(x.split("-")[2]))
    )
    product_list = valid_products

    print("Đã sắp xếp thành công! Cập nhật danh sách:")
    for idx, item in enumerate(product_list, 1):
        print(f"{idx}. {item}")


def calculate_total_warehouse_value():
    global product_list
    print("\n--- TỔNG GIÁ TRỊ KHO ---")

    price_list = []
    for item in product_list:
        try:
            parts = item.split("-")
            if len(parts) < 4:
                raise IndexError

            price_str = parts[2]
            if not price_str.isdigit():
                raise ValueError

            price_list.append(int(price_str))
        except (IndexError, ValueError):
            continue

    if not price_list:
        print("Không có dữ liệu giá tiền hợp lệ để tính tổng.")
        return 0

    total_value = functools.reduce(lambda acc, price: acc + price, price_list, 0)
    print(f"Tổng giá trị các mặt hàng hiện tại là: {total_value:,} VND.")
    return total_value


while True:
    choice = input(
        """
    ============= E-COMMERCE ANALYTICS =============
    1. Hiển thị tem nhãn sản phẩm (format_map & F-String)
    2. Sắp xếp sản phẩm thông minh (sort key)
    3. Tính tổng giá trị kho hàng (reduce)
    4. Đóng hệ thống
    ================================================
    Chọn chức năng (1-4): """
    )

    match choice:
        case "1":
            display_product_labels()
        case "2":
            sort_products_smartly()
        case "3":
            calculate_total_warehouse_value()
        case "4":
            print("kết thúc, thoát chương trình")
            break
        case _:
            print("lựa chọn k hợp lệ vui lòng chọn lại")