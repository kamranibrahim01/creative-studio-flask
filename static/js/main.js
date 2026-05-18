// ===== Mobile Navigation Toggle =====
const hamburger = document.querySelector('.hamburger');
const navLinks  = document.querySelector('.nav-links');

if (hamburger) {
    hamburger.addEventListener('click', () => {
        navLinks.classList.toggle('active');
    });
}

// Close nav when a link is clicked (mobile)
document.querySelectorAll('.nav-links a').forEach(link => {
    link.addEventListener('click', () => navLinks.classList.remove('active'));
});

// ===== Gallery Filter =====
const filterBtns   = document.querySelectorAll('.filter-btn');
const galleryItems = document.querySelectorAll('.gallery-item');

filterBtns.forEach(btn => {
    btn.addEventListener('click', () => {
        filterBtns.forEach(b => b.classList.remove('active'));
        btn.classList.add('active');

        const filter = btn.dataset.filter;
        galleryItems.forEach(item => {
            const show = filter === 'all' || item.dataset.category === filter;
            item.style.display = show ? 'block' : 'none';
        });
    });
});

// ===== Generic AJAX Form Handler =====
// Works for login, register, and contact forms.
// The Flask routes return JSON: { status, message, redirect? }
function attachAjaxForm(formId, messageId) {
    const form = document.getElementById(formId);
    if (!form) return;

    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        const data     = new FormData(form);
        const msgEl    = document.getElementById(messageId);

        try {
            const res  = await fetch(form.action || window.location.pathname, {
                method: 'POST',
                body: data,
            });
            const json = await res.json();

            if (msgEl) {
                msgEl.textContent = json.message;
                msgEl.className   = `message ${json.status}`;
            }

            if (json.status === 'success' && json.redirect) {
                setTimeout(() => { window.location.href = json.redirect; }, 1200);
            }
        } catch (err) {
            if (msgEl) {
                msgEl.textContent = 'Something went wrong. Please try again.';
                msgEl.className   = 'message error';
            }
        }
    });
}

attachAjaxForm('loginForm',    'loginMessage');
attachAjaxForm('registerForm', 'registerMessage');
attachAjaxForm('contactForm',  'contactMessage');
