from fastapi import FastAPI, HTTPException, status
from typing import Optional

app = FastAPI()

# Danh sách sản phẩm gốc ban đầu
products = [
    {"id": 1, "name": "Laptop", "price": 15000000},
    {"id": 2, "name": "Mouse", "price": 200000},
    {"id": 3, "name": "Keyboard", "price": 500000},
    {"id": 4, "name": "Monitor", "price": 3000000}
]

@app.get("/products")
def get_products(
    keyword: Optional[str] = None, 
    max_price: Optional[float] = None
):
    # 1. Xử lý bẫy dữ liệu: Giá tối đa không được âm
    if max_price is not None and max_price < 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="max_price không được âm"
        )
    
    # 2. Tiến hành lọc dữ liệu dựa trên các tham số truyền vào
    filtered_products = []
    
    for product in products:
        # Giả định ban đầu là sản phẩm thỏa mãn tất cả tiêu chí
        match_keyword = True
        match_price = True
        
        # Kiểm tra điều kiện keyword (Không phân biệt chữ hoa, chữ thường)
        if keyword is not None:
            if keyword.lower() not in product["name"].lower():
                match_keyword = False
                
        # Kiểm tra điều kiện mức giá tối đa (price <= max_price)
        if max_price is not None:
            if product["price"] > max_price:
                match_price = False
                
        # Nếu thỏa mãn cả 2 bộ lọc, thêm sản phẩm vào danh sách kết quả
        if match_keyword and match_price:
            filtered_products.append(product)
            
    return filtered_products
