# 🛒 Supermarket Management System

A professional, production-quality supermarket management system built with Python, featuring advanced data structures, algorithms, and a modern web interface using Flask, HTML, and CSS.

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Project Structure](#project-structure)
- [Data Structures](#data-structures)
- [Algorithms](#algorithms)
- [Installation & Setup](#installation--setup)
- [Running the Application](#running-the-application)
- [API Endpoints](#api-endpoints)
- [Usage Examples](#usage-examples)
- [Technical Specifications](#technical-specifications)
- [Time Complexity Analysis](#time-complexity-analysis)
- [Screenshots](#screenshots)

---

## 🎯 Overview

This Supermarket Management System is a comprehensive solution for managing retail operations, including:

- **Product Management**: Track inventory, pricing, expiry dates, and sales
- **Shopping Cart System**: Add/remove items with undo functionality
- **Checkout Process**: Multiple cashier queues with smart queue assignment
- **Analytics & Reporting**: Real-time insights into sales, inventory, and cashier performance
- **Data Structures**: Custom implementation of LinkedList, Stack, Queue, MaxHeap, MinHeap
- **Algorithms**: Binary Search, Quick Sort, Merge Sort

---

## ✨ Features

### 1. **Product Management**
- ✅ Add, update, delete products
- ✅ Barcode tracking and search (Binary Search)
- ✅ Price and quantity management
- ✅ Expiry date tracking
- ✅ Sales count and revenue tracking

### 2. **Shopping Cart**
- ✅ LinkedList-based cart implementation
- ✅ O(1) add/remove operations
- ✅ Undo functionality using Stack
- ✅ Real-time total calculation

### 3. **Checkout System**
- ✅ Multiple cashier queues
- ✅ Smart queue assignment (MinHeap)
- ✅ Transaction processing
- ✅ Undo transactions
- ✅ Payment tracking

### 4. **Analytics & Reporting**
- ✅ Dashboard with KPIs
- ✅ Top 5 selling products (MaxHeap)
- ✅ Products near expiry (MinHeap)
- ✅ Low stock alerts
- ✅ Cashier performance metrics
- ✅ Revenue reports

### 5. **Web Interface**
- ✅ Modern, responsive design
- ✅ Real-time updates
- ✅ Interactive dashboard
- ✅ Forms for data entry
- ✅ Data visualization

---

## 📁 Project Structure

```
supermarket-system/
│
├── app/
│   ├── __init__.py                 # Flask app factory
│   ├── routes.py                   # API & Web routes
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── product.py              # Product model
│   │   ├── customer.py             # Customer model
│   │   ├── cart.py                 # Shopping cart (LinkedList)
│   │   └── cashier.py              # Cashier & Transaction
│   │
│   ├── data_structures/
│   │   ├── __init__.py
│   │   ├── linked_list.py          # LinkedList implementation
│   │   ├── stack.py                # Stack implementation
│   │   ├── queue.py                # Queue implementation
│   │   ├── max_heap.py             # MaxHeap implementation
│   │   └── min_heap.py             # MinHeap implementation
│   │
│   ├── algorithms/
│   │   ├── __init__.py
│   │   ├── searching.py            # Binary search, Linear search
│   │   └── sorting.py              # QuickSort, MergeSort
│   │
│   └── services/
│       ├── __init__.py
│       ├── inventory_service.py    # Product management
│       ├── checkout_service.py     # Checkout operations
│       └── analytics_service.py    # Reports & analytics
│
├── templates/
│   ├── base.html                   # Base template
│   ├── dashboard.html              # Dashboard page
│   ├── products.html               # Products management
│   ├── checkout.html               # Checkout interface
│   └── analytics.html              # Analytics & reports
│
├── static/
│   ├── css/
│   │   └── style.css               # Styling
│   └── js/
│       └── script.js               # Client-side logic
│
├── main.py                         # Application entry point
├── requirements.txt                # Python dependencies
└── README.md                       # This file
```

---

## 🧱 Data Structures

### 1. **LinkedList** (Shopping Cart)
```python
# Location: app/data_structures/linked_list.py

Operations:
- insert_at_head()     # O(1)
- insert_at_tail()     # O(n)
- delete_at_position() # O(n)
- search()             # O(n)

Use Case: Cart items management
```

### 2. **Stack** (Undo Operations)
```python
# Location: app/data_structures/stack.py

Operations:
- push()      # O(1)
- pop()       # O(1)
- peek()      # O(1)
- is_empty()  # O(1)

Use Case: Undo transactions, undo cart changes
```

### 3. **Queue** (Cashier Queues)
```python
# Location: app/data_structures/queue.py

Operations:
- enqueue()   # O(1)
- dequeue()   # O(n) - due to list implementation
- peek()      # O(1)
- size()      # O(1)

Use Case: Customer queues at each cashier
```

### 4. **MaxHeap** (Top Selling Products)
```python
# Location: app/data_structures/max_heap.py

Operations:
- insert()      # O(log n)
- delete_max()  # O(log n)
- peek_max()    # O(1)
- get_top_n()   # O(n log n)

Use Case: Find top selling products efficiently
```

### 5. **MinHeap** (Nearest Expiry, Shortest Queue)
```python
# Location: app/data_structures/min_heap.py

Operations:
- insert()      # O(log n)
- delete_min()  # O(log n)
- peek_min()    # O(1)
- get_top_n()   # O(n log n)

Use Case: Find products near expiry, shortest cashier queue
```

---

## 🔍 Algorithms

### 1. **Binary Search**
```python
# Location: app/algorithms/searching.py

Algorithm: Binary Search
Time Complexity: O(log n)
Space Complexity: O(1)

Use Case: Search products by barcode in sorted array
```

**Example:**
```python
from app.algorithms import binary_search
result = binary_search([100, 105, 110, 115], 110)  # Returns 2
```

### 2. **Quick Sort**
```python
# Location: app/algorithms/sorting.py

Algorithm: Quick Sort
Time Complexity: O(n log n) average, O(n²) worst
Space Complexity: O(log n) - recursion stack

Use Case: Sort products by price
```

### 3. **Merge Sort**
```python
# Location: app/algorithms/sorting.py

Algorithm: Merge Sort
Time Complexity: O(n log n) guaranteed
Space Complexity: O(n) - temporary arrays

Use Case: Sort products by sales count, guaranteed performance
```

---

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8+
- pip (Python package manager)
- Git (optional)

### Step 1: Clone or Download the Project
```bash
cd supermarket-system
```

### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run the Application
```bash
python main.py
```

---

## 🎮 Running the Application

The application provides multiple options:

### Option 1: Web Interface Only
```bash
python main.py
# Select option 1 from menu
# Open browser at http://localhost:5000
```

### Option 2: View Data Structure Demo
```bash
python main.py
# Select option 2 from menu
# See LinkedList, Stack, Queue, MaxHeap, MinHeap demonstrations
```

### Option 3: View Algorithm Demo
```bash
python main.py
# Select option 3 from menu
# See Binary Search, MergeSort, QuickSort demonstrations
```

### Option 4: All Demos + Web Server
```bash
python main.py
# Select option 4 from menu
# See all demos, then start web server
```

---

## 🌐 API Endpoints

### Product Endpoints

#### Get All Products
```
GET /api/products
Response: { status: "success", data: [...] }
```

#### Add Product
```
POST /api/products
Body: {
    "barcode": "001",
    "name": "Milk",
    "price": 3.99,
    "quantity": 50,
    "expiry_date": "2024-12-31"
}
Response: { status: "success", data: {...} }
```

#### Search by Barcode
```
GET /api/products/search/barcode/001
Response: { status: "success", data: {...} }
```

#### Get Top Selling
```
GET /api/products/top-selling?n=5
Response: { status: "success", data: [...] }
```

#### Get Near Expiry
```
GET /api/products/near-expiry?n=5
Response: { status: "success", data: [...] }
```

### Checkout Endpoints

#### Process Checkout
```
POST /api/checkout
Body: {
    "cashier_id": 1,
    "customer_id": 5000,
    "product_id": 1000,
    "quantity": 2
}
Response: { status: "success", data: {...} }
```

#### Get Shortest Queue
```
GET /api/cashiers/shortest-queue
Response: { status: "success", data: {...} }
```

#### Undo Transaction
```
POST /api/checkout/undo/1
Response: { status: "success", data: {...} }
```

### Analytics Endpoints

#### Dashboard Stats
```
GET /api/analytics/dashboard
Response: { status: "success", data: {...} }
```

#### Sales Report
```
GET /api/analytics/sales
Response: { status: "success", data: {...} }
```

#### Inventory Report
```
GET /api/analytics/inventory
Response: { status: "success", data: {...} }
```

#### Summary Report
```
GET /api/analytics/summary
Response: { status: "success", data: {...} }
```

---

## 💻 Usage Examples

### Example 1: Add a Product and Search
```python
from app import create_app
from app.models import Product

app = create_app()

# Create a product
product = Product("001", "Milk", 3.99, 50)
app.inventory_service.add_product(product)

# Search by barcode (Binary Search - O(log n))
result = app.inventory_service.search_product_by_barcode("001")
print(result)  # Milk ($3.99) - Qty: 50
```

### Example 2: Shopping Cart with LinkedList
```python
from app.models import Cart, Product

product1 = Product("002", "Bread", 2.49, 30)
product2 = Product("003", "Eggs", 4.99, 25)

cart = Cart(customer_id=5000)
cart.add_item(product1, 2)  # LinkedList O(1)
cart.add_item(product2, 1)  # LinkedList O(1)

print(cart.get_total_price())  # 9.97
print(cart.get_item_count())   # 2 items
```

### Example 3: Undo Operations with Stack
```python
from app.models import Cashier

cashier = Cashier("Cashier-1")

# Process transactions
transaction1 = Transaction(5000, items, 50.00)
transaction2 = Transaction(5001, items, 75.00)

cashier.process_transaction(transaction1)
cashier.process_transaction(transaction2)

# Undo last transaction (Stack - O(1))
undone = cashier.undo_last_transaction()
print(undone)  # Transaction #10001 undone
```

### Example 4: Find Shortest Queue with MinHeap
```python
# MinHeap automatically finds cashier with shortest queue - O(log n)
shortest = checkout_service.get_shortest_queue()
print(shortest)  # Cashier with shortest queue
```

### Example 5: Get Top 5 Selling Products with MaxHeap
```python
# MaxHeap efficiently finds top products - O(n log n)
top_products = inventory_service.get_top_selling_products(5)
for product in top_products:
    print(f"{product.name}: {product.sales_count} sales")
```

---

## 📊 Technical Specifications

### Backend
- **Language**: Python 3.8+
- **Framework**: Flask 2.3.0
- **Architecture**: Service-oriented with clean separation of concerns
- **Data Structures**: Custom implementations from scratch
- **Algorithms**: Manual implementations with O(n) analysis

### Frontend
- **HTML5**: Semantic markup
- **CSS3**: Responsive design with modern styling
- **JavaScript**: ES6+ for client-side interactivity
- **Design**: Mobile-first approach

### Database
- In-memory storage (can be extended to SQLite, PostgreSQL)
- Service layer for easy database migration

### Performance
- Optimized search operations using binary search
- Efficient sorting with O(n log n) algorithms
- Smart queue management with heaps
- Real-time analytics calculations

---

## ⏱️ Time Complexity Analysis

| Operation | Data Structure | Time Complexity | Space Complexity |
|-----------|----------------|-----------------|------------------|
| Add to Cart | LinkedList | O(1) | O(n) |
| Remove from Cart | LinkedList | O(n) | O(1) |
| Undo Operation | Stack | O(1) | O(n) |
| Add to Queue | Queue | O(1) | O(n) |
| Process Queue | Queue | O(n)* | O(1) |
| Search by Barcode | Binary Search | O(log n) | O(1) |
| Top 5 Products | MaxHeap | O(n log n) | O(n) |
| Shortest Queue | MinHeap | O(log n) | O(1) |
| Sort by Price | Quick Sort | O(n log n) avg | O(log n) |
| Sort by Sales | Merge Sort | O(n log n) | O(n) |

*O(n) due to Python list implementation; could be O(1) with proper deque

---

## 📈 System Architecture

```
┌─────────────────────────────────────────────────────┐
│           Web Browser (HTML/CSS/JS)                  │
│              (Dashboard, Products,                   │
│            Checkout, Analytics Pages)               │
└────────────────────┬────────────────────────────────┘
                     │
                     │ HTTP/REST API
                     │
┌────────────────────▼────────────────────────────────┐
│            Flask Web Application                     │
│  ┌──────────────────────────────────────────────┐   │
│  │          Routes & Controllers                │   │
│  │  (api_bp, web_bp)                           │   │
│  └──────────────────────────────────────────────┘   │
└────────────────────┬────────────────────────────────┘
                     │
        ┌────────────┼────────────┐
        │            │            │
        ▼            ▼            ▼
  ┌──────────┐ ┌──────────┐ ┌──────────┐
  │Inventory │ │Checkout  │ │Analytics │
  │ Service  │ │ Service  │ │ Service  │
  └────┬─────┘ └────┬─────┘ └────┬─────┘
       │             │             │
       ▼             ▼             ▼
  ┌─────────────────────────────────────────┐
  │            Models Layer                  │
  │  Product | Customer | Cart | Cashier    │
  │          Transaction                    │
  └─────────────────────────────────────────┘
       │
       ▼
  ┌──────────────────────────────────────────┐
  │        Data Structures Layer              │
  │  LinkedList | Stack | Queue              │
  │  MaxHeap    | MinHeap                    │
  └──────────────────────────────────────────┘
       │
       ▼
  ┌──────────────────────────────────────────┐
  │        Algorithms Layer                  │
  │  BinarySearch | QuickSort | MergeSort    │
  └──────────────────────────────────────────┘
```

---

## 📸 Screenshots

### Dashboard
```
Dashboard displaying:
- Total Products: 15
- Total Items: 450
- Inventory Value: $4,250.50
- Total Revenue: $25,430.00
- Transactions: 1,250
- Average Transaction: $20.34
- Low Stock: 3
- Near Expiry: 5
- Expired: 0
```

### Products Management
```
Products table with:
- Product ID, Barcode, Name
- Price, Quantity, Sales
- Expiry Days, Status
- Edit/Delete Actions
- Search functionality
- Top selling products
- Near expiry products
```

### Checkout Interface
```
Checkout system with:
- Cashier selection
- Transaction form
- Cashier status cards
- Recent transactions table
- Undo functionality
- Real-time queue updates
```

### Analytics & Reports
```
Reports showing:
- Sales summary
- Top 5 selling products
- Products near expiry
- Low stock alerts
- Cashier performance
- Revenue metrics
```

---

## 🔧 Troubleshooting

### Port 5000 Already in Use
```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# macOS/Linux
lsof -i :5000
kill -9 <PID>
```

### Virtual Environment Not Activating
```bash
# Make sure you're in the project directory
# Try full path:
python -m venv venv
```

### Flask Not Found
```bash
# Ensure virtual environment is activated
# Then reinstall:
pip install --upgrade pip
pip install -r requirements.txt
```

---

## 🎓 Learning Outcomes

After studying this project, you will understand:

1. ✅ **Data Structures**: How to implement and use LinkedList, Stack, Queue, MaxHeap, MinHeap
2. ✅ **Algorithms**: Binary Search, Quick Sort, Merge Sort, and their complexities
3. ✅ **Web Development**: Flask, HTML, CSS, JavaScript integration
4. ✅ **System Design**: Service-oriented architecture, clean code practices
5. ✅ **Algorithm Analysis**: Time and space complexity evaluation
6. ✅ **Real-world Applications**: Practical use of data structures and algorithms

---

## 📝 Code Quality

- ✅ Clean, readable code with comprehensive comments
- ✅ Type hints where applicable
- ✅ Proper error handling
- ✅ Modular design with separation of concerns
- ✅ RESTful API design
- ✅ Responsive web interface
- ✅ Production-ready structure

---

## 🤝 Contributing

Feel free to extend this project:

- Add database support (SQLite/PostgreSQL)
- Implement user authentication
- Add more algorithms (A*, Dijkstra, etc.)
- Create mobile app version
- Add email notifications
- Implement inventory auto-reordering
- Add barcode scanning integration

---

## 📄 License

This project is for educational purposes.

---

## 👨‍💼 Author

**Supermarket Management System**  
A comprehensive demonstration of data structures, algorithms, and web development best practices.

---

## 📞 Support

For questions or issues:
1. Check the troubleshooting section
2. Review the code comments
3. Refer to the API documentation above
4. Test individual components using the demo menu

---

**Happy Learning! 🎉**

Start the application and explore:
```bash
python main.py
```

Select option 1 for the web interface at `http://localhost:5000`
