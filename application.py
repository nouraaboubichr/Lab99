from flask import Flask
import os
from messages import hello_message, health_message

app = Flask(__name__)

@app.route('/')
def hello_world():
    return hello_message()

@app.route('/health')
def health_check():
    return health_message(), 200

if __name__ == '__main__':
    port = int(os.environ.get('PORT', '5000'))
    app.run(host='0.0.0.0', port=port)
