import os
import time
from flask import Flask
import redis
from redis.exceptions import ConnectionError

app = Flask(__name__)

# Lấy cấu hình từ biến môi trường (Best Practice)
# Nếu không có biến môi trường thì mới dùng giá trị mặc định
REDIS_HOST = os.getenv('REDIS_HOST', 'localhost')
REDIS_PORT = int(os.getenv('REDIS_PORT', '6379'))
REDIS_PASSWORD = os.getenv('REDIS_PASSWORD', None)

# Kết nối Redis
def get_redis_connection():
    return redis.Redis(
        host=REDIS_HOST, 
        port=REDIS_PORT, 
        password=REDIS_PASSWORD,
        decode_responses=True
    )

@app.route('/')
def hello():
    r = get_redis_connection()
    try:
        # Tăng biến đếm 'hits'
        r.incr('hits')
        count = r.get('hits')
        return f"Hello DevOps! This site has been visited {count} times.\n"
    except ConnectionError:
        return "Hello DevOps! Cannot connect to Redis DB.\n"

@app.route('/health')
def health():
    # API này dùng để Kubernetes kiểm tra app còn sống không
    return {"status": "ok"}, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)