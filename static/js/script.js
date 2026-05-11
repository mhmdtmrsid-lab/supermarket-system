/* Main JavaScript for Supermarket Management System */

const API_BASE = '/api';
let allProducts = []; // Global cache for live search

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
}

function showAlert(elementId, message, type='info') {
    const el = document.getElementById(elementId);
    if (!el) return;
    el.style.display = 'block';
    el.textContent = message;
    el.className = `alert alert-${type}`;
    setTimeout(() => {
        el.style.display = 'none';
    }, 5000);
}

function formatCurrency(value) {
    return new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency: 'USD'
    }).format(value);
}

async function loadDashboard() {
    try {
        const data = await apiCall('/analytics/dashboard');
        if (data.status === 'success') {
            if (document.getElementById('total-products')) document.getElementById('total-products').textContent = data.data.inventory.total_products;
            if (document.getElementById('total-items')) document.getElementById('total-items').textContent = data.data.inventory.total_items;
            if (document.getElementById('total-transactions')) document.getElementById('total-transactions').textContent = data.data.checkout.total_transactions;
            if (document.getElementById('low-stock')) document.getElementById('low-stock').textContent = data.data.inventory.low_stock_count;
            if (document.getElementById('near-expiry')) document.getElementById('near-expiry').textContent = data.data.inventory.near_expiry_count;
            if (document.getElementById('expired')) document.getElementById('expired').textContent = data.data.inventory.expired_count;
        }
    } catch (error) {
        showNotification('Error loading dashboard: ' + error, 'error');
    }
}

// ============== PRODUCT FUNCTIONS ==============
async function loadProducts() {
    try {
        const data = await apiCall('/products');
        if (data.status === 'success') {
            allProducts = data.data;
            renderProductsTable(data.data);
            loadProductsExtra();
        }
    } catch (error) {
        showNotification('Error loading products: ' + error, 'error');
    }
}

function loadProductsExtra() {
    apiCall('/products/top-selling?n=5').then(data => {
        if(data && data.status === 'success') {
            const tbody = document.getElementById('top-selling');
            if(tbody) {
                tbody.innerHTML = '';
                data.data.forEach(p => {
                    tbody.innerHTML += `<tr><td>${p.name}</td><td>${p.sales_count}</td><td>${formatCurrency(p.total_revenue)}</td></tr>`;
                });
            }
        }
    });

    apiCall('/products/near-expiry?n=5').then(data => {
        if(data && data.status === 'success') {
            const tbody = document.getElementById('near-expiry');
            if(tbody) {
                tbody.innerHTML = '';
                data.data.forEach(p => {
                    tbody.innerHTML += `<tr><td>${p.name}</td><td><span class="badge badge-warning">${p.expiry_days}</span></td><td>${p.quantity}</td></tr>`;
                });
            }
        }
    });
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

function filterProducts() {
    const query = document.getElementById('live-search').value.toLowerCase();
    const filtered = allProducts.filter(p => 
        p.name.toLowerCase().includes(query) || 
        p.barcode.toLowerCase().includes(query)
    );
    renderProductsTable(filtered);
}

function editProduct(productId) {
    const product = allProducts.find(p => p.id === productId);
    if (!product) return;
    
    document.getElementById('edit-id').value = product.id;
    document.getElementById('edit-name').value = product.name;
    document.getElementById('edit-price').value = product.price;
    document.getElementById('edit-quantity').value = product.quantity;
    document.getElementById('edit-expiry_date').value = product.expiry_date || '';
    document.getElementById('edit-barcode-display').textContent = `(Barcode: ${product.barcode})`;
    
    document.getElementById('edit-modal').style.display = 'flex';
}

function closeEditModal() {
    document.getElementById('edit-modal').style.display = 'none';
}

async function deleteProduct(productId) {
    if (confirm('Are you sure you want to delete this product?')) {
        try {
            const data = await apiCall(`/products/${productId}`, { method: 'DELETE' });
            if (data.status === 'success') {
                alert('Product deleted successfully');
                loadProducts();
            } else {
                alert(data.message || 'Error deleting product');
            }
        } catch (error) {
            alert('Error deleting product');
        }
    }
}

// ============== EVENT LISTENERS ==============
document.addEventListener('DOMContentLoaded', function() {
    const path = window.location.pathname;

    if (path === '/' || path.includes('dashboard')) {
        loadDashboard();
        setInterval(loadDashboard, 30000);
    } else if (path.includes('products')) {
        loadProducts();
        
        // Add Product Form Submit
        const addForm = document.getElementById('add-product-form');
        if (addForm) {
            addForm.addEventListener('submit', async (e) => {
                e.preventDefault();
                const btn = addForm.querySelector('button[type="submit"]');
                btn.disabled = true;
                btn.textContent = 'Adding...';
                
                try {
                    const data = await apiCall('/products', {
                        method: 'POST',
                        body: JSON.stringify({
                            name: document.getElementById('name').value,
                            price: document.getElementById('price').value,
                            quantity: document.getElementById('quantity').value,
                            expiry_date: document.getElementById('expiry_date').value
                        })
                    });
                    
                    if (data.status === 'success') {
                        showAlert('add-alert', data.message, 'success');
                        addForm.reset();
                        loadProducts(); // Refresh list immediately
                    } else {
                        showAlert('add-alert', data.message || 'Error occurred', 'danger');
                    }
                } catch(err) {
                    showAlert('add-alert', 'Network error occurred', 'danger');
                } finally {
                    btn.disabled = false;
                    btn.textContent = 'Add Product';
                }
            });
        }

        // Edit Product Form Submit
        const editForm = document.getElementById('edit-product-form');
        if (editForm) {
            editForm.addEventListener('submit', async (e) => {
                e.preventDefault();
                const id = document.getElementById('edit-id').value;
                const btn = editForm.querySelector('button[type="submit"]');
                btn.disabled = true;
                btn.textContent = 'Updating...';
                
                try {
                    const data = await apiCall(`/products/${id}`, {
                        method: 'PUT',
                        body: JSON.stringify({
                            name: document.getElementById('edit-name').value,
                            price: document.getElementById('edit-price').value,
                            quantity: document.getElementById('edit-quantity').value,
                            expiry_date: document.getElementById('edit-expiry_date').value
                        })
                    });
                    
                    if (data.status === 'success') {
                        showAlert('edit-alert', data.message, 'success');
                        setTimeout(() => {
                            closeEditModal();
                            loadProducts();
                        }, 1000);
                    } else {
                        showAlert('edit-alert', data.message || 'Error occurred', 'danger');
                    }
                } catch(err) {
                    showAlert('edit-alert', 'Network error occurred', 'danger');
                } finally {
                    btn.disabled = false;
                    btn.textContent = 'Update';
                }
            });
        }
        
    } else if (path.includes('checkout')) {
        loadCashiers();
        setInterval(loadCashiers, 5000);
    }
});

// ============== CHECKOUT FUNCTIONS ==============
async function loadCashiers() {
    try {
        const data = await apiCall('/cashiers');
        if (data.status === 'success') {
            const container = document.getElementById('cashiers-status');
            if (!container) return;
            container.innerHTML = '';
            data.data.forEach(cashier => {
                container.innerHTML += `
                    <div class="cashier-card">
                        <h4>${cashier.name}</h4>
                        <p><span>Queue Length:</span> <strong>${cashier.queue_length}</strong></p>
                        <p><span>Transactions:</span> <strong>${cashier.total_transactions}</strong></p>
                        <p><span>Revenue:</span> <strong>${formatCurrency(cashier.total_revenue)}</strong></p>
                        <p><span>Avg:</span> <strong>${formatCurrency(cashier.average_transaction)}</strong></p>
                    </div>
                `;
            });
        }
    } catch (error) {
        showNotification('Error loading cashiers: ' + error, 'error');
    }
}

async function getShortestQueue() {
    try {
        const data = await apiCall('/cashiers/shortest-queue');
        if (data.status === 'success') {
            document.getElementById('cashier-select').value = data.data.id;
            alert(`Shortest queue: ${data.data.name} (${data.data.queue_length} customers)`);
        }
    } catch (error) {
        showNotification('Error: ' + error, 'error');
    }
}
