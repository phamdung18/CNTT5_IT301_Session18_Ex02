"""Menu CLI cho bài toán xếp sản phẩm theo giá."""

import sys

from xep_san_pham import add_product, make_products, measure_times, sort_products


if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def print_menu():
    print("===== ĐIỆN MÁY XANH - XẾP SẢN PHẨM THEO GIÁ =====")
    print("1. Xem sản phẩm theo giá")
    print("2. Thêm sản phẩm")
    print("3. Đo thời gian ba thuật toán")
    print("4. Thoát")


def print_products(products):
    for product in products:
        print(f"{product['ma']} | {product['ten']} | {product['gia']} nghìn")


def choose_algorithm():
    print("1. Selection sort")
    print("2. Bubble sort")
    print("3. Insertion sort")
    choice = input("Chọn thuật toán (1-3): ").strip()
    if choice not in ("1", "2", "3"):
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.")
        return None
    return choice


def print_timings():
    print("n | selection (ms) | bubble (ms) | insertion (ms)")
    for row in measure_times():
        print(f"{row['n']} | {row['selection']:.1f} | {row['bubble']:.1f} | {row['insertion']:.1f}")


def main():
    products = make_products()
    while True:
        print_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        if choice == "1":
            algorithm = choose_algorithm()
            if algorithm is not None:
                result, comparisons = sort_products(products, algorithm)
                print_products(result)
                print(f"Số phép so sánh: {comparisons}")
        elif choice == "2":
            ma = input("Mã sản phẩm: ")
            ten = input("Tên sản phẩm: ")
            gia = input("Giá (nghìn đồng): ")
            _, message = add_product(ma, ten, gia, products)
            print(message)
        elif choice == "3":
            print_timings()
        elif choice == "4":
            break
        else:
            print("Lỗi: Lựa chọn không hợp lệ")
        print()


if __name__ == "__main__":
    main()
