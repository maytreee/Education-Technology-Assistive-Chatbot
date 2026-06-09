from flask import Flask, request, jsonify
import uuid

app = Flask(__name__)

# Assuming you have a function to handle chatbot response
def handle_chatbot(message, thread_id):
    # Your logic to generate a response
    return "Chatbot response"

@app.route('/start-thread', methods=['POST'])
def start_thread():
    user_message = request.json['message']
    thread_id = str(uuid.uuid4())  # Generate unique thread ID

    # Save the message and thread ID to your database (not shown here)

    response = handle_chatbot(user_message, thread_id)
    return jsonify({"thread_id": thread_id, "response": response})

if __name__ == '__main__':
    app.run()
