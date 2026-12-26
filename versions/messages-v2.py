import os

def hello_message():
    version = os.environ.get('APP_VERSION', '1.1')
    return f'Hello, Docker Optimisé! Version {version}'

def health_message():
    return 'OK'
