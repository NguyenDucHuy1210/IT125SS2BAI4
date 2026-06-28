from fastapi import FastAPI
app = FastAPI()

books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20}
]

@app.get("/books/low-stock")
def low_stock_book():
    low_stock_books = []

    for item in books:
        if "quantity" not in item:
            continue
        if item["quantity"] < 0:
            continue
        if item["quantity"] <= 5:
            low_stock_books.append(item)
    if len(low_stock_books) == 0:
        return {
    "message": "Không có sách nào sắp hết hàng",
    "data": []
    }
    return {
 "message": "Danh sách sách sắp hết hàng",
 "data": low_stock_books
}


print(low_stock_book())