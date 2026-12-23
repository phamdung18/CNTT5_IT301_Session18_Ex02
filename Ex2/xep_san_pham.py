"""Nghiệp vụ xếp và kiểm tra sản phẩm Điện Máy Xanh."""

import random
import re
import timeit


def make_products():
    """Tạo bản chép dữ liệu mẫu theo thứ tự chưa hoàn toàn được xếp."""
    return [
        {"ma": "DMX101", "ten": "Quạt đứng", "gia": 690},
        {"ma": "DMX102", "ten": "Bàn ủi hơi nước", "gia": 690},
        {"ma": "DMX110", "ten": "Lò vi sóng", "gia": 2190},
        {"ma": "DMX104", "ten": "Nồi cơm điện", "gia": 1290},
        {"ma": "DMX107", "ten": "Máy xay sinh tố", "gia": 890},
    ]


def product_key(product):
    """Khóa so sánh: giá tăng dần, rồi mã tăng dần."""
    return (product["gia"], product["ma"])


def sort_products(products, algorithm):
    """Xếp bản chép sản phẩm bằng thuật toán được chọn, trả (kết quả, số so sánh)."""
    result = [product.copy() for product in products]
    comparisons = 0
    algorithm = str(algorithm).strip().lower()
    if algorithm in ("1", "selection", "selection sort"):
        for i in range(len(result) - 1):
            min_index = i
            for j in range(i + 1, len(result)):
                comparisons += 1
                if product_key(result[j]) < product_key(result[min_index]):
                    min_index = j
            if min_index != i:
                result[i], result[min_index] = result[min_index], result[i]
    elif algorithm in ("2", "bubble", "bubble sort"):
        for end in range(len(result) - 1, 0, -1):
            swapped = False
            for j in range(end):
                comparisons += 1
                if product_key(result[j]) > product_key(result[j + 1]):
                    result[j], result[j + 1] = result[j + 1], result[j]
                    swapped = True
            if not swapped:
                break
    elif algorithm in ("3", "insertion", "insertion sort"):
        for i in range(1, len(result)):
            current = result[i]
            j = i - 1
            while j >= 0:
                comparisons += 1
                if product_key(result[j]) <= product_key(current):
                    break
                result[j + 1] = result[j]
                j -= 1
            result[j + 1] = current
    else:
        raise ValueError("Thuật toán không hợp lệ")
    return result, comparisons


def validate_product(ma, ten, gia, products):
    """Kiểm tra sản phẩm mới, trả về (hợp lệ, mã chuẩn hóa hoặc thông báo)."""
    ma_chuan = ma.strip().upper()
    if re.fullmatch(r"DMX\d{3}", ma_chuan) is None:
        return False, "Lỗi: Mã phải có dạng DMX và 3 chữ số"
    if any(product["ma"] == ma_chuan for product in products):
        return False, f"Lỗi: Mã đã có: {ma_chuan}"
    if not ten.strip():
        return False, "Lỗi: Tên sản phẩm không được để trống"
    try:
        gia_chuan = int(gia.strip()) if isinstance(gia, str) else int(gia)
    except (TypeError, ValueError):
        return False, "Lỗi: Giá phải là số nguyên từ 10 đến 100000"
    if isinstance(gia, float) and not gia.is_integer():
        return False, "Lỗi: Giá phải là số nguyên từ 10 đến 100000"
    if isinstance(gia, str) and not re.fullmatch(r"[+-]?\d+", gia.strip()):
        return False, "Lỗi: Giá phải là số nguyên từ 10 đến 100000"
    if not 10 <= gia_chuan <= 100000:
        return False, "Lỗi: Giá phải là số nguyên từ 10 đến 100000"
    return True, {"ma": ma_chuan, "ten": ten.strip(), "gia": gia_chuan}


def add_product(ma, ten, gia, products):
    """Kiểm tra rồi thêm sản phẩm vào danh sách gốc."""
    valid, value = validate_product(ma, ten, gia, products)
    if not valid:
        return False, value
    products.append(value)
    return True, f"Đã thêm {value['ma']}"


def make_random_products(size, seed=5):
    """Dựng dữ liệu đo trước khi gọi bộ đo thời gian."""
    generator = random.Random(seed)
    products = []
    for index in range(size):
        products.append({
            "ma": f"DMX{index:03d}",
            "ten": f"Sản phẩm {index}",
            "gia": generator.randint(10, 100000),
        })
    return products


def measure_times(sizes=(500, 1000, 2000)):
    """Đo ba thuật toán trên cùng dữ liệu đầu vào bằng timeit."""
    rows = []
    for size in sizes:
        products = make_random_products(size, 5)
        row = {"n": size}
        for algorithm, label in (("selection", "selection"), ("bubble", "bubble"), ("insertion", "insertion")):
            elapsed = timeit.timeit(lambda: sort_products(products, algorithm), number=1)
            row[label] = elapsed * 1000
        rows.append(row)
    return rows


# Một số tên gọi tiếng Việt dùng trong bài học.
sap_xep_san_pham = sort_products
them_san_pham = add_product
