# Robotics — CAVEDU 機器人開發文章實作（模擬版）

參考 blog.cavedu.com 最新機器人開發文章，依新到舊依序實作；無實機者做 Python 模擬／工具版並註明差異。第 9 篇（台灣機器人挑戰賽決賽報告）依指示跳過，編號保留原順序。

| # | 資料夾 | 主題 |
|---|---|---|
| 01 | [01-so101-sim-to-real-aetina](01-so101-sim-to-real-aetina/) | SO-101 Sim-to-Real（Aetina Jetson Thor）模擬版 |
| 02 | [02-reachy-mini-conversation](02-reachy-mini-conversation/) | Reachy Mini AI 語音對話模擬版 |
| 03 | [03-microduck-prompt-to-onnx](03-microduck-prompt-to-onnx/) | Microduck：61 維 observation 到 14 維 action policy |
| 04 | [04-so101-sim-to-real-avermedia](04-so101-sim-to-real-avermedia/) | SO-101 Sim-to-Real（AVerMedia Jetson Thor）裝置檢查工具 |
| 05 | [05-isaac-ros-yolov8-unet](05-isaac-ros-yolov8-unet/) | Isaac ROS YOLOv8 + UNet 視覺管線模擬版 |
| 06 | [06-microduck-simulation-environment](06-microduck-simulation-environment/) | Microduck 模擬環境：平行試錯 Arena |
| 07 | [07-isaac-sim-collision-friction](07-isaac-sim-collision-friction/) | Isaac Sim 碰撞與摩擦物理模擬 |
| 08 | [08-microduck-hardware-three-computers](08-microduck-hardware-three-computers/) | Microduck 三台電腦架構模擬 |
| 10 | [10-isaac-sim-urdf-pitfalls](10-isaac-sim-urdf-pitfalls/) | Isaac Sim URDF 五大物理坑檢查器 |
| 09 | （跳過） | 台灣機器人挑戰賽決賽報告 |

每篇含 README、main.py、test_main.py。跑全部測試：`python3 -m unittest discover -s . -p 'test_*.py'`（各資料夾內分別跑亦可）。
