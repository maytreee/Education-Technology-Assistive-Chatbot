<!-- HTML: Chat input area -->
<div id="chat-container">
  <textarea id="user-input"></textarea>
  <button onclick="sendMessage()">Send</button>
</div>

<!-- JavaScript: AJAX call to backend -->
<script>
function sendMessage() {
    var userInput = document.getElementById('user-input').value;
    var xhr = new XMLHttpRequest();
    xhr.open("POST", "https://your-backend-url/start-thread", true);
    xhr.setRequestHeader("Content-Type", "application/json");
    xhr.onreadystatechange = function () {
        if (xhr.readyState === 4 && xhr.status === 200) {
            var response = JSON.parse(xhr.responseText);
            // Handle response (display chatbot message to user)
            console.log(response);
        }
    };
    var data = JSON.stringify({"message": userInput});
    xhr.send(data);
}
</script>
