document.addEventListener('DOMContentLoaded', () => {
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
        authMessage.textContent = message;
        authMessage.className = `form-message${isError ? ' is-error' : ' is-success'}`;
    };

    tabs.forEach((tab) => {
        tab.addEventListener('click', () => {
            mode = tab.dataset.authMode;
            tabs.forEach((item) => item.classList.toggle('active', item === tab));
            registerFields.hidden = mode !== 'register';
            authTitle.textContent = mode === 'register' ? 'Creá tu cuenta' : 'Volvé a entrenar';
            authSubtitle.textContent = mode === 'register' ? 'Guardá tus rutinas y empezá tu progreso.' : 'Ingresá para continuar con tu entrenamiento.';
            authSubmit.textContent = mode === 'register' ? 'Crear cuenta' : 'Iniciar sesión';
            authMessage.textContent = '';
            authMessage.className = 'form-message';
        });
    });

    togglePassword?.addEventListener('click', () => {
        const password = document.querySelector('#password');
        const isPassword = password.type === 'password';
        password.type = isPassword ? 'text' : 'password';
        togglePassword.textContent = isPassword ? 'Ocultar' : 'Mostrar';
    });

    authForm.addEventListener('submit', (event) => {
        event.preventDefault();
        const data = new FormData(authForm);
        const email = data.get('email').trim().toLowerCase();
        const password = data.get('password');
        const users = JSON.parse(localStorage.getItem('cybercoach-users') || '[]');

        if (mode === 'register') {
            const name = data.get('name').trim();
            if (name.length < 2) return showMessage('Escribí tu nombre para continuar.', true);
            if (password.length < 6) return showMessage('La contraseña debe tener al menos 6 caracteres.', true);
            if (users.some((user) => user.email === email)) return showMessage('Ya existe una cuenta con ese email.', true);
            users.push({ name, email, password });
            localStorage.setItem('cybercoach-users', JSON.stringify(users));
            localStorage.setItem('cybercoach-session', JSON.stringify({ name, email }));
            showMessage('Cuenta creada. Ya podés empezar a entrenar.');
            setTimeout(() => { window.location.href = 'index.html'; }, 900);
            return;
        }

        const user = users.find((item) => item.email === email && item.password === password);
        if (!user) return showMessage('Email o contraseña incorrectos.', true);
        localStorage.setItem('cybercoach-session', JSON.stringify({ name: user.name, email: user.email }));
        showMessage(`Bienvenido, ${user.name}.`);
        setTimeout(() => { window.location.href = 'index.html'; }, 700);
    });
});
