from fastapi import FastAPI

app = FastAPI()


def calculate_total(price, quantity): return price * quantity


@app.get("/order-total")
def order_total(price: float, quantity: int):
    total = calculate_total(price, quantity)

    return {
        "D-Mart price": price,
        "quantity": quantity,
        "total bill": total
    }
