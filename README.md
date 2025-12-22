# ZEO-ESTIMATE: AI-Powered Real Estate Valuation System

![Premium Interface](frontend/public/bg.png) 
*(Note: Please ensure the background image is placed in `frontend/public/bg.png`)*

## 1. Executive Summary
**Zeo-Estimate** is an enterprise-grade real estate valuation platform designed for high-accuracy market predictions. Unlike traditional rule-based systems, Zeo-Estimate leverages advanced machine learning (Random Forest + Geospatial Clustering) to provide real-time, data-driven property valuations.

This system was engineered to address critical data leakage issues found in legacy models and now provides scientifically valid, medically accurate pricing estimates suitable for financial underwriting and portfolio analysis.

## 2. Key Features
- **Geospatial Intelligence:** Automatically detects location "zones" using K-Means clustering on coordinates, capturing neighborhood premium factors without bias.
- **Leakage-Free Modeling:** Rigorously retrained model removing `price_per_sqft` leakage, ensuring predictions are based purely on intrinsic property attributes.
- **Enterprise UX:** A premium, "Dark Glass" aesthetic interface built with React and Tailwind CSS v4, designed for financial analysts and high-net-worth clients.
- **Interactive Mapping:** Integrated Leaflet maps for precise location pin-pointing.

## 3. Technical Architecture
The system follows a modern microservices-lite architecture:

- **Frontend:** React 19, Vite, Tailwind CSS v4, Framer Motion, Leaflet.
- **Backend:** Flask (Python), Pandas, Scikit-Learn logic.
- **AI Core:** Random Forest Regressor, K-Means Clusterer (persisted via Joblib).

## 4. Installation & Deployment

### Prerequisites
- Node.js (v18+)
- Python (v3.9+)

### Step 1: Backend Setup
The backend serves the AI models and handles prediction logic.
```bash
cd api
pip install -r requirements.txt  # Ensure flask, pandas, scikit-learn, joblib are installed
python zeo_api.py
```
*Server will start on `http://127.0.0.1:5001`*

### Step 2: Frontend Setup
The frontend provides the user interface.
```bash
cd frontend
npm install
npm run dev
```
*Application will launch on `http://localhost:5173`*

## 5. Usage Guide
1. Launch the application.
2. Use the map to select the property's location (Lat/Long is auto-captured).
3. Input property details (BHK, Square Footage, Condition).
4. Click **"Get Estimate"** to receive the AI-generated market value and confidence range.

## 6. Project Documentation
For distinct stakeholders, we have included the following detailed artifacts:

- **[Audit & Remediation Report](C:/Users/ACER/.gemini/antigravity/brain/75f32ebe-272f-45d0-b025-ed2e948f54cc/audit_report.md):**  Full technical breakdown of the initial state, the critical "leakage" bug, and the engineering modifications made.
- **[Walkthrough & Demo](C:/Users/ACER/.gemini/antigravity/brain/75f32ebe-272f-45d0-b025-ed2e948f54cc/walkthrough.md):**  Visual guide showing the application's features, map integration, and user flow.
- **[Deployment Manual](C:/Users/ACER/.gemini/antigravity/brain/75f32ebe-272f-45d0-b025-ed2e948f54cc/deployment.md):**  SOP for IT/DevOps teams to deploy this system to production.

---
**Prepared for:** [Client Name / Financial Institute]
**Version:** 2.0 (Enterprise Release)
