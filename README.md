# Self-Learning Machine Learning System for Industrial Quality Inspection

A multi-modal inspection system that detects product defects on a production line and keeps improving itself from operator-verified data, so factories do not have to retrain it from scratch every time products or defects change.

## About

Self-Learning Machine Learning System for Industrial Quality Inspection is a project that combines multi-modal sensing (camera, thermal, depth, and acoustic) with machine learning to inspect products automatically. Traditional inspection is slow and subjective when done by people, and automated systems are usually trained once and then frozen, so their accuracy drops when a new material, lighting condition, or defect type appears. Retraining them needs new data, relabeling, and downtime.

This project addresses that problem with a system that decides OK, NG (with the defect type), or UNCERTAIN for every product in real time. Uncertain and rejected parts are sent to an operator, and the confirmed labels are used to update the model in a controlled way: the update is validated on held-out data and deployed as a new model version only if it is better. The result is an inspection system that adapts to the factory instead of the factory adapting to it.

## Features

- Multi-modal sensing: camera, thermal, depth, and acoustic inputs for defects that one sensor alone cannot see.
- Fusion model: feature-level and late (stacked) fusion of the sensor features.
- Confidence score and novelty check: uncertain or unusual parts are routed to an operator.
- Self-learning loop: operator-verified samples, replay-based update, validation gate, and versioned model repository.
- Edge-ready: lightweight model that runs on a Raspberry Pi 5 class device.
- Real-time dashboard with OK/NG counts, yield, alerts, and traceability (planned for the hardware prototype).
- Integration with PLC, SCADA, and MES systems through MQTT or OPC UA (planned).
- Scalable and plug-and-play design: sensors and models can be added without redesigning the system.

## Requirements

* Operating System: Raspberry Pi OS (64-bit) for the edge device; Windows 10/11 or Ubuntu 20.04 or later for development.
* Development Environment: Python 3.9 or later.
* Machine Learning Libraries: scikit-learn and NumPy for the demo fusion model; optional PyTorch or ONNX Runtime for neural encoders (CNN, Transformer, autoencoder).
* Image Processing Libraries: OpenCV for camera capture and preprocessing.
* Hardware: Raspberry Pi 5 (4 GB), USB or Pi camera, LED ring light, light-proof hood, conveyor with 12 V DC gear motor and motor driver, ESP32 or Arduino, servo reject flap, IR product sensor. Optional: MLX90640 thermal camera, microphone module, depth or laser line sensor.
* Communication: pyserial for the ESP32 link; paho-mqtt (MQTT) or an OPC UA client for factory integration.
* Dashboard: Streamlit or Grafana.
* Version Control: Git and GitHub for collaborative development.
* IDE: Visual Studio Code.
* Additional Dependencies: see `requirements.txt`.

## System Architecture

![System architecture](docs/system_architecture.png)

The system has eight blocks: (1) multi-modal data acquisition, (2) edge processing and preprocessing, (3) ML inference engine, (4) inspection decision and output, (5) user interface and integration, (6) self-learning feedback loop, (7) connectivity and system integration, and (8) data management and storage.

## Output

#### Output1 - Multi-modal inspection result

Each row shows one product seen by all four sensors and the decision of the fusion model. The scratch is visible to the camera; the hotspot is visible only to the thermal sensor, which is why fusion is needed. (Synthetic demo data; decisions come from `fusion_demo.py`.)

![Multi-modal inspection result](docs/output1_multimodal_result.png)

#### Output2 - Real-time dashboard and accuracy recovery

Live counts, yield, recent decisions, and accuracy over time. The dip marks a new coating, and the recovery marks a validated model update. (Illustrative mock-up with sample values.)

![Dashboard](docs/output2_dashboard.png)

#### Output3 - Real-world hardware model with result screen

Prototype rig: conveyor, light-proof hood with camera and LED ring, reject flap, NG bin, Raspberry Pi 5 and ESP32 control box, and the result screen. (Illustrative render; replace it with a photo of the built hardware.)

![Hardware prototype](docs/hardware_prototype.png)

Demo accuracy on synthetic data: fusion model 99.4%, camera only 39.2%.
Note: hardware accuracy, false accept and reject rates, and latency will be added after testing on the real rig.

## Results and Impact

On the synthetic demo, fusing camera, thermal, depth, and acoustic features raised accuracy from 39% (camera only) to about 99%, because dents, hotspots, and loose parts are invisible to a camera alone. When the surface coating changed to glossy, the first model rejected every good part; after one validated update with 150 operator-confirmed samples, wrongly rejected good parts fell from 100% to 46% while accuracy on the old condition stayed at 99%, and with 600 samples it fell to about 12%. These are demo results, not measurements from real hardware.

The system can reduce defective products reaching customers, cut waste from false rejects, lower manual inspection effort, and avoid costly full retraining when production changes. It supports the UN Sustainable Development Goals on industry and innovation (SDG 9), responsible production (SDG 12), and decent work (SDG 8), and it serves as a foundation for adaptive, human-in-the-loop quality control.

## Articles published / References

**Project publications**
- Conference paper: "Self-Learning Machine Learning System for Industrial Quality Inspection" (draft, not yet published).
- Patent application: Form 2, Complete Specification, Saveetha Engineering College (application number and status to be added).

**References**
1. M. Prunella et al., "Deep Learning for Automatic Vision-Based Recognition of Industrial Surface Defects: A Survey," IEEE Access, vol. 11, pp. 43370–43423, 2023, doi: 10.1109/ACCESS.2023.3271748.
2. R. Khanam, M. Hussain, R. Hill, and P. Allen, "A Comprehensive Review of Convolutional Neural Networks for Defect Detection in Industrial Applications," IEEE Access, vol. 12, pp. 94250–94295, 2024, doi: 10.1109/ACCESS.2024.3425166.
3. X. Chen, Y. Wu, X. He, and W. Ming, "A Comprehensive Review of Deep Learning-Based PCB Defect Detection," IEEE Access, vol. 11, pp. 139017–139038, 2023, doi: 10.1109/ACCESS.2023.3339561.
4. Y. Cui, Z. Liu, and S. Lian, "A Survey on Unsupervised Anomaly Detection Algorithms for Industrial Images," IEEE Access, vol. 11, pp. 55297–55315, 2023, doi: 10.1109/ACCESS.2023.3282993.
5. Q. Wang, M. Wang, J. Sun, D. Chen, and P. Shi, "Review of Surface-Defect Detection Methods for Industrial Products Based on Machine Vision," IEEE Access, vol. 13, pp. 90668–90697, 2025, doi: 10.1109/ACCESS.2025.3571297.
6. M. Yuan, Y. Zhou, X. Ren, H. Zhi, J. Zhang, and H. Chen, "YOLO-HMC: An Improved Method for PCB Surface Defect Detection," IEEE Trans. Instrum. Meas., vol. 73, pp. 1–11, 2024, doi: 10.1109/TIM.2024.3351241.
7. H. Zhou, R. Yang, R. Hu, C. Shu, X. Tang, and X. Li, "ETDNet: Efficient Transformer-Based Detection Network for Surface Defect Detection," IEEE Trans. Instrum. Meas., vol. 72, pp. 1–14, 2023, doi: 10.1109/TIM.2023.3307753.
8. Q. Zhang, J. Lai, J. Zhu, and X. Xie, "Wavelet-Guided Promotion-Suppression Transformer for Surface-Defect Detection," IEEE Trans. Image Process., vol. 32, pp. 4517–4528, 2023, doi: 10.1109/TIP.2023.3293770.
9. X. Huang, Y. Li, Y. Bao, and W. Zheng, "Adaptive Cross Transformer With Contrastive Learning for Surface Defect Detection," IEEE Trans. Instrum. Meas., vol. 73, pp. 1–17, 2024, doi: 10.1109/TIM.2024.3470998.
