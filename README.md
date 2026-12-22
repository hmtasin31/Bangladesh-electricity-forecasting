# ⚡ DhakaGrid — Dhaka Load Shedding Prediction

<p align="center">
  <strong>Machine Learning–based estimates of electricity load shedding in Dhaka, Bangladesh.</strong>
  <br />
  Select a date, get an estimated load-shedding value, and explore the yearly prediction trend.
</p>

<p align="center">
  <a href="https://dhaka-loadshedding.streamlit.app/"><strong>🚀 Live Demo</strong></a>
  &nbsp;·&nbsp;
  <a href="https://github.com/hmtasin31/Bangladesh-electricity-forecasting">Source Code</a>
</p>

---

## 🌐 Live Application

**Try the project here:**  
### [⚡ Open DhakaGrid — Live App](https://dhaka-loadshedding.streamlit.app/)

The app is deployed with Streamlit Community Cloud. Open the link, choose a date, and click **Predict load shedding**.

## 📌 Project Overview

DhakaGrid is a machine learning project that estimates electricity load shedding in Dhaka using historical Bangladesh electricity data. The application provides a simple date-based interface so visitors do not need to enter technical electricity-demand or supply values themselves.

The project also includes a yearly prediction chart and a downloadable CSV file for the 2026 estimates.

## ✨ Features

- 📅 **Date-based prediction:** Select a date using the calendar.
- ⚡ **Estimated load shedding:** View the predicted value in megawatts (MW).
- 💡 **Load-shedding level:** See a simple level such as Little or none, Low, Medium, or High.
- 📈 **2026 yearly trend:** Explore the predicted load-shedding values throughout the year.
- 📥 **CSV export:** Download the 2026 prediction data.
- 🧠 **Model information:** View model details and evaluation metrics in the About section.

## 🛠️ Technology Stack

- **Python** — programming language
- **Pandas & NumPy** — data processing
- **Scikit-learn** — machine learning
- **Joblib** — loading the saved model bundle
- **Streamlit** — interactive web application
- **Matplotlib / Streamlit charting** — data visualization

## 🤖 How It Works

1. Historical electricity data is prepared and used for model development.
2. A trained regression model is saved in a model bundle.
3. The Streamlit app loads the saved model and supporting data.
4. A visitor selects a date.
5. If a matching date is available in the dataset, the app can show the recorded value. Otherwise, it estimates load shedding using data from a similar time of year.
6. The result is displayed in MW, along with a simple load-shedding level.

## 📊 Model Evaluation

The project includes an **About the model** page with evaluation information such as the train and test R² scores, Mean Absolute Error (MAE), and Mean Squared Error (MSE).

These metrics describe performance on the evaluation data. They do not guarantee that a future date's estimate will be exact.

## 🚀 Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/hmtasin31/Bangladesh-electricity-forecasting.git
cd Bangladesh-electricity-forecasting
```

### 2. Create and activate a virtual environment

**Windows PowerShell:**

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Start the Streamlit app

```bash
python -m streamlit run app.py
```

The app will open locally in your browser.

## 📁 Project Files

| File | Description |
|---|---|
| `app.py` | Streamlit web application |
| `model_bundle.pkl` | Saved machine learning model and supporting data |
| `analysis.ipynb` | Notebook for project analysis and model development |
| `requirements.txt` | Python package dependencies |

## ⚠️ Important Note

This project is an educational machine learning application. Its outputs are **estimates**, not official forecasts or real-time outage reports from an electricity authority. Predictions for dates without recorded observations are inferred from historical patterns and may differ from actual load shedding.

## 👨‍💻 Author

**Hanjala Mahmud Tasin**  
Diploma Student in Computer Science & Technology  
Bangladesh

- GitHub: [@hmtasin31](https://github.com/hmtasin31)
- LinkedIn: [Hanjala Mahmud Tasin](https://linkedin.com/in/hanjala-mahmud-tasin)

---

<p align="center">
  Made with Python, Machine Learning & Streamlit ⚡
</p>
