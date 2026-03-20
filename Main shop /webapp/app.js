const tg = window.Telegram.WebApp;
const catalog = document.getElementById('product-grid');
const cartCount = document.getElementById('cart-count');
const totalPrice = document.getElementById('total-price');
const checkoutBar = document.getElementById('checkout-bar');

let cart = [];

// Mock products (in real app, fetch from API)
const products = [
    { id: 1, name: "Premium Hoodie", price: 150000, img: "https://images.unsplash.com/photo-1556821840-3a63f95609a7?w=400&q=80" },
    { id: 2, name: "Smart Watch", price: 450000, img: "https://images.unsplash.com/photo-1546868871-7041f2a55e12?w=400&q=80" },
    { id: 3, name: "Wireless Buds", price: 250000, img: "https://images.unsplash.com/photo-1590658268037-6bf12165a8df?w=400&q=80" },
    { id: 4, name: "Tech Backpack", price: 320000, img: "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=400&q=80" },
];

function init() {
    tg.expand();
    renderProducts();
}

function renderProducts() {
    catalog.innerHTML = products.map(p => `
        <div class="product-card">
            <img src="${p.img}" class="product-img" alt="${p.name}">
            <div class="product-name">${p.name}</div>
            <div class="product-price">${p.price.toLocaleString()} sum</div>
            <button class="add-btn" onclick="addToCart(${p.id})">+</button>
        </div>
    `).join('');
}

window.addToCart = (id) => {
    const product = products.find(p => p.id === id);
    cart.push(product);
    updateUI();
    tg.HapticFeedback.impactOccurred('light');
}

function updateUI() {
    cartCount.innerText = cart.length;
    const total = cart.reduce((sum, p) => sum + p.price, 0);
    totalPrice.innerText = total.toLocaleString();

    if (cart.length > 0) {
        checkoutBar.classList.add('show');
    } else {
        checkoutBar.classList.remove('show');
    }
}

document.getElementById('checkout-btn').addEventListener('click', () => {
    const items = cart.map(p => p.name).join(', ');
    const total = cart.reduce((sum, p) => sum + p.price, 0);
    
    // Send data back to Bot
    tg.sendData(JSON.stringify({
        action: 'checkout',
        items: items,
        total: total
    }));
    
    tg.close();
});

init();
