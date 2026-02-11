from flask import Flask, render_template, request

app = Flask(__name__)

# Список товаров
products = [
    {"name": "EA7", "price": 36000, "image": "images/ea7.jpg"},
    {"name": "Gucci", "price": 45000, "image": "images/Gucci.jpg"},
    {"name": "Brunello Cucinelli", "price": 48990, "image": "images/Brunello Cucinelli.jpg"},
    {"name": "HERMES", "price": 43999, "image": "images/Hermes.jpg"},
    {"name": "DOLCE & GABANNA", "price": 31000, "image": "images/DOLCE & GABANNA.jpg"},
    {"name": "nike", "price": 27000, "image": "images/nike.jpg"},
    {"name": "Premiata", "price": 34000, "image": "images/Premiata.jpg"}

]


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/contacts")
def contacts():
    return render_template("contacts.html",
                           phone="+7 747 202 8838",
                           email="aslan.mukhit@bk.ru",
                           address="Алматы, Казахстан")

@app.route("/catalog")
def catalog():
    query = request.args.get("q", "").strip().lower()  # получаем поисковый запрос
    if query:
        # фильтруем товары по запросу
        filtered_products = [p for p in products if query in p["name"].lower()]
    else:
        filtered_products = products
    return render_template("catalog.html", products=filtered_products)


if __name__ == "__main__":
    app.run(debug=True, port=5002)

    @app.route("/")
    def index():
        return render_template("index.html", products=products)




