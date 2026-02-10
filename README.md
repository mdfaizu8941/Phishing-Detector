 d
Copy code
# Phishing Detection System 🛡️🔍

A Machine Learning based **Phishing Detection System** built using **Python** and **Streamlit**.  
This project can detect:

✅ **Phishing Websites** (using URL feature extraction)  
✅ **Phishing Emails** (using trained ML model)

The application uses pre-trained models (`.pkl` files) to classify whether a website/email is legitimate or phishing.

---

## 🚀 Features
- Detect phishing websites by entering URL
- Detect phishing emails by pasting full email content
- Real-time prediction using Streamlit web app
- Extracts URL features such as:
  - URL length
  - Presence of IP address
  - Presence of '@' symbol
  - URL depth
  - Tiny URL detection
  - Domain age and expiration check using WHOIS
- User-friendly UI with instant output

---

## 🛠️ Tech Stack
- Python
- Streamlit
- Scikit-learn
- Joblib
- Pandas / NumPy
- WHOIS
- Regex
- Socket Networking

---

## 📂 Project Structure
phishing_detector_app/
│
├── app.py
├── models/
│ ├── email_model.pkl
│ ├── website_model.pkl
│
├── requirements.txt
└── README.md

yaml
Copy code

---

## ⚙️ Installation

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/yourusername/Phishing-Detector.git
cd Phishing-Detector
2️⃣ Install Required Libraries
bash
Copy code
pip install -r requirements.txt
If you don't have requirements.txt, install manually:

bash
Copy code
pip install streamlit joblib pandas numpy scikit-learn python-whois requests beautifulsoup4
▶️ Run the Application
bash
Copy code
streamlit run app.py
🖥️ Usage
🔹 Website URL Detection
Select Website URL

Enter a URL (example: https://example.com)

Click Check Website

Result will show:

Phishing Website 🚨

Legitimate Website ✅

🔹 Email Text Detection
Select Email Text

Paste complete email content (subject + body)

Click Check Email

Result will show:

Phishing Email 🚨

Legitimate Email ✅

📌 Models Used
This project uses pre-trained ML models:

email_model.pkl → Email phishing classifier

website_model.pkl → Website phishing classifier

Models are loaded using joblib.

🔐 Important Note
In your code, model paths are currently hardcoded like:

python
Copy code
joblib.load(r"E:\phishing_detector_app\models\email_model.pkl")
For GitHub deployment, it is recommended to use relative paths:

python
Copy code
joblib.load("models/email_model.pkl")
🌟 Future Improvements
Add dataset training feature inside app

Add scan history / logs

Improve website traffic feature (Alexa / SimilarWeb API)

Deploy on Streamlit Cloud / Render / Heroku

📸 Screenshots
(Add your screenshots here)

Example:

scss
Copy code
![Screenshot](screenshots/home.png)
🤝 Contributing
Contributions are welcome!
Feel free to fork this repository and create a pull request.

📄 License
This project is licensed under the MIT License.

 





