import os
from flask import Flask, jsonify, request
from jobfeed.feed import load, search

app = Flask(__name__)

DATA_PATH = os.path.join(os.path.dirname(__file__), "data", "jobs.json")
JOBS = load(DATA_PATH)


@app.get("/jobs")
def jobs():
    city = request.args.get("city")
    q = request.args.get("q")
    fresher_only = request.args.get("fresher_only", "true").lower() != "false"
    return jsonify(search(JOBS, city=city, role_contains=q, fresher_only=fresher_only))

@app.get("/")
def index():
    return jsonify({"message": "Job feed API", "try": "/jobs?city=Pune&q=analyst"})

if __name__ == "__main__":
    app.run(debug=True)