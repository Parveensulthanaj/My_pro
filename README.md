# Self-Learning Machine Learning System for Industrial Quality Inspection
## Title of the Project
Self-Learning Machine Learning System for Industrial Quality Inspection

An AI-powered industrial quality inspection application that uses machine learning and computer vision to automatically classify bottle images as Good, Defective, or Unknown, helping improve product quality control and reduce manual inspection effort.
## About

The Self-Learning Machine Learning System for Industrial Quality Inspection is designed to automate the quality inspection process in industrial environments using a trained machine learning model.

Traditional quality inspection often requires manual observation, which can be time-consuming and may lead to inconsistent results. This project addresses these challenges by developing a web-based application that analyzes bottle images and identifies their quality using a TensorFlow/Keras model.

The system provides three classification outcomes:

Good: Identifies products that meet the defined quality standards.

Defective: Identifies products classified as having quality defects.

Unknown: Rejects images that are unrecognized or have insufficient prediction confidence.

The application includes an interactive dashboard that displays inspection results, confidence scores, product counts, good yield percentage, and recent inspection history. It also supports camera-based inspection through the web interface.
## Features
1.Automated bottle quality inspection using machine learning.

2.Image classification into Good, Defective, and Unknown categories.

3.TensorFlow/Keras-based trained classification model.

4.Confidence score display for each prediction.

5.Unknown or low-confidence image rejection.

6.Camera-based bottle inspection.

7.Interactive dashboard for monitoring inspection results.

8.Displays total inspected, good, defective, and unknown product counts.

9.Calculates good yield percentage.

10.Maintains recent inspection results in the application.

11.React-based responsive user interface.

12.FastAPI backend for machine learning model integration.

13.Separate frontend and backend deployment support.

## Requirements
### Hardware Requirements

1.64-bit computer.

2.Minimum 4 GB RAM (8 GB recommended).

3.Stable internet connection.

4.Webcam for camera-based inspection (optional).

### Software Requirements

1.Operating System: Windows 10/11 or Ubuntu 64-bit.

2.Programming Language: Python 3.12.

3.Frontend: React.js, HTML, CSS, JavaScript.

4.Backend Framework: FastAPI.

5.Machine Learning Framework: TensorFlow and Keras.

6.Image Processing: Pillow and NumPy.

7.Package Management: pip and npm.

8.Version Control: Git and GitHub.

9.IDE: Visual Studio Code.

10.Deployment Platforms: Vercel for frontend and Render for backend.

### Python Dependencies

The backend dependencies are listed in backend/requirements.txt.

Important libraries include:

1.TensorFlow

2.FastAPI

3.Uvicorn

4.NumPy

5.Pillow

### Frontend Dependencies

The frontend dependencies are listed in frontend/package.json.

Important technologies include:

1.React

2.Vite

3.JavaScript

4.CSS

## System Architecture
The system follows a client-server architecture in which the React frontend communicates with the FastAPI backend to perform image classification.

              User
                |
                v
         React Frontend
                |
                v
        Image / Camera Input
                |
                v
         FastAPI Backend
                |
                v
       TensorFlow / Keras Model
                |
                v
        Image Classification
                |
          +-----+-----+
          |     |     |
          v     v     v
         Good Defective Unknown
          |     |     |
          v     v     v
        Accept Reject Reject
                |
                v
        Inspection Dashboard
                |
                v
          Display Results

![alt text](<SYSTEM ARCHIET-1.jpeg>)

### Working Process

1.The user uploads a bottle image or captures an image using the camera.

2.The React frontend sends the image to the FastAPI backend.

3.The backend processes the image and passes it to the trained TensorFlow/Keras model.

4.The model predicts the product quality category.

5.The system checks the prediction confidence and classification logic.

6.The result is displayed as Good, Defective, or Unknown.

7.The dashboard updates the inspection results and product statistics.

## Output
#### Output1 : DASHBOARD
![alt text](Screenshots/Pro1.png)

#### Output2 : INSPECT PRODUCT
![alt text](Screenshots/Pro2.png)
### Output3 : CAMERA DETECTION
![alt text](Screenshots/Pro3.png)
### Output4: INSPECT GOOD/DEFECTIVE/UNKNOWN
![alt text](Screenshots/Pro4.png)

![alt text](Screenshots/Pro5.png)

![alt text](Screenshots/Pro6.png)

### Output5: HISTORY
![alt text](Screenshots/Pro7.png)
## Results and Impact
The developed system demonstrates how machine learning and computer vision can be used to automate bottle quality inspection.

The application successfully provides classification results for Good, Defective, and Unknown categories based on the trained model and its prediction logic.

The dashboard helps monitor inspection performance by displaying product counts, confidence scores, inspection history, and good yield percentage.

## Deployment
The application uses separate deployment platforms for the frontend and backend.

Frontend: Vercel

Backend: Render

### Live Application

https://industrial-quality-inspection.vercel.app/

## Future Enhancement
1.Integration with industrial conveyor belt systems.

2.ESP32-based LED indicators for Good and Defective results.

3.Improved model performance using additional training images.

4.Cloud-based inspection history and analytics.

5.Automated quality inspection reports.

6.Continuous model improvement using reviewed inspection data.

7.Integration with industrial IoT devices.
## Articles published / References
[1] H. Wu, L. Zeng, M. Chen, T. Wang, C. He, H. Xiao, and S. Luo, "Weak surface defect detection for production-line plastic bottles with multi-view imaging system and LFF YOLO," Optics and Lasers in Engineering, vol. 181, Art. no. 108369, 2024, doi: 10.1016/j.optlaseng.2024.108369.

[2] Y. Ma, J. Yin, F. Huang, et al., "Surface defect inspection of industrial products with object detection deep networks: A systematic review," Artificial Intelligence Review, vol. 57, Art. no. 333, 2024, doi: 10.1007/s10462-024-10956-3.

[3] "Multi-scale surface defect detection method for bottled products based on variable receptive fields and gather-distribute feature fusion mechanism," Computers and Electrical Engineering, vol. 116, Art. no. 109148, 2024, doi: 10.1016/j.compeleceng.2024.109148.

[4] N. Hütten, M. Alves Gomes, F. Hölken, K. Andricevic, R. Meyes, and T. Meisen, "Deep learning for automated visual inspection in manufacturing and maintenance: A survey of open-access papers," Applied System Innovation, vol. 7, no. 1, Art. no. 11, 2024.

[5] Y. He, S. Li, X. Wen, and J. Xu, "A survey on surface defect inspection based on generative models in manufacturing," Applied Sciences, vol. 14, no. 15, Art. no. 6774, 2024.

[6] A. Krizhevsky, I. Sutskever, and G. E. Hinton, "ImageNet classification with deep convolutional neural networks," in Advances in Neural Information Processing Systems, vol. 25, 2012, pp. 1097–1105.

### Technical Documentation

[7] TensorFlow, "TensorFlow documentation." [Online]. Available: https://www.tensorflow.org/

[8] Keras, "Keras documentation." [Online]. Available: https://keras.io/

[9] FastAPI, "FastAPI documentation." [Online]. Available: https://fastapi.tiangolo.com/

[10] Meta Open Source, "React documentation." [Online]. Available: https://react.dev/

[11] Python Software Foundation, "Python documentation." [Online]. Available: https://docs.python.org/3/

[12] NumPy Developers, "NumPy documentation." [Online]. Available: https://numpy.org/doc/

[13] Pillow Contributors, "Pillow documentation." [Online]. Available: https://pillow.readthedocs.io/

[14] Vercel, "Vercel documentation." [Online]. Available: https://vercel.com/docs

[15] Render, "Render documentation." [Online]. Available: https://render.com/docs

## Author
Parveen Sulthana J [B.E. Computer Science and Engineering]

Abisha Linu L [B.E. Computer Science and Engineering]

Lakshanya N [B.Tech Artifical Intelligence and Data Science]

Saveetha Engineering College

## License
This project is protected under a Proprietary License (All Rights Reserved).

All rights are reserved by the authorized copyright owner(s). No copying, modification, redistribution, or commercial use is permitted without prior written permission.

See the LICENSE file for details.