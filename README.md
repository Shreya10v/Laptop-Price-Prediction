# 💻 Laptop Price Predictor

Machine Learning-Based Laptop Price Estimation System

## Overview

**Laptop Price Predictor** is a machine learning-powered web application designed to estimate the price of a laptop based on its specifications.

The system allows users to configure different laptop components, including brand, RAM, processor, storage, graphics, and display specifications, and generates an estimated price in Indian Rupees (₹).

The project combines data preprocessing, feature engineering, and a trained machine learning pipeline with an interactive Streamlit interface to make laptop price estimation simple and accessible.

## Live Demo

Web Application: https://laptop-price-prediction-a.streamlit.app/

GitHub Repository: https://github.com/Shreya10v/Laptop-Price-Prediction

##  Key Features

- **Price Estimation:** Predicts the estimated laptop price based on user-selected specifications.
- **Multiple Configurations:** Supports different brands, laptop types, processors, operating systems, and hardware configurations.
- **Interactive Interface:** Clean two-column layout for easy input selection.
- **Automated Processing:** Prepares user inputs in the format required by the trained model.
- **Instant Results:** Displays the estimated price after submitting the specifications.
- **Reset Functionality:** Allows users to restore the default input values.

## Application Preview

### 01. Home Interface

<p align="center">
  <img src="screenshots/Homepage.png" alt="Laptop Price Predictor Homepage" width="90%">
</p>

### 02. Price Prediction

<p align="center">
  <img src="screenshots/prediction.png" alt="Laptop Price Prediction Result" width="90%">
</p>

## How It Works

The application follows a simple prediction workflow:

1. **Input Collection:** Users select laptop specifications through the Streamlit interface.
2. **Feature Preparation:** The selected specifications are organized into the required input format.
3. **Feature Engineering:** Screen size and resolution are used to calculate pixel density (PPI).
4. **Model Processing:** The trained machine learning pipeline processes the input features.
5. **Price Prediction:** The model generates an estimated price.
6. **Result Display:** The predicted price is displayed in INR.

## Specifications Considered

| Category | Parameters |
|---|---|
| Basic Details | Brand, Laptop Type, Operating System |
| Memory & Storage | RAM, SSD, SSHD |
| Processor & Graphics | Processor, GPU Brand |
| Display | Screen Size, Resolution, Touchscreen, IPS |
| Physical Specification | Weight |

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation and preprocessing |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning pipeline |
| Streamlit | Web application interface |
| Pickle | Saving and loading the trained pipeline |
| Git & GitHub | Version control and project hosting |
| Streamlit Community Cloud | Deploying the web application |

## Project Structure

```text
Laptop-Price-Prediction/
│
├── screenshots/
│   ├── homepage.png
│   └── prediction.png
│
├── app.py
├── pipe.pkl
├── traineddata.csv
├── requirements.txt
├── .gitignore
└── README.md
```
## System Architecture


                 ┌─────────────────────┐
                 │        User         │
                 └──────────┬──────────┘
                            │
                            ▼
                 ┌─────────────────────┐
                 │  Streamlit Frontend │
                 │   Input Interface   │
                 └──────────┬──────────┘
                            │
                            ▼
                 ┌─────────────────────┐
                 │  Input Processing   │
                 │  Feature Preparation│
                 └──────────┬──────────┘
                            │
                            ▼
                 ┌─────────────────────┐
                 │  PPI Calculation    │
                 │  and DataFrame      │
                 └──────────┬──────────┘
                            │
                            ▼
                 ┌─────────────────────┐
                 │ Trained ML Pipeline │
                 │   (pipe.pkl)        │
                 └──────────┬──────────┘
                            │
                            ▼
                 ┌─────────────────────┐
                 │ Random Forest       │
                 │ Regressor           │
                 └──────────┬──────────┘
                            │
                            ▼
                 ┌─────────────────────┐
                 │ Price Transformation│
                 │  exp(prediction)    │
                 └──────────┬──────────┘
                            │
                            ▼
                 ┌─────────────────────┐
                 │ Estimated Laptop    │
                 │ Price in INR        │
                 └─────────────────────┘
                 
##  Run Locally

Follow these steps to set up the project on your system.

**1. Clone the repository**

```bash
git clone https://github.com/Shreya10v/Laptop-Price-Prediction.git
```

**2. Navigate to the project directory**

```bash
cd Laptop-Price-Prediction
```

**3. Create a virtual environment**

```bash
python -m venv .venv
```

**4. Activate the environment**

Windows:

```bash
.venv\Scripts\activate
```

**5. Install the required dependencies**

```bash
pip install -r requirements.txt
```

**6. Start the application**

```bash
streamlit run app.py
```

The application will be available in your browser.

## Future Scope

- Explore additional machine learning algorithms.
- Improve prediction performance through model optimization.
- Expand the dataset with more laptop configurations.
- Introduce additional comparison and analysis features.

---

## License

This project is licensed under the MIT License.

See the [LICENSE](LICENSE) file for more information.

---

## Author

**Shreya Vishwakarma**

1. **Github:** [Shreya10V](https://github.com/Shreya10v)
2. **Project Repository:** [Laptop Price Predictor](https://github.com/Shreya10v/Laptop-Price-Prediction)


---

<p align="center">
  <b>Built with Python and Machine Learning.</b>
  <br>
  If you find this project interesting, consider giving it a ⭐ on GitHub!
</p>
