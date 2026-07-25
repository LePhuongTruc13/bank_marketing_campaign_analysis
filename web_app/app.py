from flask import Flask
from flask import render_template
from flask import request
from flask import jsonify
import traceback

from web_app.routes.r01_prediction import predict_customer

app = Flask(
    __name__,
    template_folder="templates",
    static_folder="static"
)


@app.route("/")
def home():

    return render_template(
        "t01_predict.html"
    )


@app.route(
    "/predict",
    methods=["POST"]
)
def predict():

    try:

        data = request.get_json()

        print("\n========== REQUEST ==========")
        print(data)

        result = predict_customer(data)

        return jsonify(result)

    except Exception as e:

        print("\n========== FULL ERROR ==========")

        traceback.print_exc()

        return jsonify({
            "error": str(e)
        }), 500


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )