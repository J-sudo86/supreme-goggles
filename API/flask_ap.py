from flask import Flask

flask = Flask("__name__")

@flask.get("/green")
def func():
    return {"book":42}

flask.run()