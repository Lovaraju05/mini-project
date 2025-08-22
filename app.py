from flask import Flask, render_template, request, redirect, url_for, session, flash, get_flashed_messages
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
import os
import csv
import io

app = Flask(__name__)
app.secret_key = 'your_secret_key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///db.sqlite3'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# ------------------------- Models -------------------------

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(100))

class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    price = db.Column(db.Float)
    image = db.Column(db.String(100))

# ------------------------- Routes -------------------------

@app.route('/')
def index():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    products = Product.query.all()
    return render_template('index.html', products=products)

@app.route('/register', methods=['GET', 'POST'])
def register():
    message = ''
    if request.method == 'POST':
        username = request.form['username']
        password = generate_password_hash(request.form['password'])

        if User.query.filter_by(username=username).first():
            message = 'Username already exists'
        else:
            user = User(username=username, password=password)
            db.session.add(user)
            db.session.commit()
            return redirect(url_for('login'))

    return render_template('register.html', message=message)

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        user = User.query.filter_by(username=request.form['username']).first()
        if user and check_password_hash(user.password, request.form['password']):
            session['user_id'] = user.id
            return redirect(url_for('index'))
        else:
            error = 'Invalid credentials'
    return render_template('login.html', error=error)

@app.route('/logout')
def logout():
    session.pop('user_id', None)
    return redirect(url_for('login'))

@app.route('/add_to_cart/<int:product_id>')
def add_to_cart(product_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    if 'cart' not in session:
        session['cart'] = []
    session['cart'].append(product_id)
    session.modified = True
    return redirect(url_for('index'))

@app.route('/cart')
def cart():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    cart_items = []
    total = 0
    if 'cart' in session:
        for item_id in session['cart']:
            product = Product.query.get(item_id)
            if product:
                cart_items.append(product)
                total += product.price

    # Check for success message flag from query params
    order_success = request.args.get('success') == 'true'

    return render_template('cart.html', cart=cart_items, total=total, order_success=order_success)

@app.route('/checkout', methods=['POST'])
def checkout():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    # Get form data (can be used for saving orders later)
    name = request.form.get('name')
    address = request.form.get('address')
    phone = request.form.get('phone')

    # Clear cart after checkout
    session.pop('cart', None)

    # Redirect to cart page with success message
    return redirect(url_for('cart', success='true'))


@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if request.method == 'POST':
        file = request.files['file']
        if file and file.filename.endswith('.csv'):
            stream = io.StringIO(file.stream.read().decode("UTF8"), newline=None)
            csv_input = csv.DictReader(stream)
            for row in csv_input:
                product = Product(
                    name=row['name'],
                    price=float(row['price']),
                    image=row['image']
                )
                db.session.add(product)
            db.session.commit()
            flash("Products uploaded successfully!", "success")
            return redirect(url_for('index'))
    return render_template('upload.html')

# ------------------------- DB Setup -------------------------

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        if Product.query.count() == 0:
            db.session.add(Product(name='Cauliflower', price=30.0, image='cauliflower.jpg'))
            db.session.add(Product(name='Tomato', price=20.0, image='tomato.jpg'))
            db.session.add(Product(name='Potato', price=25.0, image='potato.jpg'))
            db.session.commit()
    app.run(debug=True)
