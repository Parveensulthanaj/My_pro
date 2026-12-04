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

<img width="1520" height="1800" alt="system_architecture" src="https://github.com/user-attachments/assets/eb960bdf-9782-4b13-a3f8-afe09e834178" />


The system has eight blocks: (1) multi-modal data acquisition, (2) edge processing and preprocessing, (3) ML inference engine, (4) inspection decision and output, (5) user interface and integration, (6) self-learning feedback loop, (7) connectivity and system integration, and (8) data management and storage.

## Output

#### Output1 - Multi-modal inspection result

Each row shows one product seen by all four sensors and the decision of the fusion model. The scratch is visible to the camera; the hotspot is visible only to the thermal sensor, which is why fusion is needed. (Synthetic demo data; decisions come from `fusion_demo.py`.)

<img width="2000" height="896" alt="output1_multimodal_result" src="https://github.com/user-attachments/assets/206eebbe-6fa7-438e-9bfb-9438955dc130" />


#### Output2 - Real-time dashboard and accuracy recovery

Live counts, yield, recent decisions, and accuracy over time. The dip marks a new coating, and the recovery marks a validated model update. (Illustrative mock-up with sample values.)

<img width="1920" height="1056" alt="output2_dashboard" src="https://github.com/user-attachments/assets/1a16511d-2979-4c19-8b12-c84615bc2718" />


#### Output3 - Real-world hardware model with result screen

Prototype rig: conveyor, light-proof hood with camera and LED ring, reject flap, NG bin, Raspberry Pi 5 and ESP32 control box, and the result screen. (Illustrative render; replace it with a photo of the built hardware.)

<img width="1870" height="1122" alt="hardware_prototype" src="https://github.com/user-attachments/assets/91ba373f-de0f-45c4-b9c0-de867b02b657" />


Demo accuracy on synthetic data: fusion model 99.4%, camera only 39.2%.
Note: hardware accuracy, false accept and reject rates, and latency will be added after testing on the real rig.

## Results and Impact

On the synthetic demo, fusing camera, thermal, depth, and acoustic features raised accuracy from 39% (camera only) to about 99%, because dents, hotspots, and loose parts are invisible to a camera alone. When the surface coating changed to glossy, the first model rejected every good part; after one validated update with 150 operator-confirmed samples, wrongly rejected good parts fell from 100% to 46% while accuracy on the old condition stayed at 99%, and with 600 samples it fell to about 12%. These are demo results, not measurements from real hardware.

The system can reduce defective products reaching customers, cut waste from false rejects, lower manual inspection effort, and avoid costly full retraining when production changes. It supports the UN Sustainable Development Goals on industry and innovation (SDG 9), responsible production (SDG 12), and decent work (SDG 8), and it serves as a foundation for adaptive, human-in-the-loop quality control.

## Articles published / References

**Project publications**
"Self-Learning Machine Learning System for Industrial Quality Inspection", Indian Patent Application No. 202641096282 A, applicant Saveetha Engineering College. Filed 10/08/2026 and published 14/08/2026 (The Patent Office Journal No. 33/2026). Inventors: Mr. P. Sankar, Dr. J. Anish Kumar, Ms. Lakshanya N, Ms. Abisha Linu L, Ms. Parveen Sulthana J. Status: published application; the journal entry does not state a grant.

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
10. Q. Wan, L. Gao, X. Li, and L. Wen, "Unsupervised Image Anomaly Detection and Segmentation Based on Pretrained Feature Mapping," IEEE Trans. Ind. Informat., vol. 19, no. 3, pp. 2330–2339, 2023, doi: 10.1109/TII.2022.3182385.
11. M. Xu, C. Zhu, G. Feng, and S. Niu, "Multitask Hybrid Knowledge Distillation for Unsupervised Anomaly Detection," IEEE Trans. Ind. Informat., vol. 21, no. 7, pp. 5666–5676, 2025, doi: 10.1109/TII.2025.3556083.
12. M. Brenner, N. H. Reyes, T. Susnjak, and A. L. C. Barczak, "RGB-D and Thermal Sensor Fusion: A Systematic Literature Review," IEEE Access, vol. 11, pp. 82410–82442, 2023, doi: 10.1109/ACCESS.2023.3301119.
13. W. Li et al., "Multi-Sensor Object Anomaly Detection: Unifying Appearance, Geometry, and Internal Properties," in Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit. (CVPR), 2025, pp. 9984–9993, doi: 10.1109/CVPR52734.2025.00933.
14. H. Cheng, J. Luo, and X. Zhang, "Multimodal Industrial Anomaly Detection via Uni-Modal and Cross-Modal Fusion," IEEE Trans. Ind. Informat., vol. 21, no. 6, pp. 5000–5010, 2025, doi: 10.1109/TII.2025.3552723.
15. C. Wang et al., "M3DM-NR: RGB-3D Noisy-Resistant Industrial Anomaly Detection via Multimodal Denoising," IEEE Trans. Pattern Anal. Mach. Intell., vol. 47, no. 11, pp. 9981–9993, 2025, doi: 10.1109/TPAMI.2025.3592089.
16. K. Tian, J. Peng, X. Zhang, Q. Zhang, T. Wang, and J. Lee, "Multifeature Fusion Imaging Based on Machine Learning for Weld Defect Detection Using Induction Scanning Thermography," IEEE Sensors J., vol. 24, no. 5, pp. 6369–6379, 2024, doi: 10.1109/JSEN.2023.3342205.
17. C. Sun, L. Gao, X. Li, P. Zheng, and Y. Gao, "An Incremental Knowledge Learning Framework for Continuous Defect Detection," IEEE Trans. Instrum. Meas., vol. 73, pp. 1–11, 2024, doi: 10.1109/TIM.2023.3343768.
18. Q. Ge, R. Wu, Y. Wu, and H. Liu, "A Class-Incremental Learning Method for PCB Defect Detection," IEEE Trans. Instrum. Meas., vol. 74, pp. 1–15, 2025, doi: 10.1109/TIM.2025.3544321.
19. Z. Yan, R. Hao, B. Huang, L. Zhu, and H. Pan, "A Domain Incremental Learning Framework for PCB Continuous Defect Detection," IEEE Trans. Instrum. Meas., vol. 74, pp. 1–13, 2025, doi: 10.1109/TIM.2025.3550210.
20. J. Yang, B. Gao, Y. Gong, Y. Kang, and W. L. Woo, "Interactive Incremental Defect Detection Framework With Macroprobability-Controlled Adaptive Learning," IEEE Trans. Ind. Informat., vol. 21, no. 9, pp. 6891–6902, 2025, doi: 10.1109/TII.2025.3568499.
21. Y. Cai, X. He, A. Tong, and X. Bai, "Dynamic Expert Routing for Unsupervised Continual Anomaly Detection," IEEE Trans. Ind. Informat., vol. 21, no. 10, pp. 7477–7486, 2025, doi: 10.1109/TII.2025.3574429.
22. K. Faber, R. Corizzo, B. Sniezynski, and N. Japkowicz, "Lifelong Continual Learning for Anomaly Detection: New Challenges, Perspectives, and Insights," IEEE Access, vol. 12, pp. 41364–41380, 2024, doi: 10.1109/ACCESS.2024.3377690.
23. Y. Chu, Y. He, X. Xiong, Y. Lou, C. Yu, and L. Duan, "Augmented Hybrid Learning for Visual Defect Inspection in Real-World Hydrogen Storage Manufacturing Scenarios," IEEE Trans. Ind. Informat., vol. 20, no. 6, pp. 8477–8487, 2024, doi: 10.1109/TII.2024.3370228.
24. Z. Lončarević, S. Reberšek, S. Šela, J. Skvarč, A. Ude, and A. Gams, "Adaptive Visual Quality Inspection Based on Defect Prediction From Production Parameters," IEEE Access, vol. 12, pp. 93899–93910, 2024, doi: 10.1109/ACCESS.2024.3424664.
25. J. Wang, Y. Wu, and Y. Chen, "Branchy Deep Learning Based Real-Time Defect Detection Under Edge-Cloud Fusion Architecture," IEEE Trans. Cloud Comput., vol. 11, no. 3, pp. 3301–3313, 2023, doi: 10.1109/TCC.2023.3285654.
26. H. Li, X. Li, Q. Fan, Q. Xiong, X. Wang, and V. C. M. Leung, "Transfer Learning for Real-Time Surface Defect Detection With Multi-Access Edge-Cloud Computing Networks," IEEE Trans. Netw. Service Manag., vol. 21, no. 1, pp. 310–323, 2024, doi: 10.1109/TNSM.2023.3301718.
27. J. Wang, H. Zou, M. Zhou, and R. Su, "An Efficient Deep Neural Network for Surface Defect Detection in Industrial Edge Sensing," IEEE Trans. Ind. Informat., vol. 21, no. 3, pp. 2560–2569, 2025, doi: 10.1109/TII.2024.3507954.
28. D. Liang, H. Zhang, Q. Han, D. Yuan, and M. Zhang, "RasPiDets: A Quasi-Real-Time Defect Detection Method With End-Edge-Cloud Collaboration," IEEE Trans. Ind. Informat., vol. 21, no. 7, pp. 5525–5535, 2025, doi: 10.1109/TII.2025.3556031.
29. Y. Lin, W. Lin, and Y. Lin, "Real-Time Multimodal Defect Detection and MES Feedback on Edge Devices via Bayesian Fusion and Causal Adaptation," IEEE Access, vol. 13, pp. 162226–162237, 2025, doi: 10.1109/ACCESS.2025.3610341.
30. J. Li, R. Wu, S. Zhang, Y. Chen, and Z. Dong, "FASCNet: An Edge-Computational Defect Detection Model for Industrial Parts," IEEE Internet Things J., vol. 11, no. 4, pp. 6622–6637, 2024, doi: 10.1109/JIOT.2023.3313164.
31. C. Li and Y. Hsieh, "Sudden Concept Drift Detection and Adaptation in Virtual Metrology for Semiconductor Manufacturing," IEEE Access, vol. 13, pp. 151614–151623, 2025, doi: 10.1109/ACCESS.2025.3602848.
32. C. Lee, M. Pleva, D. Hládek, C. Lee, and M. Su, "Ensemble Learning for Wafer Defect Pattern Classification in the Semiconductor Industry," IEEE Access, vol. 13, pp. 155714–155728, 2025, doi: 10.1109/ACCESS.2025.3604405.
