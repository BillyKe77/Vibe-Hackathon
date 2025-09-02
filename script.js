// API Configuration
const API_BASE_URL = 'http://localhost:5000';

// Global State
let currentSection = 'home';
let prices = [];
let tips = [];

// DOM Elements
const navLinks = document.querySelectorAll('.nav-link');
const sections = document.querySelectorAll('.section');
const navToggle = document.getElementById('nav-toggle');
const navMenu = document.getElementById('nav-menu');

// Initialize App
document.addEventListener('DOMContentLoaded', function() {
    initializeNavigation();
    initializeEventListeners();
    loadInitialData();
});

// Navigation Functions
function initializeNavigation() {
    navLinks.forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const sectionId = link.getAttribute('data-section');
            showSection(sectionId);
            updateActiveNavLink(link);
            closeMobileMenu();
        });
    });

    // Mobile menu toggle
    navToggle.addEventListener('click', () => {
        navMenu.classList.toggle('active');
        navToggle.classList.toggle('active');
    });
}

function showSection(sectionId) {
    sections.forEach(section => {
        section.classList.remove('active');
    });
    
    const targetSection = document.getElementById(sectionId);
    if (targetSection) {
        targetSection.classList.add('active');
        currentSection = sectionId;
        
        // Load section-specific data
        switch(sectionId) {
            case 'prices':
                loadPrices();
                break;
            case 'tips':
                loadTips();
                break;
            case 'marketplace':
                loadMarketplace();
                break;
            case 'reminders':
                loadReminders();
                break;
        }
    }
}

function updateActiveNavLink(activeLink) {
    navLinks.forEach(link => {
        link.classList.remove('active');
    });
    activeLink.classList.add('active');
}

function closeMobileMenu() {
    navMenu.classList.remove('active');
    navToggle.classList.remove('active');
}

// Event Listeners
function initializeEventListeners() {
    // Price form submission
    const priceForm = document.getElementById('price-form');
    if (priceForm) {
        priceForm.addEventListener('submit', handlePriceSubmit);
    }

    // Tip form submission
    const tipForm = document.getElementById('tip-form');
    if (tipForm) {
        tipForm.addEventListener('submit', handleTipSubmit);
    }

    // Price filters
    const filterPricesBtn = document.getElementById('filter-prices');
    if (filterPricesBtn) {
        filterPricesBtn.addEventListener('click', filterPrices);
    }

    // Tip filters
    const filterTipsBtn = document.getElementById('filter-tips');
    if (filterTipsBtn) {
        filterTipsBtn.addEventListener('click', filterTips);
    }
}

// API Functions
async function apiRequest(endpoint, options = {}) {
    const url = `${API_BASE_URL}${endpoint}`;
    const config = {
        headers: {
            'Content-Type': 'application/json',
            ...options.headers
        },
        ...options
    };

    try {
        showLoading();
        const response = await fetch(url, config);
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const data = await response.json();
        return data;
    } catch (error) {
        console.error('API request failed:', error);
        showToast('Error connecting to server. Please try again.', 'error');
        throw error;
    } finally {
        hideLoading();
    }
}

// Price Functions
async function loadPrices() {
    try {
        const data = await apiRequest('/prices/');
        prices = data;
        displayPrices(data);
        updatePriceStats();
    } catch (error) {
        console.error('Failed to load prices:', error);
    }
}

function displayPrices(priceData) {
    const container = document.getElementById('price-reports');
    const loading = document.getElementById('prices-loading');
    
    if (loading) {
        loading.style.display = 'none';
    }

    if (!priceData || priceData.length === 0) {
        container.innerHTML = '<div class="text-center" style="padding: 2rem; color: #666;">No price reports found.</div>';
        return;
    }

    container.innerHTML = priceData.map(price => `
        <div class="price-report">
            <div class="price-info">
                <h4>${price.commodity}</h4>
                <p>${price.region}${price.market_name ? ` • ${price.market_name}` : ''}</p>
            </div>
            <div class="price-amount">
                KES ${price.price}/${price.unit}
            </div>
            <div class="price-meta">
                <div>${formatDate(price.reported_at)}</div>
            </div>
        </div>
    `).join('');
}

async function updatePriceStats() {
    const commodity = document.getElementById('commodity-filter')?.value;
    const region = document.getElementById('region-filter')?.value;
    
    if (!commodity || !region) return;

    try {
        const [avgData, maxData, minData] = await Promise.all([
            apiRequest(`/prices/?commodity=${commodity}&region=${region}&agg=avg&days=7`),
            apiRequest(`/prices/?commodity=${commodity}&region=${region}&agg=max&days=7`),
            apiRequest(`/prices/?commodity=${commodity}&region=${region}&agg=min&days=7`)
        ]);

        document.getElementById('avg-price').textContent = avgData.value ? `KES ${avgData.value.toFixed(2)}` : '-';
        document.getElementById('max-price').textContent = maxData.value ? `KES ${maxData.value.toFixed(2)}` : '-';
        document.getElementById('min-price').textContent = minData.value ? `KES ${minData.value.toFixed(2)}` : '-';
    } catch (error) {
        console.error('Failed to load price stats:', error);
    }
}

async function handlePriceSubmit(e) {
    e.preventDefault();
    
    const formData = {
        commodity: document.getElementById('price-commodity').value,
        region: document.getElementById('price-region').value,
        price: parseFloat(document.getElementById('price-amount').value),
        unit: document.getElementById('price-unit').value,
        market_name: document.getElementById('price-market').value
    };

    try {
        await apiRequest('/prices/', {
            method: 'POST',
            body: JSON.stringify(formData)
        });
        
        showToast('Price submitted successfully!', 'success');
        document.getElementById('price-form').reset();
        loadPrices(); // Reload prices
    } catch (error) {
        console.error('Failed to submit price:', error);
    }
}

async function filterPrices() {
    const commodity = document.getElementById('commodity-filter').value;
    const region = document.getElementById('region-filter').value;
    
    let url = '/prices/';
    const params = new URLSearchParams();
    
    if (commodity) params.append('commodity', commodity);
    if (region) params.append('region', region);
    
    if (params.toString()) {
        url += '?' + params.toString();
    }

    try {
        const data = await apiRequest(url);
        displayPrices(data);
        updatePriceStats();
    } catch (error) {
        console.error('Failed to filter prices:', error);
    }
}

// Tip Functions
async function loadTips() {
    try {
        const data = await apiRequest('/tips/');
        tips = data;
        displayTips(data);
    } catch (error) {
        console.error('Failed to load tips:', error);
    }
}

function displayTips(tipData) {
    const container = document.getElementById('tips-list');
    const loading = document.getElementById('tips-loading');
    
    if (loading) {
        loading.style.display = 'none';
    }

    if (!tipData || tipData.length === 0) {
        container.innerHTML = '<div class="text-center" style="padding: 2rem; color: #666;">No tips found.</div>';
        return;
    }

    container.innerHTML = tipData.map(tip => `
        <div class="tip-card">
            <div class="tip-header">
                <h4 class="tip-title">${tip.title}</h4>
                <div class="tip-meta">
                    ${formatDate(tip.created_at)}
                </div>
            </div>
            <div class="tip-content">
                ${tip.content}
            </div>
            <div class="tip-tags">
                ${tip.crop ? `<span class="tip-tag">${tip.crop}</span>` : ''}
                ${tip.region ? `<span class="tip-tag">${tip.region}</span>` : ''}
            </div>
        </div>
    `).join('');
}

async function handleTipSubmit(e) {
    e.preventDefault();
    
    const formData = {
        title: document.getElementById('tip-title').value,
        content: document.getElementById('tip-content').value,
        crop: document.getElementById('tip-crop').value,
        region: document.getElementById('tip-region').value
    };

    try {
        await apiRequest('/tips/', {
            method: 'POST',
            body: JSON.stringify(formData)
        });
        
        showToast('Tip shared successfully!', 'success');
        document.getElementById('tip-form').reset();
        loadTips(); // Reload tips
    } catch (error) {
        console.error('Failed to submit tip:', error);
    }
}

async function filterTips() {
    const crop = document.getElementById('tip-crop-filter').value;
    const region = document.getElementById('tip-region-filter').value;
    
    let url = '/tips/';
    const params = new URLSearchParams();
    
    if (crop) params.append('crop', crop);
    if (region) params.append('region', region);
    
    if (params.toString()) {
        url += '?' + params.toString();
    }

    try {
        const data = await apiRequest(url);
        displayTips(data);
    } catch (error) {
        console.error('Failed to filter tips:', error);
    }
}

// Marketplace Functions
async function loadMarketplace() {
    try {
        const data = await apiRequest('/marketplace/');
        displayMarketplace(data);
    } catch (error) {
        console.error('Failed to load marketplace:', error);
    }
}

function displayMarketplace(products) {
    const container = document.getElementById('marketplace-products');
    const loading = document.getElementById('marketplace-loading');
    
    if (loading) {
        loading.style.display = 'none';
    }

    if (!products || products.length === 0) {
        container.innerHTML = '<div class="text-center" style="padding: 2rem; color: #666;">No products available.</div>';
        return;
    }

    container.innerHTML = products.map(product => `
        <div class="product-card" style="background: white; padding: 1.5rem; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); margin-bottom: 1rem;">
            <h4 style="color: #14532d; margin-bottom: 0.5rem;">${product.name}</h4>
            <p style="color: #666; margin-bottom: 1rem;">${product.description || 'No description available'}</p>
            <div style="display: flex; justify-content: space-between; align-items: center;">
                <span style="font-size: 1.2rem; font-weight: bold; color: #22c55e;">KES ${product.price}</span>
                <span style="color: #666;">${product.quantity_available} available</span>
            </div>
        </div>
    `).join('');
}

// Reminders Functions
async function loadReminders() {
    try {
        const data = await apiRequest('/reminders/');
        displayReminders(data);
    } catch (error) {
        console.error('Failed to load reminders:', error);
    }
}

function displayReminders(reminders) {
    const container = document.getElementById('reminders-list');
    const loading = document.getElementById('reminders-loading');
    
    if (loading) {
        loading.style.display = 'none';
    }

    if (!reminders || reminders.length === 0) {
        container.innerHTML = '<div class="text-center" style="padding: 2rem; color: #666;">No reminders set.</div>';
        return;
    }

    container.innerHTML = reminders.map(reminder => `
        <div class="reminder-card" style="background: white; padding: 1.5rem; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); margin-bottom: 1rem;">
            <h4 style="color: #14532d; margin-bottom: 0.5rem;">${reminder.title}</h4>
            <p style="color: #666; margin-bottom: 1rem;">${reminder.description || 'No description'}</p>
            <div style="display: flex; justify-content: space-between; align-items: center;">
                <span style="color: #22c55e; font-weight: 500;">${formatDate(reminder.reminder_date)}</span>
                <span class="tip-tag" style="background-color: ${reminder.priority === 'high' ? '#fef2f2' : reminder.priority === 'medium' ? '#fffbeb' : '#dcfce7'}; color: ${reminder.priority === 'high' ? '#dc2626' : reminder.priority === 'medium' ? '#d97706' : '#14532d'};">${reminder.priority}</span>
            </div>
        </div>
    `).join('');
}

// Utility Functions
function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-KE', {
        year: 'numeric',
        month: 'short',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    });
}

function showToast(message, type = 'info') {
    const container = document.getElementById('toast-container');
    const toast = document.createElement('div');
    toast.className = `toast ${type}`;
    toast.textContent = message;
    
    container.appendChild(toast);
    
    // Trigger animation
    setTimeout(() => toast.classList.add('show'), 100);
    
    // Remove after 3 seconds
    setTimeout(() => {
        toast.classList.remove('show');
        setTimeout(() => container.removeChild(toast), 300);
    }, 3000);
}

function showLoading() {
    document.getElementById('loading-overlay').classList.add('show');
}

function hideLoading() {
    document.getElementById('loading-overlay').classList.remove('show');
}

// Initial Data Loading
function loadInitialData() {
    // Load prices and tips on page load
    loadPrices();
    loadTips();
}

// Handle offline/online status
window.addEventListener('online', () => {
    showToast('Connection restored!', 'success');
});

window.addEventListener('offline', () => {
    showToast('You are offline. Some features may not work.', 'error');
});

// Service Worker Registration (for future PWA features)
if ('serviceWorker' in navigator) {
    window.addEventListener('load', () => {
        navigator.serviceWorker.register('/sw.js')
            .then(registration => {
                console.log('SW registered: ', registration);
            })
            .catch(registrationError => {
                console.log('SW registration failed: ', registrationError);
            });
    });
}
  
  
     

