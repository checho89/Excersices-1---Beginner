from flask import Flask, request

app = Flask(__name__)

def repeat(n):
    def decorator(func):
        def wrapper(*args, **kwargs):
            result = []
            for _ in range(n):
                result.append(func(*args, **kwargs))
            return "<br>".join(result)
        return wrapper
    return decorator

@repeat(3)
def greet(name):
    return f"Hello {name}!"

@app.route("/")
def home():
    name = request.args.get("name", "World")
    return greet(name)

if __name__ == "__main__":
    app.run(debug=True)
