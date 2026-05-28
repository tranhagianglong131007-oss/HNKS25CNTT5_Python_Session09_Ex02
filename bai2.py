# Danh sách đơn hàng ban đầu
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
express_orders.append("GE104")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
express_orders.insert(0, "GE100-FAST")

# Sửa mã đơn hàng bị nhập sai
express_orders[1] = "GE102-UPDATED"

# Xóa đơn hàng bị khách hủy
express_orders.pop(3)

# Lấy đơn hàng đầu tiên ra để bắt đầu giao
current_order = express_orders.pop()

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)

"""  
Sau khi chạy dòng lệnh dưới đây, danh sách express_orders thay đổi như thế nào?
express_orders.insert(0, "GE100-FAST")
    sau khi chạy lệnh thì lish ban đầu từ ["GE101", "GE102-WRONG", "GE103-CANCEL"] thành 
    ["GE100-FAST", "GE101", "GE102-WRONG", "GE103-CANCEL", "GE104"]
Vì sao dòng sau sửa nhầm đơn hàng "GE101" thay vì sửa "GE102-WRONG"?
express_orders[1] = "GE102-UPDATED"
    vì sau khi chenf GE100-fast thì vị trí các phần tử đã thay đổi . GE102 hiện ở vị trí index thứ 2
    nhưng code sửa ở vị trí index thứ 1 nên sửa nhầm
Sau khi chèn "GE100-FAST" vào đầu danh sách, "GE102-WRONG" đang nằm ở index nào?    
    sau khi chèn thì GE102-WRONG đang nằm ở vị trí index thứ 2
vì sao dòng sau không xóa đúng đơn hàng bị hủy?
express_orders.pop(3)
    vì pop sẽ xóa phần tử ở vị trí index nhưng trước đó code đã sửa nhầm dữ liệu khiến 
    danh sách bị thay đổi làm cho code sau xóa k đúng vị trí đơn hàng bị hủy
Nếu muốn xóa đúng đơn hàng "GE103-CANCEL", nên dùng remove() như thế nào?
    express_orders.remove("GE103-CANCEL")
Phương thức pop() không truyền index sẽ lấy phần tử ở đâu trong danh sách?
    vì mặc định pop sẽ lấy và xóa phần tử cuối cùng trong danh sách.
Vì sao dòng sau lấy sai đơn hàng đang giao?
current_order = express_orders.pop()
    Vì pop() không truyền index nên nó lấy phần tử cuối cùng mà theo code thì 
    current_order cần lấy đơn hàng đầu tiên ra để bắt đầu giao

Muốn lấy đơn hàng đầu tiên trong danh sách ra để giao, cần viết lệnh như thế nào?
    current_order = express_orders.pop(0) thêm vị trí index vào pop
"""
# Danh sách đơn hàng ban đầu
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
express_orders.append("GE104")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
express_orders.insert(0, "GE100-FAST")

# Sửa mã đơn hàng bị nhập sai
express_orders[2] = "GE102-UPDATED"

# Xóa đơn hàng bị khách hủy
express_orders.remove("GE103-CANCEL")

# Lấy đơn hàng đầu tiên ra để bắt đầu giao
current_order = express_orders.pop(0)

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)
