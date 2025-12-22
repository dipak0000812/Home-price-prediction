# ZEO-ESTIMATE: Deployment Guide

This document outlines the standard operating procedures (SOP) for deploying the **ZEO-ESTIMATE** application in a production environment.

## 1. System Requirements
- **OS:** Linux (Ubuntu 20.04 LTS recommended) / Windows Server 2019+
- **Runtime:** 
  - Python 3.9+ 
  - Node.js v18.0+
- **Hardware:**
  - CPU: 2 vCPUs minimum
  - RAM: 4 GB minimum (for model loading and build process)

## 2. Backend Deployment (API)

The backend exposes the AI model via a Flask REST API. For production, do NOT use the development server. Use a WSGI server like **Gunicorn**.

### 2.1. Setup
1. Navigate to the `api` directory.
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux
   # .\venv\Scripts\activate # Windows
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   pip install gunicorn
   ```

### 2.2. Production Run
Run the application using Gunicorn with 4 workers:
```bash
gunicorn -w 4 -b 0.0.0.0:5001 zeo_api:app
```

## 3. Frontend Deployment (UI)

The frontend is a Vite + React application that must be compiled into static assets for production hosting.

### 3.1. Build Process
1. Navigate to the `frontend` directory.
2. Install dependencies:
   ```bash
   npm install
   ```
3. Build the production artifacts:
   ```bash
   npm run build
   ```
   *This command will generate a `dist/` folder containing optimized HTML, CSS, and JS files.*

### 3.2. Hosting
Serve the contents of the `dist/` folder using a high-performance web server like **Nginx** or **Apache**, or a static host like **Vercel/Netlify**.

#### Nginx Configuration Example:
```nginx
server {
    listen 80;
    server_name zestimate.yourbank.com;

    location / {
        root /var/www/zestimate/frontend/dist;
        try_files $uri $uri/ /index.html;
    }

    # Proxy API requests to Backend
    location /predict {
        proxy_pass http://localhost:5001;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

## 4. Maintenance & Monitoring
- **Logs:** Monitor Gunicorn logs for 500 errors.
- **Model Updates:** To update the pricing model, simply replace the `zeo_price_predictor.pkl` and `zeo_location_clusterer.pkl` files in the `model/` directory and restart the Gunicorn service. No code changes are required.

---
**Security Note:** Ensure your server firewall (UFW/AWS Security Groups) only exposes ports 80/443 to the public. Port 5001 (API) should be internal-only or protected.
