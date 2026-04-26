# agents/custom_app_exporter.py
# 依赖安装：pip install prometheus-client flask
from prometheus_client import start_http_server, Counter, Histogram, Gauge
import random
import time
import threading

# 定义指标
REQUEST_COUNT = Counter('app_requests_total', 'Total app requests', ['method', 'status'])
REQUEST_LATENCY = Histogram('app_request_latency_seconds', 'Request latency in seconds')
APP_MEMORY_USAGE = Gauge('app_memory_usage_bytes', 'Current application memory usage')

def simulate_metrics():
    """模拟业务数据生成"""
    while True:
        # 模拟请求
        method = random.choice(['GET', 'POST'])
        status = random.choice(['200', '200', '200', '500']) # 模拟少量错误
        REQUEST_COUNT.labels(method=method, status=status).inc()
        
        # 模拟延迟
        latency = random.uniform(0.1, 0.5)
        REQUEST_LATENCY.observe(latency)
        
        # 模拟内存波动
        APP_MEMORY_USAGE.set(random.randint(100000000, 200000000))
        
        time.sleep(2)

if __name__ == '__main__':
    # 启动指标采集线程
    t = threading.Thread(target=simulate_metrics)
    t.daemon = True
    t.start()
    
    # 启动 HTTP 服务器暴露 /metrics 端点
    print("Starting exporter on port 8000...")
    start_http_server(8000)
    
    # 保持主线程运行
    while True:
        time.sleep(1)
