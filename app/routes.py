from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token
from .models import db, User, Product, Purchase
from flask_jwt_extended import jwt_required, get_jwt_identity

main = Blueprint("main", __name__)

@main.route("/")
def home():
    return "API Running 🚀"

# REGISTER
@main.route("/register", methods=["POST"])
def register():
    data = request.get_json()

    username = data.get("username")
    password = data.get("password")
    role = data.get("role")

    existing_user = User.query.filter_by(username=username).first()
    if existing_user:
        return jsonify({"message": "User already exists"}), 400

    new_user = User(
        username=username,
        password=password,
        role=role
    )

    db.session.add(new_user)
    db.session.commit()

    return jsonify({"message": "User registered successfully"}), 201

# LOGIN
@main.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    username = data.get("username")
    password = data.get("password")

    user = User.query.filter_by(username=username, password=password).first()

    if not user:
        return jsonify({"message": "Invalid credentials"}), 401

    access_token = create_access_token(identity=str(user.id))

    return jsonify({
    "access_token": access_token,
    "role": user.role
})

    # PROTECTED ROUTE
@main.route("/profile", methods=["GET"])
@jwt_required()
def profile():
    current_user_id = get_jwt_identity()

    user = User.query.get(current_user_id)

    return jsonify({
        "id": user.id,
        "username": user.username
    })

     # ADD PRODUCT (Protected)
@main.route("/products", methods=["POST"])
@jwt_required()
def add_product():

    user_id = get_jwt_identity()

    data = request.get_json()

    product = Product(
        title=data.get("title"),
        price=data.get("price"),
        category=data.get("category"),
        file_url=data.get("file_url"),
        seller_id=user_id
    )

    db.session.add(product)
    db.session.commit()

    return jsonify({"message": "Product added successfully"})

    # GET seller PRODUCTS
@main.route("/seller/products", methods=["GET"])
@jwt_required()
def seller_products():

    user_id = get_jwt_identity()

    products = Product.query.filter_by(seller_id=user_id).all()

    result = []

    for p in products:
        result.append({
            "id": p.id,
            "title": p.title,
            "price": p.price,
            "category": p.category,
            "file_url": p.file_url
        })

    return jsonify(result)

    # DELETE PRODUCT
@main.route("/products/<int:id>", methods=["DELETE"])
@jwt_required()
def delete_product(id):

    product = Product.query.get(id)

    if not product:
        return jsonify({"message": "Product not found"}), 404

    db.session.delete(product)
    db.session.commit()

    return jsonify({"message": "Product deleted"})
    
    #MY PURCHASES
@main.route("/my-purchases", methods=["GET"])
@jwt_required()
def my_purchases():

    user_id = get_jwt_identity()

    purchases = Purchase.query.filter_by(user_id=user_id).all()

    result = []

    for purchase in purchases:
        product = Product.query.get(purchase.product_id)

        result.append({
            "title": product.title,
            "price": product.price,
            "file_url": product.file_url
        })

    return jsonify(result)

    # GET ALL PRODUCTS (Public Marketplace)
@main.route("/products", methods=["GET"])
def get_all_products():

    search = request.args.get("search")

    if search:
        products = Product.query.filter(
            Product.title.contains(search)
        ).all()
    else:
        products = Product.query.all()

    result = []

    for p in products:
        result.append({
            "id": p.id,
            "title": p.title,
            "price": p.price,
            "category": p.category,
            "file_url": p.file_url
        })

    return jsonify(result)

    #BUY PRODUCT
@main.route("/buy/<int:product_id>", methods=["POST"])
@jwt_required()
def buy_product(product_id):

    user_id = get_jwt_identity()

    purchase = Purchase(
        user_id=user_id,
        product_id=product_id
    )

    db.session.add(purchase)
    db.session.commit()

    return jsonify({"message": "Product purchased successfully"})
   