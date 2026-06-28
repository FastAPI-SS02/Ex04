# Phần 1: Phân tích Input và Output
# Input của bài toán là danh sách books có sẵn, không yêu cầu nhận thêm tham số từ phía client.
# Output mong muốn là một JSON Object chứa trường message dùng để thông báo và trường data là mảng chứa các sách sắp hết hàng (hoặc mảng rỗng nếu không có).
# Điều kiện để lọc sách là sách đó bắt buộc phải tồn tại trường quantity, đồng thời giá trị quantity phải lớn hơn hoặc bằng 0 và nhỏ hơn hoặc bằng 5.

# Phần 2: Đề xuất giải pháp
# Giải pháp 1 là sử dụng vòng lặp for truyền thống kết hợp với các câu lệnh if tuần tự để kiểm tra.
# Giải pháp 2 là sử dụng List Comprehension của Python để lồng ghép các điều kiện lọc ngay trên cùng một dòng code.

# Phần 3: So sánh và lựa chọn
# Về độ dễ hiểu và dễ bảo trì, vòng lặp for được đánh giá cao hơn, trong khi List comprehension chỉ ở mức trung bình do cú pháp phức tạp nếu nhồi nhét nhiều điều kiện.
# Về khả năng xử lý bẫy dữ liệu, vòng lặp for an toàn hơn vì cho phép bóc tách từng lỗi, còn List comprehension rất dễ gây crash chương trình nếu dữ liệu bị thiếu trường.
# Lựa chọn cuối cùng là vòng lặp for. Lý do là bài toán này cố tình đưa vào các bẫy dữ liệu (như thiếu key quantity hoặc số lượng âm). Dùng vòng lặp for giúp ta dễ dàng dùng các lệnh if kết hợp continue để bỏ qua dữ liệu lỗi, giúp code chạy ổn định và dễ dàng bảo trì về sau.

# Phần 4: Các bước xử lý
# Bước 1: Khởi tạo ứng dụng FastAPI, khai báo mảng books và tạo endpoint GET /books/low-stock.
# Bước 2: Khởi tạo một mảng rỗng có tên low_stock_books để lưu kết quả.
# Bước 3: Duyệt qua từng cuốn sách trong mảng books. Lập tức bỏ qua các sách không có trường quantity hoặc giá trị quantity nhỏ hơn 0.
# Bước 4: Kiểm tra nếu quantity nhỏ hơn hoặc bằng 5 thì thêm cuốn sách đó vào mảng low_stock_books.
# Bước 5: Trả về kết quả JSON kèm message tương ứng dựa vào việc mảng kết quả đang rỗng hay có chứa dữ liệu.

from fastapi import FastAPI

app = FastAPI()

books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20},
    {"id": 6, "title": "Java Basic"},
    {"id": 7, "title": "Spring Boot", "quantity": -2}
]

@app.get("/books/low-stock")
def get_low_stock_books():
    low_stock_books = []
    
    for book in books:
        if "quantity" not in book:
            continue
            
        quantity = book["quantity"]
        
        if quantity < 0:
            continue
            
        if quantity <= 5:
            low_stock_books.append(book)
            
    if not low_stock_books:
        return {
            "message": "Không có sách nào sắp hết hàng",
            "data": []
        }
        
    return {
        "message": "Danh sách sách sắp hết hàng",
        "data": low_stock_books
    }