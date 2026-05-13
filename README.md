# 🧠 MindGuard AI - Mental Health Predictor

A smart web application that predicts student mental health issues using machine learning. This app helps identify students who might need mental health support based on their personal, academic, and health information.

---

## 📋 Features

- **Simple Web Interface**: Easy-to-use form to input student information
- **AI-Powered Prediction**: Uses a trained machine learning model to predict depression risk
- **Real-time Results**: Get instant predictions after submitting the form
- **Beautiful UI**: Modern, responsive design with smooth animations
- **CORS Enabled**: Frontend and backend communicate seamlessly

---

## 🎯 What Information Does It Collect?

The app asks for:

- **Personal Info**: Gender, Age, Marital Status
- **Academic Info**: Course, Year of Study, CGPA
- **Health Info**: Anxiety, Panic Attacks, Specialist Treatment

---

## 🛠️ Tech Stack

### Backend

- **Flask**: Web framework for the API
- **Python**: Core programming language
- **Scikit-Learn**: Machine learning library
- **Pandas**: Data processing
- **Joblib**: Model saving/loading

### Frontend

- **HTML**: Page structure
- **CSS**: Beautiful styling with animations
- **JavaScript**: Form handling and API calls

---

## 📦 Installation & Setup

### 1️⃣ Prerequisites

Make sure you have Python 3.8+ installed on your system.

### 2️⃣ Install Dependencies

Navigate to the backend folder and install requirements:

```bash
cd backend
pip install -r requirement.txt
```

### 3️⃣ Train the Model

Before running the app, train the machine learning model:

```bash
python train_and_save.py
```

You should see:

```
📊 Loading dataset...
✓ Dataset loaded successfully! Shape: (xx, xx)

🧠 Training model...
✓ Training accuracy: 0.XXXX
✓ Testing accuracy: 0.XXXX
✓ Model saved successfully at: mental_health.pkl
```

### 4️⃣ Start the Backend

Run the Flask server:

```bash
python app.py
```

You should see:

```
Running on http://127.0.0.1:5000
```

### 5️⃣ Open the Frontend

Open the `index.html` file in your web browser:

- Right-click on `frontend/index.html` and select "Open with Browser"
- Or manually navigate to the file in your browser

---

## 🚀 How to Use

1. Fill in all the fields in the form
2. Answer questions about anxiety, panic attacks, and specialist treatment
3. Click the **"Predict Mental Health"** button
4. Wait for the AI prediction result
5. The result will show whether the prediction is "Yes" or "No" for depression risk

---

## 📁 Project Structure

```
Mental-Health-Predictor/
│
├── frontend/
│   ├── index.html          # Main webpage
│   ├── scripts.js          # JavaScript for form handling
│   └── style.css           # Beautiful styling
│
├── backend/
│   ├── app.py              # Flask API server
│   ├── train_and_save.py   # Train and save the model
│   ├── requirement.txt     # Python dependencies
│   ├── mental_health.pkl   # Saved trained model
│   │
│   ├── data/
│   │   ├── load_data.py    # Load CSV data
│   │   └── Student Mental health.csv  # Training dataset
│   │
│   └── model/
│       └── train_model.py  # ML model training code
│
└── README.md               # This file
```

---

## 🔧 Troubleshooting

### Issue: "Model not loaded"

**Solution**: Run `python train_and_save.py` to train the model first

### Issue: "Backend Error"

**Solution**: Make sure the Flask server is running on `http://127.0.0.1:5000`

### Issue: "Cannot find CSV file"

**Solution**: Make sure `Student Mental health.csv` is in the `backend/data/` folder

### Issue: Module not found errors

**Solution**: Install all dependencies with `pip install -r requirement.txt`

---

## 💡 What Happens Behind the Scenes?

1. **You fill the form** → Frontend collects your data
2. **You click Predict** → Data is sent to the backend API
3. **Backend receives data** → Converts it to the right format
4. **Model predicts** → Uses trained ML model to make prediction
5. **Result sent back** → Frontend displays the prediction result

---

## 📊 Machine Learning Model

- **Algorithm**: Random Forest Classifier
- **Features**: 9 input fields
- **Target**: Depression Risk (Yes/No)
- **Accuracy**: Trained on student mental health dataset

---

## ⚠️ Important Notes

- This app is for **educational purposes** only
- Results should NOT replace professional medical advice
- Always consult a healthcare professional for mental health concerns
- The model is trained on specific student data, predictions may vary

---

## 📝 Dataset

The model is trained on `Student Mental health.csv` which contains data about students and their mental health status.

---

## 🤝 Contributing

Feel free to improve this project by:

- Adding more features
- Improving the UI/UX
- Enhancing the ML model
- Fixing bugs

---

## 📄 License

This project is open source and free to use for educational purposes.

---

## 👨‍💻 Created By

**AI Student Project** - Mental Health Awareness

---

## 📞 Support

If you encounter any issues:

1. Check the Troubleshooting section
2. Make sure all files are in the correct locations
3. Verify all dependencies are installed
4. Check that both frontend and backend are running

---

**Happy Predicting! 🎉**
