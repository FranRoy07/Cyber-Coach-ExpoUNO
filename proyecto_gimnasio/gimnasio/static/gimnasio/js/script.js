const getSession = () => {
    try {
        return JSON.parse(localStorage.getItem('cybercoach-session') || 'null');
    } catch {
        return null;
    }
};

const passwordPattern = /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[^A-Za-z\d\s]).{8,}$/;
const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

document.addEventListener('DOMContentLoaded', () => {
    const session = getSession();
    setupAccountLink(session);
    setupThemeToggle();

    const authForm = document.querySelector('#auth-form');
    const registerFields = document.querySelector('.register-fields');
    const authTitle = document.querySelector('#auth-title');
    const authSubtitle = document.querySelector('#auth-subtitle');
    const authSubmit = document.querySelector('#auth-submit');
    const authMessage = document.querySelector('#auth-message');
    const tabs = document.querySelectorAll('[data-auth-mode]');
    const togglePassword = document.querySelector('[data-toggle-password]');

    if (!authForm) return;

    let mode = 'login';

    const showMessage = (message, isError = false) => {
        if (!authMessage) return;
        authMessage.textContent = message;
        authMessage.className = `form-message${isError ? ' is-error' : ' is-success'}`;
    };

    tabs.forEach((tab) => {
        tab.addEventListener('click', () => {
            mode = tab.dataset.authMode;
            tabs.forEach((item) => item.classList.toggle('active', item === tab));
            if (registerFields) registerFields.hidden = mode !== 'register';
            if (authTitle) authTitle.textContent = mode === 'register' ? 'Creá tu cuenta' : 'Volvé a entrenar';
            if (authSubtitle) authSubtitle.textContent = mode === 'register' ? 'Guardá tus rutinas y empezá tu progreso.' : 'Ingresá para continuar con tu entrenamiento.';
            if (authSubmit) authSubmit.textContent = mode === 'register' ? 'Crear cuenta' : 'Iniciar sesión';
            if (authMessage) {
                authMessage.textContent = '';
                authMessage.className = 'form-message';
            }
        });
    });

    togglePassword?.addEventListener('click', () => {
        const password = document.querySelector('#password');
        if (!password) return;
        const isPassword = password.type === 'password';
        password.type = isPassword ? 'text' : 'password';
        togglePassword.textContent = isPassword ? 'Ocultar' : 'Mostrar';
    });

    authForm.addEventListener('submit', (event) => {
        event.preventDefault();
        const data = new FormData(authForm);
        const email = (data.get('email') || '').toString().trim().toLowerCase();
        const password = (data.get('password') || '').toString();
        const users = JSON.parse(localStorage.getItem('cybercoach-users') || '[]');

        if (!emailPattern.test(email)) return showMessage('Ingresá un email válido, por ejemplo: vos@ejemplo.com.', true);

        if (mode === 'register') {
            const name = (data.get('name') || '').toString().trim();
            if (name.length < 2) return showMessage('Escribí tu nombre para continuar.', true);
            if (!passwordPattern.test(password)) return showMessage('Usá 8 caracteres, mayúscula, minúscula, número y símbolo.', true);
            if (users.some((user) => user.email === email)) return showMessage('Ya existe una cuenta con ese email.', true);
            users.push({ name, email, password });
            localStorage.setItem('cybercoach-users', JSON.stringify(users));
            localStorage.setItem('cybercoach-session', JSON.stringify({ name, email }));
            showMessage('Cuenta creada. Ya podés empezar a entrenar.');
            setTimeout(() => { window.location.href = '/'; }, 900);
            return;
        }

        const user = users.find((item) => item.email === email && item.password === password);
        if (!user) return showMessage('Email o contraseña incorrectos.', true);
        localStorage.setItem('cybercoach-session', JSON.stringify({ name: user.name, email: user.email }));
        showMessage(`Bienvenido, ${user.name}.`);
        setTimeout(() => { window.location.href = '/'; }, 700);
    });
});

function setupAccountLink(session) {
    const accountLink = document.querySelector('.account-link');
    if (!accountLink || !session?.email) return;

    accountLink.textContent = 'Cerrar sesión';
    accountLink.href = '#';
    accountLink.addEventListener('click', (event) => {
        event.preventDefault();
        localStorage.removeItem('cybercoach-session');
        window.location.reload();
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
