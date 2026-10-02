// WebSocket connection
const socket = new WebSocket("ws://" + window.location.host + "/ws/lounge/");
const currentUser = document.getElementById('current-user').dataset.username;

socket.onopen = function() {
    console.log("WebSocket connection open");
};

socket.onerror = function(error) {
    console.error("WebSocket error:", error);
};

socket.onclose = function() {
    console.log("WebSocket connection closed");
};

// Form elements
const form = document.querySelector('#lounge-form');
const input = document.querySelector('#message-input');
const messagesContainer = document.querySelector('#lounge-messages');

// Send message on form submit
form.addEventListener("submit", function(event) {
    event.preventDefault();

    if (!input.value.trim()) return;

    socket.send(JSON.stringify({
        content: input.value.trim()
    }));

    input.value = "";
});

// Receive message from server and append to DOM
socket.onmessage = function(event) {
    const data = JSON.parse(event.data);
    console.log("author:", data.author, "| me:", currentUser);

    const messageElement = document.createElement('div');
    messageElement.classList.add('lounge-message');
    if (data.author === currentUser) {
        messageElement.classList.add('lounge-message--own');
    }

    const bubble = document.createElement('div');
    bubble.classList.add('lounge-bubble');

    const author = document.createElement('span');
    author.classList.add('lounge-author');
    author.textContent = data.author;

    const content = document.createElement('p');
    content.classList.add('lounge-content');
    content.textContent = data.content;

    const time = document.createElement('span');
    time.classList.add('lounge-time');
    time.textContent = data.time;

    bubble.appendChild(author);
    bubble.appendChild(content);
    bubble.appendChild(time);
    messageElement.appendChild(bubble);
    messagesContainer.appendChild(messageElement);

    // Scroll to latest message
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
};