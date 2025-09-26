from flask import Flask, jsonify, request

app = Flask(__name__)

products = [
    {
        "id":1, "name":"shirts", "discription": "black coprate long shirt ", "price": "$30"

    },
     {
        "id":2, "name":"trousers", "discription": "coprate gray trousers", "price": "$100"
        
    },
     {
        "id":3, "name":"shoes", "discription": "brown loffers", "price": "$400"
        
    }
]

@app.route("/", methods=["GET"])
def get_root():
    return jsonify({"status":"sussess"})

@app.route("/products", methods=["GET"])
def get_products():
    return jsonify(products)

@app.route("/products/<int:product_id>", methods=["GET"])
def get_user(product_id):
    product = next((p for p in products if p["id"] == product_id),None)
    if product:
        return jsonify(product)
    return jsonify({"error":"product not found"}), 404



@app.route("/product", methods=["post"])
def create_product():
    data = request.get_json()

    new_product ={
        "id": products[-1]["id"]+1 if products else 1,
        "name": data.get("name"),
        "description": data.get("description"),
        "price": data.get("price")
    }

    products.append(new_product)
    return jsonify(new_product), 201

@app.route('/products/<int:product_id>',methods=['PUT'])
def update_product(product_id):
    product = next((p for p in products if p["id"] == product_id), None)
    if product is None:
        return jsonify({"error":"product not found"}), 404

        data = request.get_json()

        product['name'] = data.get('name',product['name'])
        product['description'] = data.get('description', product['description'])
        product['price'] = data.get('price',product['price'])

        return jsonify(product), 200




@app.route("/products/<int:product_id>",methods=["DELETE"])
def delete_product(product_id):
    global products

    products = [p for p in products if p["id"] != product_id]
    return jsonify({"message": "product deleted"}), 200

    

if __name__ == "__main__":
    app.run(debug=True, port=5001)
