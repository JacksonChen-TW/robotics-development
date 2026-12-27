# Robotics Development

機器人開發專案集：sim-to-real、Isaac Sim/ROS、Microduck、SO-101、Reachy Mini。無實機者為 Python 模擬／工具版。

![01 SO-101 sim-to-real (Aetina)](images/01-so101-sim-to-real-aetina.svg)

![02 Reachy Mini conversation](images/02-reachy-mini-conversation.svg)

![03 Microduck prompt-to-ONNX](images/03-microduck-prompt-to-onnx.svg)

![04 SO-101 sim-to-real (AVerMedia)](images/04-so101-sim-to-real-avermedia.svg)

![05 Isaac ROS YOLOv8 + UNet](images/05-isaac-ros-yolov8-unet.svg)

![06 Microduck simulation environment](images/06-microduck-simulation-environment.svg)

![07 Isaac Sim collision & friction](images/07-isaac-sim-collision-friction.svg)

![08 Microduck hardware: three computers](images/08-microduck-hardware-three-computers.svg)

![10 Isaac Sim URDF pitfalls](images/10-isaac-sim-urdf-pitfalls.svg)

| # | 資料夾 | 主題 |
| --- | --- | --- |
| 01 | [01-so101-sim-to-real-aetina](01-so101-sim-to-real-aetina/) | SO-101 Sim-to-Real（Aetina Jetson Thor） |
| 02 | [02-reachy-mini-conversation](02-reachy-mini-conversation/) | Reachy Mini AI 語音對話模擬版 |
| 03 | [03-microduck-prompt-to-onnx](03-microduck-prompt-to-onnx/) | Microduck：61 維 observation 到 14 維 action 的 prompt-to-ONNX 策略 |
| 04 | [04-so101-sim-to-real-avermedia](04-so101-sim-to-real-avermedia/) | SO-101 Sim-to-Real（AVerMedia Jetson Orin Nano） |
| 05 | [05-isaac-ros-yolov8-unet](05-isaac-ros-yolov8-unet/) | Isaac ROS YOLOv8 + UNet 視覺管線模擬版 |
| 06 | [06-microduck-simulation-environment](06-microduck-simulation-environment/) | Microduck 模擬環境：平行試錯訓練環境 |
| 07 | [07-isaac-sim-collision-friction](07-isaac-sim-collision-friction/) | Isaac Sim 碰撞與摩擦物理模擬 |
| 08 | [08-microduck-hardware-three-computers](08-microduck-hardware-three-computers/) | Microduck 三台電腦架構（感知／策略／控制） |
| 09 | （跳過） | 台灣機器人挑戰賽決賽報告 |
| 10 | [10-isaac-sim-urdf-pitfalls](10-isaac-sim-urdf-pitfalls/) | Isaac Sim URDF 五大物理坑檢查器 |

> 編號說明：09 為台灣機器人挑戰賽決賽報告，內容未公開於本儲存庫，故跳過、無對應資料夾；編號保留原順序，10 直接接續 09 之後，並非漏檔。

每篇含 README、main.py、test_main.py。跑全部測試：`python3 -m unittest discover -s . -p 'test_*.py'`（各資料夾內分別跑亦可）

個人網站：https://jacksonchen-tw.github.io
