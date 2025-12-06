<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>My E-Commerce Store</title>
  <style>
    body { margin: 0; font-family: Arial, sans-serif; }
    header { background: #222; color: #fff; padding: 15px; display: flex; justify-content: space-between; align-items: center; }
    header h1 { margin: 0; }
    nav a { color: #fff; margin: 0 10px; text-decoration: none; }
    .hero { background: url('https://via.placeholder.com/1200x400') no-repeat center/cover; color: white; text-align: center; padding: 100px 20px; }
    .products { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 20px; padding: 20px; }
    .product { border: 1px solid #ddd; padding: 15px; text-align: center; }
    footer { background: #222; color: #fff; text-align: center; padding: 15px; margin-top: 20px; }
  </style>
</head>
<body>
  <header>
    <h1>MyStore</h1>
    <nav>
      <a href="#">Home</a>
      <a href="#">Shop</a>
      <a href="#">Deals</a>
      <a href="#">Cart</a>
      <a href="#">Login</a>
    </nav>
  </header>

  <section class="hero">
    <h2>Welcome to MyStore</h2>
    <p>Best Deals. Best Products. Just for You.</p>
    <button>Shop Now</button>
  </section>

  <section class="products">
    <div class="product">
      <img src="https://via.placeholder.com/200" alt="Product 1">
      <h3>Product 1</h3>
      <p>$19.99</p>
      <button>Add to Cart</button>
    </div>
    <div class="product">
      <img src="https://via.placeholder.com/200" alt="Product 2">
      <h3>Product 2</h3>
      <p>$29.99</p>
      <button>Add to Cart</button>
    </div>
    <div class="product">
      <img src="https://via.placeholder.com/200" alt="Product 3">
      <h3>Product 3</h3>
      <p>$39.99</p>
      <button>Add to Cart</button>
    </div>
  </section>

  <footer>
    <p>&copy; 2025 MyStore | All Rights Reserved</p>
  </footer>
</body>
</html>
