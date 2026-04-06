#  Autism Prediction System using Machine Learning

##  Abstract
This project presents a machine learning-based approach for predicting Autism Spectrum Disorder (ASD) using behavioural screening data. The study utilizes the Autism Spectrum Quotient (AQ-10) questionnaire responses, specifically the A1_Score through A10_Score features, to classify individuals as having ASD or not. Three machine learning algorithms were implemented and evaluated: Logistic Regression, Support Vector Machine (SVM) with RBF kernel, and XGBoost. Logistic Regression achieved the highest accuracy of 85.62%, followed by SVM at 84.38% and XGBoost at 83.13%. The best-performing model was saved using pickle for deployment. This system serves as a supportive screening tool and not a replacement for clinical diagnosis.

---

##  Introduction
Autism Spectrum Disorder (ASD) is a neurodevelopmental condition that affects social interaction, communication, and behaviour. Early detection is crucial for effective intervention, but traditional diagnosis can be time-consuming and inaccessible.

Machine Learning provides an efficient way to analyze behavioural data and identify patterns that indicate ASD, enabling faster and more accessible screening.

---

##  Motivation
- Delay in autism diagnosis (typically 4–5 years of age)
- Lack of trained specialists
- Need for scalable and accessible screening tools
- Automation of AQ-10 questionnaire evaluation

---

##  Literature Review
- Machine learning has been successfully applied to ASD screening using classification techniques.
- AQ-10 is a validated screening tool widely used in research.
- Logistic Regression and SVM perform well on structured behavioural data.
- Recent trends explore deep learning for improved predictions.

---

##  Research Gaps
- Limited comparison of ML models on AQ-10 dataset  
- Lack of deployment-ready systems  
- Insufficient focus on feature selection (A1–A10 only)  
- Limited work on model persistence and real-world usage  

---

##  Objective
- Implement Logistic Regression, SVM, and XGBoost models  
- Compare model performance using accuracy  
- Select and save the best-performing model  
- Apply preprocessing techniques (encoding + scaling)  
- Demonstrate ML application in autism screening  

---

##  Methodology

###  Dataset
- Source: GeeksforGeeks Autism Screening Dataset  
- Features: A1_Score to A10_Score  
- Target: ASD (0 = No, 1 = Yes)  

### Data Preprocessing
- Label Encoding for categorical features  
- Feature Selection (A1–A10 only)  
- Train-Test Split (80:20)  
- Feature Scaling using StandardScaler  

###  Models Used
- Logistic Regression  
- Support Vector Machine (RBF Kernel)  
- XGBoost  

###  Model Training
- Models trained on processed dataset  
- Evaluated using accuracy score  
- Best model selected automatically  

---

##  Results

| Model                  | Accuracy |
|-----------------------|---------|
| Logistic Regression   | 85.62%  |
| SVM (RBF Kernel)      | 84.38%  |
| XGBoost              | 83.13%  |

###  Best Model
- Logistic Regression selected as best model  

###  Model Saving
- Model saved as `model.pkl`  
- Scaler saved as `scaler.pkl`  

---

##  Conclusion
- Logistic Regression performed best with 85.62% accuracy  
- AQ-10 features are effective for ASD prediction  
- Preprocessing significantly improves performance  
- ML can assist in early autism screening  

 Note: This system is for screening only and not a medical diagnosis tool.

---

##  Future Scope
- Use larger and diverse datasets  
- Apply Deep Learning models  
- Add demographic and medical features  
- Build web application (Streamlit/Flask)  
- Use cross-validation techniques  
- Add model explainability (SHAP/LIME)  

---

##  References
- Thabtah, F. (2017)  
- Oh, S. L. et al. (2021)  
- Allison, C. et al. (2012)  
- Xu, W. et al. (2025)  
- CDC (2023)  
- GeeksforGeeks (2025)  

---

##  How to Run

```bash
# Clone repository
git clone https://github.com/your-username/autism-prediction-ml.git

# Install dependencies
pip install -r requirements.txt

# Run the project
python main.py
