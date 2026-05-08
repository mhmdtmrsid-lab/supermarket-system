/* Main JavaScript for Supermarket Management System */

// API Configuration
const API_BASE = '/api';

// Utility Functions
async function apiCall(endpoint, options = {}) {
    const response = await fetch(`${API_BASE}${endpoint}`, {
        headers: {
            'Content-Type': 'application/json',
            ...options.headers
        },
        ...options
    });
    return response.json();
}

function showNotification(message, type = 'info') {
    console.log(`[${type.toUpperCase()}] ${message}`);
    // Can be enhanced with toast notifications
}

function formatCurrency(value) {
    return new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency: 'USD'
    }).format(value);
}

function formatDate(dateString) {
    const options = { year: 'numeric', month: 'short', day: 'numeric', hour: '2-digit', minute: '2-digit' };
    return new Date(dateString).toLocaleDateString('en-US', options);
}

// Dashboard Functions
async function loadDashboard() {
    try {
        const data = await apiCall('/analytics/dashboard');
        if (data.status === 'success') {
            updateDashboardStats(data.data);
        }
    } catch (error) {
        showNotification('Error loading dashboard: ' + error, 'error');
    }
}

function updateDashboardStats(stats) {
    if (document.getElementById('total-products')) {
        document.getElementById('total-products').textContent = stats.inventory.total_products;
    }
    if (document.getElementById('total-items')) {
        document.getElementById('total-items').textContent = stats.inventory.total_items;
    }
    if (document.getElementById('total-transactions')) {
        document.getElementById('total-transactions').textContent = stats.checkout.total_transactions;
    }
    if (document.getElementById('low-stock')) {
        document.getElementById('low-stock').textContent = stats.inventory.low_stock_count;
    }
    if (document.getElementById('near-expiry')) {
        document.getElementById('near-expiry').textContent = stats.inventory.near_expiry_count;
    }
    if (document.getElementById('expired')) {
        document.getElementById('expired').textContent = stats.inventory.expired_count;
    }
}

// Product Functions
async function loadProducts() {
    try {
        const data = await apiCall('/products');
        if (data.status === 'success') {
            renderProductsTable(data.data);
        }
    } catch (error) {
        showNotification('Error loading products: ' + error, 'error');
    }
}

function renderProductsTable(products) {
    const tbody = document.getElementById('products-table-body');
    if (!tbody) return;

    tbody.innerHTML = '';
    products.forEach(product => {
        const row = document.createElement('tr');
        row.innerHTML = `
            <td>${product.id}</td>
            <td>${product.barcode}</td>
            <td>${product.name}</td>
            <td>${formatCurrency(product.price)}</td>
            <td>${product.quantity}</td>
            <td>${product.sales_count}</td>
            <td>${product.expiry_days}</td>
            <td>
                ${product.is_expired ? '<span class="badge badge-danger">Expired</span>' :
                  product.is_near_expiry ? '<span class="badge badge-warning">Near Expiry</span>' :
                  product.quantity < 10 ? '<span class="badge badge-info">Low Stock</span>' :
                  '<span class="badge badge-success">OK</span>'}
            </td>
            <td>
                <button class="btn btn-sm btn-info" onclick="editProduct(${product.id})">Edit</button>
                <button class="btn btn-sm btn-danger" onclick="deleteProduct(${product.id})">Delete</button>
            </td>
        `;
        tbody.appendChild(row);
    });
}

function editProduct(productId) {
    showNotification('Edit feature coming soon for product ' + productId, 'info');
}

async function deleteProduct(productId) {
    if (confirm('Are you sure you want to delete this product?')) {
        try {
            const data = await apiCall(`/products/${productId}`, { method: 'DELETE' });
            if (data.status === 'success') {
                showNotification('Product deleted successfully', 'success');
                loadProducts();
            }
        } catch (error) {
            showNotification('Error deleting product: ' + error, 'error');
        }
    }
}

// Checkout Functions
async function loadCashiers() {
    try {
        const data = await apiCall('/cashiers');
        if (data.status === 'success') {
            renderCashiersStatus(data.data);
        }
    } catch (error) {
        showNotification('Error loading cashiers: ' + error, 'error');
    }
}

function renderCashiersStatus(cashiers) {
    const container = document.getElementById('cashiers-status');
    if (!container) return;

    container.innerHTML = '';
    cashiers.forEach(cashier => {
        const card = document.createElement('div');
        card.className = 'cashier-card';
        card.innerHTML = `
            <h4>${cashier.name}</h4>
            <p><span>Queue Length:</span> <strong>${cashier.queue_length}</strong></p>
            <p><span>Transactions:</span> <strong>${cashier.total_transactions}</strong></p>
            <p><span>Revenue:</span> <strong>${formatCurrency(cashier.total_revenue)}</strong></p>
            <p><span>Avg:</span> <strong>${formatCurrency(cashier.average_transaction)}</strong></p>
        `;
        container.appendChild(card);
    });
}

async function getShortestQueue() {
    try {
        const data = await apiCall('/cashiers/shortest-queue');
        if (data.status === 'success') {
            document.getElementById('cashier-select').value = data.data.id;
            showNotification(`Shortest queue: ${data.data.name} (${data.data.queue_length} customers)`, 'info');
        }
    } catch (error) {
        showNotification('Error: ' + error, 'error');
    }
}

// Page Load Event
document.addEventListener('DOMContentLoaded', function() {
    // Auto-load appropriate data based on current page
    const path = window.location.pathname;

    if (path === '/' || path.includes('dashboard')) {
        loadDashboard();
        setInterval(loadDashboard, 30000); // Refresh every 30 seconds
    } else if (path.includes('products')) {
        loadProducts();
    } else if (path.includes('checkout')) {
        loadCashiers();
        setInterval(loadCashiers, 5000); // Refresh every 5 seconds
    }
});

// Export/Print functions
function exportToCSV(filename, data) {
    const csv = Papa.unparse(data);
    const blob = new Blob([csv], { type: 'text/csv' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = filename;
    a.click();
}

function printTable() {
    window.print();
}

// Real-time updates for checkout
function startCheckoutUpdates() {
    const checkoutContainer = document.querySelector('.checkout-container');
    if (checkoutContainer) {
        setInterval(() => {
            loadCashiers();
        }, 5000);
    }
}

// Initialize on page load
window.addEventListener('load', function() {
    startCheckoutUpdates();
});
