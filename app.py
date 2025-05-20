import streamlit as st
import joblib
import pandas as pd
import numpy as np
import re
import requests
from urllib.parse import urlparse
from bs4 import BeautifulSoup
import socket
from sklearn.ensemble import RandomForestClassifier
from datetime import datetime
import whois


# Load models
@st.cache_resource
def load_models():
    email_model = joblib.load(r"E:\phishing_detector_app\models\email_model.pkl")
    website_model = joblib.load(r"E:\phishing_detector_app\models\website_model.pkl")
    return email_model, website_model

email_model, website_model = load_models()



# Feature extractor for a given URL
def extract_features(url):
    features = []

    # Helper: get domain name from URL
    def get_domain(url):
        try:
            return urlparse(url).netloc
        except:
            return ""

    # 1. Have_IP
    try:
        ip = socket.gethostbyname(get_domain(url))
        have_ip = 1 if re.match(r"\d+\.\d+\.\d+\.\d+", url) else 0
    except:
        have_ip = 1
    features.append(have_ip)

    # 2. Have_At
    features.append(1 if "@" in url else 0)

    # 3. URL_Length
    features.append(len(url))

    # 4. URL_Depth (number of subdirectories)
    try:
        path = urlparse(url).path
        depth = len([i for i in path.split("/") if i])
    except:
        depth = 0
    features.append(depth)

    # 5. Redirection "//" in path
    features.append(1 if '//' in urlparse(url).path else 0)

    # 6. https_Domain
    features.append(1 if 'https' in get_domain(url) else 0)

    # 7. TinyURL
    shortening_services = r"bit\.ly|goo\.gl|shorte\.st|go2l\.ink|x\.co|ow\.ly|"
    shortening_services += r"t\.co|tinyurl|tr\.im|is\.gd|cli\.gs|yfrog\.com|"
    shortening_services += r"migre\.me|ff\.im|tiny\.cc|url4\.eu|twit\.ac|su\.pr|"
    shortening_services += r"twurl\.nl|snipurl\.com|short\.to|BudURL\.com|ping\.fm|"
    shortening_services += r"post\.ly|Just\.as|bkite\.com|snipr\.com|fic\.kr|loopt\.us|"
    shortening_services += r"doiop\.com|short\.ie|kl\.am|wp\.me|rubyurl\.com|"
    shortening_services += r"om\.ly|to\.ly|bit\.do|lnkd\.in|db\.tt|qr\.ae|adf\.ly|"
    shortening_services += r"bitly\.com|cur\.lv|tinyurl\.com|ow\.ly|bit\.ly|ity\.im|"
    shortening_services += r"q\.gs|po\.st|bc\.vc|twitthis\.com|u\.to|j\.mp|buzurl\.com|"
    shortening_services += r"cutt\.us|u\.bb|yourls\.org|prettylinkpro\.com|scrnch\.me|"
    shortening_services += r"filoops\.info|vzturl\.com|qr\.net|1url\.com|tweez\.me|v\.gd|"
    shortening_services += r"tr\.im|link\.zip\.net"
    features.append(1 if re.search(shortening_services, url) else 0)

    # 8. Prefix/Suffix
    features.append(1 if '-' in get_domain(url) else 0)

    # 9. DNS Record
    try:
        domain = get_domain(url)
        w = whois.whois(domain)
        dns_record = 0 if w.domain_name is None else 1
    except:
        dns_record = 0
    features.append(dns_record)

    # 10. Web Traffic (dummy value: real traffic requires Alexa API or similar)
    features.append(0)

    # 11. Domain Age
    try:
        creation_date = w.creation_date
        if isinstance(creation_date, list):
            creation_date = creation_date[0]
        age = (datetime.now() - creation_date).days // 30 if creation_date else 0
        domain_age = 0 if age < 6 else 1
    except:
        domain_age = 0
    features.append(domain_age)

    # 12. Domain End (expiry within 6 months)
    try:
        expiration_date = w.expiration_date
        if isinstance(expiration_date, list):
            expiration_date = expiration_date[0]
        end = (expiration_date - datetime.now()).days // 30 if expiration_date else 0
        domain_end = 0 if end < 6 else 1
    except:
        domain_end = 0
    features.append(domain_end)

    # 13. iFrame (requires actual page analysis — use dummy)
    features.append(0)

    # 14. Mouse_Over (dummy)
    features.append(0)

    # 15. Right_Click (dummy)
    features.append(0)

    # 16. Web_Forwards (dummy)
    features.append(0)

    return features




# Streamlit UI
st.title("Phishing Detection System")
st.write("This app detects phishing websites and phishing emails using pre-trained machine learning models.")

option = st.radio("Choose Detection Type:", ["Website URL", "Email Text"])

if option == "Email Text":
    st.header("Phishing Email Detection")
    email_text = st.text_area("Paste full email content (subject + body):")
    if st.button("Check Email"):
        if email_text:
            prediction = email_model.predict([email_text])[0]
            st.success("Phishing Email" if prediction == 1 else "Legitimate Email")
        else:
            st.warning("Please enter email content.")
else:
    st.header("Phishing Website Detection")
    url = st.text_input("Enter Website URL:")
    if st.button("Check Website"):
        if url:
            features = extract_features(url)
            if len(features) == 16:
                prediction = website_model.predict([features])[0]
                st.success("Phishing Website" if prediction == 1 else "Legitimate Website")
            else:
                st.error("Could not extract all required features.")
        else:
            st.warning("Please enter a URL.")
