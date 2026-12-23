"""Kiểm tra năm nhóm yêu cầu chính của bài."""

import os
import subprocess
import sys
from pathlib import Path

from xep_san_pham import add_product, make_products, sort_products

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def main():
    sample = make_products()
    expected = ["DMX101", "DMX102", "DMX107", "DMX104", "DMX110"]
    for algorithm in ("selection", "bubble", "insertion"):
        result, count = sort_products(sample, algorithm)
        assert [item["ma"] for item in result] == expected
        assert result is not sample
        assert [item["ma"] for item in sample] == ["DMX101", "DMX102", "DMX110", "DMX104", "DMX107"]
        assert count == {"selection": 10, "bubble": 9, "insertion": 7}[algorithm]

    already_sorted = [{"ma": f"DMX{i:03d}", "ten": str(i), "gia": i} for i in range(100)]
    reverse = list(reversed(already_sorted))
    assert sort_products(already_sorted, "selection")[1] == 4950
    assert sort_products(already_sorted, "bubble")[1] == 99
    assert sort_products(already_sorted, "insertion")[1] == 99
    assert sort_products(reverse, "selection")[1] == 4950
    assert sort_products(reverse, "bubble")[1] == 4950
    assert sort_products(reverse, "insertion")[1] == 4950

    products = make_products()
    assert "Mã phải" in add_product("abc", "Tên", "100", products)[1]
    assert "Mã đã có: DMX101" in add_product("dmx101", "Tên", "100", products)[1]
    assert "Tên sản phẩm" in add_product("DMX115", "", "100", products)[1]
    assert "Giá phải" in add_product("DMX115", "Ấm", "10.5", products)[1]
    assert len(products) == 5

    menu_input = "1\n5\n2\ndmx115\nẤm siêu tốc\n450\n2\nDMX101\nQuạt trần\n900\n2\nDMX116\n\n100\n2\nDMX117\nMáy\n10.5\n4\n"
    output = subprocess.run(
        [sys.executable, str(Path(__file__).with_name("main.py"))],
        input=menu_input,
        text=True,
        capture_output=True,
        encoding="utf-8",
        env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        check=True,
    ).stdout
    assert "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3." in output
    assert "Đã thêm DMX115" in output
    assert "Lỗi: Mã đã có: DMX101" in output
    assert "Lỗi: Tên sản phẩm không được để trống" in output
    assert "Lỗi: Giá phải là số nguyên từ 10 đến 100000" in output
    print("Đạt tất cả 5 mục kiểm tra.")


if __name__ == "__main__":
    main()
