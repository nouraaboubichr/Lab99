import os

def hello_message():
    version = os.environ.get('APP_VERSION', '1.0')
    return f'Hello, Docker! Version {version}'

def health_message():
    return 'OK'
