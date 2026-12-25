"""Kiểm tra API nghiệp vụ và một phiên chạy CLI end-to-end."""
import subprocess
import sys
from pathlib import Path
from khuyen_mai import add_item, change_price, cheapest_items, make_items, merge_sort_items

def check(condition, message):
    if not condition:
        raise AssertionError(message)

def test_merge_sort_and_source_preservation():
    items = make_items()
    original = items[:]
    ordered = merge_sort_items(items)
    check(items == original, "merge sort đã sửa list gốc")
    check(ordered is not items, "merge sort phải trả list mới")
    check([item[0] for item in ordered] == [
        "Sữa tươi 1L", "Bánh quy", "Nước mắm 500ml", "Dầu ăn 1L", "Mì gói thùng", "Gạo ST25 5kg"
    ], "thứ tự bảng giá mẫu sai")
    singleton = [("A", 1000)]
    check(merge_sort_items(singleton) == singleton and merge_sort_items(singleton) is not singleton,
          "list một phần tử phải được sao chép")
    check(merge_sort_items([]) == [], "list rỗng phải được xử lý")


def test_business_validation():
    items = make_items()
    before = items[:]
    check(add_item(items, " Muối ", 500) == (False, "Giá phải là số nguyên từ 1000 đến 5000000"),
          "giá dưới ngưỡng sai")
    check(items == before, "thêm thất bại không được sửa bảng")
    check(add_item(items, "   ", 2000) == (False, "Tên sản phẩm không được để trống"), "tên rỗng sai")
    check(add_item(items, " bánh quy ", 30000) == (False, "Sản phẩm đã có: bánh quy"), "phát hiện trùng sai")
    check(add_item(items, "Trứng gà 10 quả", 29000) == (True, "Đã thêm Trứng gà 10 quả"), "thêm mới sai")
    check(change_price(items, "trứng gà 10 QUẢ", 31000) ==
          (True, "Đã đổi giá Trứng gà 10 quả: 29000 -> 31000"), "đổi giá sai")
    check(change_price(items, "Không tồn tại", 31000) == (False, "Không có sản phẩm Không tồn tại"),
          "tìm sản phẩm không tồn tại sai")
    for invalid in (999, 5_000_001, 1.5, -1, "abc", None, True):
        check(add_item(items, "Mặt hàng thử", invalid)[1] ==
              "Giá phải là số nguyên từ 1000 đến 5000000", f"không từ chối giá {invalid!r}")
    result, error = cheapest_items(items, len(items) + 1)
    check(result is None and error == f"Số sản phẩm phải từ 1 đến {len(items)}", "kiểm tra k sai")
    result, error = cheapest_items(items, 1)
    check(error is None and len(result) == 1 and result[0][0] == "Trứng gà 10 quả", "k sản phẩm rẻ nhất sai")


def test_cli_end_to_end():
    folder = Path(__file__).resolve().parent
    inputs = "\n".join([
        "2", "Trứng gà 10 quả", "29000",
        "2", "bánh quy", "30000",
        "2", "Muối", "500",
        "3", "Không có", "20000",
        "4", "0",
        "x",
        "1",
        "5",
        "",
    ])
    completed = subprocess.run(
        [sys.executable, str(folder / "main.py")],
        input=inputs,
        text=True,
        capture_output=True,
        cwd=folder,
        encoding="utf-8",
        errors="replace",
        env={**__import__("os").environ, "PYTHONIOENCODING": "utf-8"},
        check=True,
        timeout=10,
    )
    output = completed.stdout
    expected_messages = [
        "Đã thêm Trứng gà 10 quả",
        "Lỗi: Sản phẩm đã có: bánh quy",
        "Lỗi: Giá phải là số nguyên từ 1000 đến 5000000",
        "Lỗi: Không có sản phẩm Không có",
        "Lỗi: Số sản phẩm phải từ 1 đến 7",
        "Lỗi: Chọn chức năng từ 1 đến 5",
        "Đã thoát. Có 7 sản phẩm.",
    ]
    for message in expected_messages:
        check(message in output, f"CLI thiếu thông báo: {message}")
    check("Sữa tươi 1L - 32000 đ" in output, "CLI chưa in bảng giá")

def main():
    checks = [
        test_merge_sort_and_source_preservation,
        test_business_validation,
        test_cli_end_to_end,
    ]
    for test in checks:
        test()
        print(f"Đạt: {test.__name__}")
    print("Đạt cả 4 mục kiểm tra.")

if __name__ == "__main__":
    main()