"""Nghiệp vụ cho bảng giá khuyến mãi Co.opmart."""
MIN_PRICE = 1000
MAX_PRICE = 5_000_000

def make_items():
    """Tạo bảng mẫu theo đúng thứ tự ngành hàng gửi."""
    return [
        ("Dầu ăn 1L", 52000),
        ("Gạo ST25 5kg", 165000),
        ("Bánh quy", 39000),
        ("Mì gói thùng", 105000),
        ("Sữa tươi 1L", 32000),
        ("Nước mắm 500ml", 39000),
    ]

def _normalize_name(name):
    return name.strip() if isinstance(name, str) else ""

def _valid_price(price):
    return isinstance(price, int) and not isinstance(price, bool) and MIN_PRICE <= price <= MAX_PRICE

def _name_key(name):
    return name.strip().casefold()

def merge_sort_items(items):
    """Trả về bản sao được xếp theo giá rồi tên, không sửa items."""
    if len(items) <= 1:
        return items[:]
    
    middle = len(items) // 2
    left = merge_sort_items(items[:middle])
    right = merge_sort_items(items[middle:])
    
    merged = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        left_key = (left[i][1], _name_key(left[i][0]))
        right_key = (right[j][1], _name_key(right[j][0]))
        
        if left_key <= right_key:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
            
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged

def add_item(items, name, price):
    """Thêm sản phẩm; trả (thành_công, thông_báo)."""
    clean_name = _normalize_name(name)
    
    if not clean_name:
        return False, "Tên sản phẩm không được để trống"
    
    if not _valid_price(price):
        return False, "Giá phải là số nguyên từ 1000 đến 5000000"
    
    if any(_name_key(item[0]) == _name_key(clean_name) for item in items):
        return False, f"Sản phẩm đã có: {clean_name}"
    
    items.append((clean_name, price))
    return True, f"Đã thêm {clean_name}"

def change_price(items, name, price):
    """Đổi giá theo tên không phân biệt hoa thường."""
    clean_name = _normalize_name(name)
    
    if not clean_name:
        return False, "Tên sản phẩm không được để trống"
    
    if not _valid_price(price):
        return False, "Giá phải là số nguyên từ 1000 đến 5000000"
    
    for index, (item_name, old_price) in enumerate(items):
        if _name_key(item_name) == _name_key(clean_name):
            items[index] = (item_name, price)
            return True, f"Đã đổi giá {item_name}: {old_price} -> {price}"
        
    return False, f"Không có sản phẩm {clean_name}"

def cheapest_items(items, k):
    """Trả k sản phẩm rẻ nhất hoặc thông báo lỗi hợp lệ."""
    if not isinstance(k, int) or isinstance(k, bool) or not 1 <= k <= len(items):
        return None, f"Số sản phẩm phải từ 1 đến {len(items)}"
    
    return merge_sort_items(items)[:k], None
