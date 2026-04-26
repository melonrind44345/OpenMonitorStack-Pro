#!/bin/bash
echo "=== 检查Docker容器状态 ==="
docker compose ps
echo -e "\n=== 检查Prometheus抓取目标 ==="
curl -s http://localhost:9090/api/v1/targets | grep -A5 -B5 '"health":"up"'
echo -e "\n=== 检查Grafana是否可访问（退出请按Ctrl+C）==="
timeout 2 curl -f http://localhost:3000/api/health && echo "Grafana服务响应正常。"
echo -e "\n验证完成。"
