# Microduck 模擬環境：平行試錯 Arena

Reference: [https://blog.cavedu.com/2026/12/15/microduck-simulation-environment/](https://blog.cavedu.com/2026/12/15/microduck-simulation-environment/) — simulation implementation by Li-Ting Chen.

## 做了什麼
格線賽道、平行環境、reward/reset、跌倒重試。這是無實機的 Python 模擬／工具版，誠實註明：不連接真實機器人、不使用原文長段落，程式為自行撰寫的最小可跑版本。

## 如何跑
```bash
python3 main.py
python3 -m unittest -v
```

## 與原文差異
原文需要對應硬體／Isaac Sim／Isaac Lab／ROS 2 等環境；本版只保留核心概念與介面檢查，用純 Python（標準函式庫）模擬，讓沒有實機也能驗證邏輯。上實機前仍須照原文與官方文件完成安裝、校正與安全檢查。
