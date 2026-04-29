from flask import Flask, render_template_string, request, redirect
from datetime import datetime
import uuid

app = Flask(__name__)

repair_orders = {}

layout = """
<!DOCTYPE html>
<html>
<head>
    <title>FixFlow Tech Repair</title>
    <style>
        body { font-family: Arial; margin: 0; background: #f4f6f8; color: #222; }
        nav { background: #111827; padding: 15px; }
        nav a { color: white; margin-right: 15px; text-decoration: none; font-weight: bold; }
        .container { padding: 30px; max-width: 1000px; margin: auto; background: white; min-height: 80vh; }
        .card { background: #f9fafb; padding: 20px; margin: 15px 0; border-left: 5px solid #2563eb; }
        input, textarea, select { width: 100%; padding: 10px; margin: 8px 0; }
        button { background: #2563eb; color: white; border: none; padding: 12px 18px; cursor: pointer; }
    </style>
</head>
<body>
<nav>
    <a href="/">Home</a>
    <a href="/services">Services</a>
    <a href="/basic-clean">Basic Clean</a>
    <a href="/deep-clean">Deep Clean</a>
    <a href="/restoration">Restoration</a>
    <a href="/replacement">Replacement</a>
    <a href="/accessories">Accessories</a>
    <a href="/start-repair">Start Repair</a>
    <a href="/repair-status">Repair Status</a>
    <a href="/about">About</a>
    <a href="/contact">Contact</a>
</nav>
<div class="container">
    {{ content|safe }}
</div>
</body>
</html>
"""

def page(content):
    return render_template_string(layout, content=content)

@app.route("/")
def home():
    return page("""
    <h1>FixFlow Tech Repair</h1>
    <p>Cloud-based repair services for laptops, phones, tablets, consoles, and accessories.</p>
    <div class="card">
        <h2>Ship it. We fix it. We ship it back.</h2>
        <p>Customers send their device to FixFlow for cleaning, restoration, replacement, or accessory services.</p>
    </div>
    """)

@app.route("/services")
def services():
    return page("""
    <h1>Our Services</h1>
    <div class="card"><h2>Basic Clean</h2><p>Surface cleaning, dust removal, and exterior wipe down.</p></div>
    <div class="card"><h2>Deep Clean</h2><p>Internal dust removal, port cleaning, fan cleaning, and thermal inspection.</p></div>
    <div class="card"><h2>Restoration</h2><p>Device refresh, performance cleanup, cosmetic improvement, and repair planning.</p></div>
    <div class="card"><h2>Replacement</h2><p>Replacement for screens, batteries, keyboards, charging ports, and other parts.</p></div>
    """)

@app.route("/basic-clean")
def basic_clean():
    return page("<h1>Basic Clean</h1><p>Includes exterior cleaning, keyboard wipe down, screen cleaning, and dust removal.</p>")

@app.route("/deep-clean")
def deep_clean():
    return page("<h1>Deep Clean</h1><p>Includes internal cleaning, fan dust removal, port cleaning, and thermal paste inspection.</p>")

@app.route("/restoration")
def restoration():
    return page("<h1>Restoration</h1><p>Includes performance cleanup, device refresh, cosmetic restoration, and repair recommendations.</p>")

@app.route("/replacement")
def replacement():
    return page("<h1>Replacement Services</h1><p>We replace batteries, screens, keyboards, charging ports, storage drives, and other components.</p>")

@app.route("/accessories")
def accessories():
    return page("""
    <h1>Accessories & Inventory</h1>
    <div class="card"><h2>USB-C Charger</h2><p>Stock: 15 | Price: $19.99</p></div>
    <div class="card"><h2>Cleaning Kit</h2><p>Stock: 20 | Price: $9.99</p></div>
    <div class="card"><h2>Laptop Battery</h2><p>Stock: 8 | Price: $49.99</p></div>
    <div class="card"><h2>Thermal Paste</h2><p>Stock: 12 | Price: $7.99</p></div>
    """)

@app.route("/start-repair", methods=["GET", "POST"])
def start_repair():
    if request.method == "POST":
        order_id = str(uuid.uuid4())[:8].upper()
        repair_orders[order_id] = {
            "name": request.form["name"],
            "email": request.form["email"],
            "device": request.form["device"],
            "service": request.form["service"],
            "issue": request.form["issue"],
            "status": "Repair request received",
            "date": datetime.now().strftime("%Y-%m-%d")
        }
        return redirect(f"/confirmation/{order_id}")

    return page("""
    <h1>Start a Repair</h1>
    <form method="POST">
        <input name="name" placeholder="Full Name" required>
        <input name="email" placeholder="Email Address" required>
        <input name="device" placeholder="Device Type / Model" required>
        <select name="service">
            <option>Basic Clean</option>
            <option>Deep Clean</option>
            <option>Restoration</option>
            <option>Replacement</option>
            <option>Accessories</option>
        </select>
        <textarea name="issue" placeholder="Describe the issue or service needed" required></textarea>
        <button type="submit">Submit Repair Request</button>
    </form>
    """)

@app.route("/confirmation/<order_id>")
def confirmation(order_id):
    return page(f"""
    <h1>Repair Request Submitted</h1>
    <p>Your repair order has been created.</p>
    <div class="card">
        <h2>Order ID: {order_id}</h2>
        <p>Use this ID on the Repair Status page.</p>
    </div>
    """)

@app.route("/repair-status", methods=["GET", "POST"])
def repair_status():
    result = ""
    if request.method == "POST":
        order_id = request.form["order_id"].upper()
        order = repair_orders.get(order_id)
        if order:
            result = f"""
            <div class="card">
                <h2>Order Found</h2>
                <p><b>Name:</b> {order['name']}</p>
                <p><b>Device:</b> {order['device']}</p>
                <p><b>Service:</b> {order['service']}</p>
                <p><b>Status:</b> {order['status']}</p>
                <p><b>Date Submitted:</b> {order['date']}</p>
            </div>
            """
        else:
            result = "<p>No repair order found with that ID.</p>"

    return page(f"""
    <h1>Repair Status Lookup</h1>
    <form method="POST">
        <input name="order_id" placeholder="Enter Order ID" required>
        <button type="submit">Check Status</button>
    </form>
    {result}
    """)

@app.route("/about")
def about():
    return page("""
    <h1>About FixFlow</h1>
    <p>FixFlow Tech Repair is a cloud-hosted technology repair business concept built for ITSS 4371.</p>
    <p>This project demonstrates website hosting, service pages, customer request handling, inventory representation, and database-ready repair tracking.</p>
    """)

@app.route("/contact")
def contact():
    return page("""
    <h1>Contact Us</h1>
    <p>Email: support@fixflowtech.com</p>
    <p>Phone: 555-123-4567</p>
    <p>Shipping Address: 123 Cloud Repair Lane, Dallas, TX</p>
    """)

if __name__ == "__main__":
    app.run(debug=True)