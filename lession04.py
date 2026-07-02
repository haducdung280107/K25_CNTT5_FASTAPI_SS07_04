from fastapi import FastAPI,HTTPException,status
app=FastAPI()
orders_list = [
    {"id": 1, "code": "SP001", "payment_status": "PAID", "method": "BANK_TRANSFER"},
    {"id": 2, "code": "SP002", "payment_status": "UNPAID", "method": "NONE"}
]
orders_dict = {}
for order in orders_list:
    orders_dict[order["id"]] = order
@app.get("/orders/{order_id}/payment",status_code=status.HTTP_200_OK)
def get_orders(order_id:int):
    try:
        if order_id not in orders_dict:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Đơn hàng với ID {order_id} không tồn tại trên hệ thống.")
        order=orders_dict[order_id]
        return {
            "order_id": order["id"],
            "code": order["code"],
            "payment_status": order["payment_status"],
            "method": order["method"]
        }
    except HTTPException as http_ex:
        raise http_ex
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail="Hệ thống đang gặp sự cố gián đoạn. Vui lòng liên hệ bộ phận kỹ thuật để được hỗ trợ.")