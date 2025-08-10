## Multiclass Fish Image Classification





A deep learning project that classifies fish species from images using Convolutional Neural Networks (CNNs) and four pre-trained models (VGG16, ResNet50, MobileNetV2, InceptionV3).

The best-performing model is deployed as an interactive Streamlit web app.





📖 Project Overview

The Fish Species Classifier aims to:



Train and evaluate multiple CNN-based models on a fish image dataset.



Compare model performances based on multiple evaluation metrics.



Deploy the most accurate model as a user-friendly web application.



The application allows users to:



Upload a fish image.



Get an instant prediction of the species.



View confidence scores for each category.



🚀 **Approach**

1\. Data Preprocessing \& Augmentation

Rescaled all images to the \[0, 1] range.



Applied data augmentation:



Random rotation



Zoom



Horizontal flip



Width \& height shifts



2\. **Model Training**

Trained:



One CNN from scratch



Four pre-trained models:



VGG16



ResNet50



MobileNetV2



InceptionV3





Fine-tuned each model on the fish dataset.



Saved the best-performing model (.h5 format).



3\. **Model Evaluation**

Visualized:



Accuracy/Loss curves



Confusion matrices



**4. Deployment**

Built a Streamlit application:



Image upload interface



Real-time prediction



Confidence score display



**🛠 Tech Stack**

Python (3.9+)



TensorFlow / Keras



NumPy, Pandas



Matplotlib, Seaborn



Streamlit



Scikit-learn



📂 **Dataset**

&nbsp;https://drive.google.com/drive/folders/1iKdOs4slf3XvNWkeSfsszhPRggfJ2qEd?usp=sharing



**💻 Installation**

Clone the repository:



https://github.com/Rounak36/Multiclass-Fish-Image-Classification



Create and activate a virtual environment:



python -m venv .venv

\# On Windows:

.venv\\Scripts\\activate

\# On Mac/Linux:

source .venv/bin/activate



▶️ Usage

Training the Model

python train.py

Running the Streamlit App

streamlit run app.py

Upload a fish image and see the predicted species with confidence scores.





🌐 Deployment

The model is deployed as a Streamlit app:



Upload an image.



View predicted fish species.



Confidence scores displayed in percentage.



💡 Future Improvements

Expand the dataset to include more fish species for broader classification.



Implement object detection to locate fish within underwater images before classification.



Optimize the model for mobile deployment using TensorFlow Lite.



Integrate a real-time camera capture feature in the Streamlit app.



Add explainable AI (Grad-CAM) to visualize which parts of the fish the model focuses on.



Deploy the app to cloud platforms like Streamlit Cloud, AWS, or Heroku for public access.





🤝 Acknowledgments

TensorFlow and Keras teams for providing excellent deep learning frameworks.



Streamlit for making ML model deployment simple and interactive.



Dataset contributors who made fish images publicly available.



Inspiration from various open-source CNN projects and Kaggle kernels.



📬 Contact

Author: Rounak Saha



Email: saharounak65@gmail.com



GitHub: https://github.com/Rounak36



LinkedIn: https://www.linkedin.com/in/rounak-saha-882183280/





