# ZEO-ESTIMATE

<div align="center">

**AI-Powered Real Estate Valuation System**

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![React](https://img.shields.io/badge/React-19-61DAFB.svg)](https://reactjs.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0+-000000.svg)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

*Enterprise-grade property valuation powered by advanced machine learning*

</div>

---

## 📋 Table of Contents

- [Overview](#overview)
- [Key Features](#key-features)
- [Technical Architecture](#technical-architecture)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Documentation](#documentation)
- [Contributing](#contributing)
- [License](#license)

---

## 🎯 Overview

**Zeo-Estimate** is an enterprise-grade real estate valuation platform that delivers high-accuracy market predictions through advanced machine learning. Unlike traditional rule-based systems, Zeo-Estimate leverages Random Forest algorithms combined with geospatial clustering to provide real-time, data-driven property valuations suitable for financial underwriting and portfolio analysis.

### Why Zeo-Estimate?

- **Scientifically Valid**: Rigorously engineered to eliminate data leakage found in legacy models
- **Geospatial Intelligence**: Captures neighborhood premium factors without algorithmic bias
- **Enterprise-Ready**: Built for financial analysts, real estate professionals, and high-net-worth clients
- **Real-Time Predictions**: Instant valuations with confidence intervals

---

## ✨ Key Features

### 🗺️ **Geospatial Intelligence**
Automatically detects location zones using K-Means clustering on coordinates, capturing neighborhood premium factors and market micro-trends without bias.

### 🔒 **Leakage-Free Modeling**
Rigorously retrained model that removes `price_per_sqft` leakage, ensuring predictions are based purely on intrinsic property attributes for scientifically valid results.

### 🎨 **Enterprise UX**
Premium "Dark Glass" aesthetic interface built with React and Tailwind CSS v4, designed specifically for financial analysts and professional use cases.

### 🗺️ **Interactive Mapping**
Integrated Leaflet maps for precise location selection with automatic coordinate capture and visual property positioning.

### 📊 **Confidence Intervals**
Every prediction includes statistical confidence ranges for informed decision-making and risk assessment.

---

## 🏗️ Technical Architecture

### System Design

Zeo-Estimate follows a modern microservices-lite architecture:

```
┌─────────────────┐
│   React 19 UI   │  ← User Interface Layer
│  Tailwind CSS   │
│ Framer Motion   │
└────────┬────────┘
         │ HTTP/JSON
┌────────┴────────┐
│   Flask API     │  ← Business Logic Layer
│   Python 3.9+   │
└────────┬────────┘
         │
┌────────┴────────┐
│   ML Pipeline   │  ← Intelligence Layer
│ Random Forest   │
│   K-Means       │
└─────────────────┘
```

### Technology Stack

**Frontend**
- React 19 with Vite
- Tailwind CSS v4
- Framer Motion (animations)
- Leaflet (mapping)

**Backend**
- Flask (Python web framework)
- Pandas (data manipulation)
- Scikit-Learn (ML algorithms)
- Joblib (model persistence)

**AI/ML Core**
- Random Forest Regressor
- K-Means Clustering
- Geospatial feature engineering

---

## 📦 Prerequisites

Before installation, ensure you have:

- **Node.js** v18 or higher ([Download](https://nodejs.org/))
- **Python** v3.9 or higher ([Download](https://www.python.org/downloads/))
- **pip** (Python package manager)
- **npm** or **yarn** (Node package manager)

---

## 🚀 Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/zeo-estimate.git
cd zeo-estimate
```

### Step 2: Backend Setup

Navigate to the API directory and install dependencies:

```bash
cd api
pip install -r requirements.txt
```

**Required Python packages:**
- flask
- pandas
- scikit-learn
- joblib
- flask-cors

Start the Flask server:

```bash
python zeo_api.py
```

✅ Backend server will start on `http://127.0.0.1:5001`

### Step 3: Frontend Setup

In a new terminal, navigate to the frontend directory:

```bash
cd frontend
npm install
```

**Important:** Ensure the background image is placed at:
```
frontend/public/bg.png
```

Start the development server:

```bash
npm run dev
```

✅ Application will launch on `http://localhost:5173`

---

## 💡 Usage

### Basic Workflow

1. **Launch Application**
   - Open your browser and navigate to `http://localhost:5173`

2. **Select Location**
   - Use the interactive map to pinpoint the property location
   - Latitude and longitude are automatically captured

3. **Enter Property Details**
   - **BHK Configuration**: Number of bedrooms (1-5+)
   - **Square Footage**: Total area in square feet
   - **Property Condition**: Excellent, Good, Average, or Poor

4. **Get Valuation**
   - Click "Get Estimate" to receive AI-generated market value
   - Review the confidence range and prediction details

### Example Input

```
Location: 12.9716° N, 77.5946° E (Bangalore)
BHK: 3
Area: 1500 sq ft
Condition: Good
```

### Example Output

```
Estimated Value: ₹85,00,000
Confidence Range: ₹82,50,000 - ₹87,50,000
Market Zone: Premium Urban Cluster
```

---

## 📁 Project Structure

```
zeo-estimate/
├── api/
│   ├── zeo_api.py              # Flask API server
│   ├── requirements.txt        # Python dependencies
│   ├── models/                 # Trained ML models
│   │   ├── rf_model.pkl       # Random Forest model
│   │   └── kmeans_model.pkl   # K-Means clusterer
│   └── data/                   # Training datasets
│
├── frontend/
│   ├── src/
│   │   ├── components/        # React components
│   │   ├── App.jsx           # Main application
│   │   └── main.jsx          # Entry point
│   ├── public/
│   │   └── bg.png            # Background image (required)
│   ├── package.json
│   └── vite.config.js
│
├── docs/
│   ├── audit-report.md       # Technical audit documentation
│   ├── walkthrough.md        # User guide with screenshots
│   └── deployment.md         # Production deployment guide
│
└── README.md                  # This file
```

---

## 📚 Documentation

Comprehensive documentation is available for different stakeholders:

### For Developers
- **[Audit & Remediation Report](docs/audit-report.md)**: Technical breakdown of the data leakage issue and engineering solutions implemented

### For Users
- **[Walkthrough & Demo Guide](docs/walkthrough.md)**: Visual guide with screenshots showing application features and user flow

### For DevOps/IT Teams
- **[Deployment Manual](docs/deployment.md)**: Production deployment procedures, environment configuration, and SOP

---

## Contributing

We welcome contributions! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Code Standards

- Follow PEP 8 for Python code
- Use ESLint configuration for JavaScript/React
- Write meaningful commit messages
- Include unit tests for new features

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

##  Acknowledgments

- Built for real estate professionals
- Powered by Scikit-Learn and React ecosystems
- Geospatial data processing inspired by modern GIS systems

---

## Support

For questions, issues, or feature requests:

- **Issues**: [GitHub Issues](https://github.com/yourusername/zeo-estimate/issues)
- **Email**: support@zeo-estimate.com
- **Documentation**: [Full Documentation](https://docs.zeo-estimate.com)

---

<div align="center">

**Made with 🏡 for better real estate decisions**

⭐ Star us on GitHub if you find this project useful!

</div>
