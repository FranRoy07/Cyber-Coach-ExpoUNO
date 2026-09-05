document.addEventListener('DOMContentLoaded', () => {
    setupThemeToggle();
    setupToasts();

    const authForm = document.querySelector('#auth-form');
    const registerFields = document.querySelector('.register-fields');
    const authTitle = document.querySelector('#auth-title');
    const authSubtitle = document.querySelector('#auth-subtitle');
    const authSubmit = document.querySelector('#auth-submit');
    const authMessage = document.querySelector('#auth-message');
    const modeInput = document.querySelector('#auth-mode');
    const tabs = document.querySelectorAll('[data-auth-mode]');
    const togglePassword = document.querySelector('[data-toggle-password]');

    if (!authForm) return;

    let mode = modeInput ? modeInput.value : 'login';

    const syncMode = (nextMode) => {
        mode = nextMode;
        if (modeInput) modeInput.value = mode;
        tabs.forEach((item) => item.classList.toggle('active', item.dataset.authMode === mode));
        if (registerFields) registerFields.hidden = mode !== 'register';
        if (authTitle) authTitle.textContent = mode === 'register' ? 'Creá tu cuenta' : 'Volvé a entrenar';
        if (authSubtitle) authSubtitle.textContent = mode === 'register' ? 'Guardá tus rutinas y empezá tu progreso.' : 'Ingresá para continuar con tu entrenamiento.';
        if (authSubmit) authSubmit.innerHTML = mode === 'register' ? 'Crear cuenta <span>↗</span>' : 'Iniciar sesión <span>↗</span>';
        if (authMessage) authMessage.textContent = '';
    };

    tabs.forEach((tab) => {
        tab.addEventListener('click', () => syncMode(tab.dataset.authMode));
    });

    togglePassword?.addEventListener('click', () => {
        const password = document.querySelector('#password');
        if (!password) return;
        const isPassword = password.type === 'password';
        password.type = isPassword ? 'text' : 'password';
        togglePassword.textContent = isPassword ? 'Ocultar' : 'Mostrar';
    });

    authForm.addEventListener('submit', (event) => {
        if (!authForm.checkValidity()) {
            event.preventDefault();
            event.stopPropagation();
        }
        authForm.classList.add('was-validated');
    });
});

function setupToasts() {
    if (!window.bootstrap) return;

    document.querySelectorAll('.cc-toast').forEach((toastElement) => {
        bootstrap.Toast.getOrCreateInstance(toastElement).show();
    });
}

function setupThemeToggle() {
    const header = document.querySelector('.site-header');
    if (!header || document.querySelector('[data-theme-toggle]')) return;

    const toggle = document.createElement('button');
    toggle.className = 'theme-toggle';
    toggle.dataset.themeToggle = '';
    toggle.type = 'button';
    toggle.setAttribute('aria-label', 'Cambiar modo de color');
    toggle.textContent = '◐';
    header.appendChild(toggle);

    const darkMode = localStorage.getItem('cybercoach-theme') === 'dark';
    document.body.classList.toggle('dark-mode', darkMode);
    toggle.setAttribute('aria-pressed', String(darkMode));

    toggle.addEventListener('click', () => {
        const enabled = document.body.classList.toggle('dark-mode');
        localStorage.setItem('cybercoach-theme', enabled ? 'dark' : 'light');
        toggle.setAttribute('aria-pressed', String(enabled));
    });
}
