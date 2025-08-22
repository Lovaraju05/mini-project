from app import db, Product, app

with app.app_context():
    # 🔴 Delete all existing products
    Product.query.delete()
    db.session.commit()
    print("🗑️ All products deleted.")

    # ✅ Add new products
    new_products = [
        Product(name='Tomato', price=30.0, image='tomato.jpg'),
        Product(name='Beatroot', price=100.0, image='beatroot.jpg'),
        Product(name='Carrot', price=40.0, image='carrot.jpeg'),
        Product(name='Potato', price=45.0, image='potato.jpg'),
        Product(name='Sweet potato', price=100.0, image='sweet potato.jpeg'),
        Product(name='Redish', price=250.0, image='redish.jpeg'),
        Product(name='Spinach', price=40.0, image='spinach.jpeg'),
        Product(name='Bell papper', price=45.0, image='Bell papper.jpeg'),
        Product(name='Bringals', price=30.0, image='bringals.jpeg'),
        Product(name='Cauliflower ', price=100.0, image='cauliflower.jpg'),
        Product(name='Chillis', price=40.0, image='chills.jpeg'),
        Product(name='Garlic', price=45.0, image='garlic.jpeg'),
        Product(name='Onions', price=100.0, image='onions.jpeg'),
        Product(name='Shallots', price=250.0, image='shallots.jpeg'),
        Product(name='Spinach', price=40.0, image='spinach.jpeg'),
        Product(name='Turnip', price=100.0, image='turnimp.jpeg'),
        Product(name='Broccali', price=150.0, image='Brocali.jpg')
    ]

    db.session.add_all(new_products)
    db.session.commit()
    print("✅ New products added successfully.")

