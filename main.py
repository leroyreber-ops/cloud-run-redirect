from flask import Flask, request, redirect

app = Flask(__name__)

TARGET = "https://colombianahousecleaning.com"

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def catch_all(path):
    new_url = f"{TARGET}/{path}" if path else TARGET
    # Preserve query strings
    if request.query_string:
        new_url += f"?{request.query_string.decode()}"
    return redirect(new_url, code=301)

if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)
