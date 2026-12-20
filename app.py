import os

from untitled0 import app as dash_app, server

# Expose the Flask WSGI server as `app` so `gunicorn app:app` works on Render.
app = server

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8052))
    dash_app.run(host='0.0.0.0', port=port)
