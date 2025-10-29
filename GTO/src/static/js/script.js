// script.js

// Функция для показа успешного сообщения
function showSuccessMessage(message) {
    let successMessage = document.createElement('div');
    successMessage.classList.add('alert', 'success');
    successMessage.innerText = message;
    document.body.appendChild(successMessage);
    successMessage.style.display = 'block';
    
    // Убираем сообщение через 3 секунды
    setTimeout(() => {
        successMessage.style.display = 'none';
    }, 3000);
}

// Функция для показа ошибки
function showErrorMessage(message) {
    let errorMessage = document.createElement('div');
    errorMessage.classList.add('alert');
    errorMessage.innerText = message;
    document.body.appendChild(errorMessage);
    errorMessage.style.display = 'block';
    
    // Убираем сообщение через 3 секунды
    setTimeout(() => {
        errorMessage.style.display = 'none';
    }, 3000);
}