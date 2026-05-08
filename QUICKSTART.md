# Supermarket Management System - Quick Start Guide

## Windows Users

### Option 1: Using Batch Script (Easiest)
```batch
run.bat
```

### Option 2: Manual Setup
```bash
# Create virtual environment
python -m venv venv

# Activate it
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the app
python main.py
```

---

## macOS/Linux Users

### Option 1: Using Shell Script (Easiest)
```bash
chmod +x run.sh
./run.sh
```

### Option 2: Manual Setup
```bash
# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the app
python3 main.py
```

---

## After Starting

1. The application will show a menu
2. Select option **1** to run the web application
3. Open your browser and go to `http://localhost:5000`
4. You'll see the dashboard with sample data

---

## Menu Options

- **Option 1**: Web Application (Flask Server)
- **Option 2**: Data Structure Demonstrations
- **Option 3**: Algorithm Demonstrations
- **Option 4**: All Demos + Web Server
- **Option 5**: Exit

---

## Features You Can Try

### Dashboard
- View total products, inventory value, revenue
- See statistics for low stock, near expiry products

### Products Page
- View all products in a table
- Add new products
- Search by barcode or name
- View top selling and near-expiry products

### Checkout Page
- Select a cashier or auto-select shortest queue
- Process transactions
- Undo last transaction
- See cashier status in real-time

### Analytics Page
- View sales reports
- Top 5 selling products
- Products near expiry
- Low stock alerts
- Cashier performance metrics

---

## API Testing (Optional)

You can also test the REST API using curl or Postman:

```bash
# Get all products
curl http://localhost:5000/api/products

# Search by barcode
curl http://localhost:5000/api/products/search/barcode/001

# Get top selling products
curl http://localhost:5000/api/products/top-selling?n=5

# Get cashiers
curl http://localhost:5000/api/cashiers

# Get analytics
curl http://localhost:5000/api/analytics/dashboard
```

---

## Troubleshooting

### Port 5000 in use?
```bash
# Windows
netstat -ano | findstr :5000

# macOS/Linux
lsof -i :5000
```

### Dependencies not installing?
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Python not found?
Make sure Python 3.8+ is installed:
```bash
python --version
```

---

**Enjoy the Supermarket Management System!** 🛒
