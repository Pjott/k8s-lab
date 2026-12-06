import os
import socket

import redis
from flask import Flask, jsonify

app = Flask(__name__)

REDIS_HOST = os.environ.get("REDIS_HOST", "localhost")
REDIS_PORT = int(os.environ.get("REDIS_PORT", "6379"))
REDIS_PASSWORD = os.environ.get("REDIS_PASSWORD") or None
GREETING = os.environ.get("APP_GREETING", "Hello")

r = redis.Redis(
    host=REDIS_HOST,
    port=REDIS_PORT,
    password=REDIS_PASSWORD,
    socket_connect_timeout=2,
    socket_timeout=2,
    decode_responses=True,
)


@app.get("/")
def index():
    visits = r.incr("visits")
    return jsonify(greeting=GREETING, visits=visits, pod=socket.gethostname())


@app.get("/healthz")
def healthz():
    return jsonify(status="ok")


@app.get("/readyz")
def readyz():
    try:
        r.ping()
        return jsonify(status="ready")
    except redis.RedisError as e:
        return jsonify(status="not ready", error=str(e)), 503