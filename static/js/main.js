// College Library Management System - Main JavaScript

document.addEventListener('DOMContentLoaded', function () {
    // Initialize tooltips if Bootstrap tooltips are available
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Auto-hide alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert:not(.alert-permanent)');
    alerts.forEach(function (alert) {
        setTimeout(function () {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });

    // Form validation
    const forms = document.querySelectorAll('.needs-validation');
    Array.prototype.slice.call(forms).forEach(function (form) {
        form.addEventListener('submit', function (event) {
            if (!form.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            }
            form.classList.add('was-validated');
        }, false);
    });

    // Confirmation dialogs for important actions
    const deleteButtons = document.querySelectorAll('.btn-delete-confirm');
    deleteButtons.forEach(function (btn) {
        btn.addEventListener('click', function (e) {
            if (!confirm('Are you sure you want to delete this item?')) {
                e.preventDefault();
            }
        });
    });

    // Search functionality with debounce
    const searchInput = document.getElementById('search-input');
    if (searchInput) {
        let searchTimeout;
        searchInput.addEventListener('input', function () {
            clearTimeout(searchTimeout);
            searchTimeout = setTimeout(function () {
                // Perform search
                console.log('Searching for:', searchInput.value);
            }, 300);
        });
    }

    // Dynamic table sorting
    setupTableSorting();

    // Show loading spinner on form submission
    const forms_submit = document.querySelectorAll('form[method="post"]');
    forms_submit.forEach(function (form) {
        form.addEventListener('submit', function () {
            // You can add a loading spinner here if needed
            console.log('Form submitted');
        });
    });

    // Dark mode toggle (optional)
    setupDarkMode();
});

// Function to setup table sorting
function setupTableSorting() {
    const headers = document.querySelectorAll('table th[data-sort]');
    headers.forEach(function (header) {
        header.style.cursor = 'pointer';
        header.addEventListener('click', function () {
            const table = header.closest('table');
            const columnIndex = Array.from(header.parentNode.children).indexOf(header);
            sortTable(table, columnIndex);
        });
    });
}

// Function to sort table
function sortTable(table, columnIndex) {
    const tbody = table.querySelector('tbody');
    const rows = Array.from(tbody.querySelectorAll('tr'));

    rows.sort(function (a, b) {
        const aValue = a.children[columnIndex].textContent.trim();
        const bValue = b.children[columnIndex].textContent.trim();

        // Try to sort as numbers if possible
        if (!isNaN(aValue) && !isNaN(bValue)) {
            return parseFloat(aValue) - parseFloat(bValue);
        }

        // Otherwise sort as strings
        return aValue.localeCompare(bValue);
    });

    // Re-append sorted rows
    rows.forEach(function (row) {
        tbody.appendChild(row);
    });
}

// Function to setup dark mode toggle
function setupDarkMode() {
    const darkModeToggle = document.getElementById('dark-mode-toggle');
    if (darkModeToggle) {
        // Check if dark mode is enabled in localStorage
        if (localStorage.getItem('darkMode') === 'enabled') {
            enableDarkMode();
        }

        darkModeToggle.addEventListener('click', function () {
            if (localStorage.getItem('darkMode') === 'enabled') {
                disableDarkMode();
            } else {
                enableDarkMode();
            }
        });
    }
}

function enableDarkMode() {
    document.body.classList.add('dark-mode');
    localStorage.setItem('darkMode', 'enabled');
}

function disableDarkMode() {
    document.body.classList.remove('dark-mode');
    localStorage.setItem('darkMode', 'disabled');
}

// Function to format currency
function formatCurrency(value) {
    return '$' + parseFloat(value).toFixed(2);
}

// Function to format date
function formatDate(dateString) {
    const options = { year: 'numeric', month: 'short', day: 'numeric' };
    return new Date(dateString).toLocaleDateString('en-US', options);
}

// Function to show notification
function showNotification(message, type = 'info') {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type} alert-dismissible fade show`;
    alertDiv.role = 'alert';
    alertDiv.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
    `;

    const container = document.querySelector('.container');
    if (container) {
        container.insertBefore(alertDiv, container.firstChild);
        setTimeout(function () {
            alertDiv.remove();
        }, 5000);
    }
}

// Export functions for use in templates
window.libraryUtils = {
    formatCurrency: formatCurrency,
    formatDate: formatDate,
    showNotification: showNotification
};
