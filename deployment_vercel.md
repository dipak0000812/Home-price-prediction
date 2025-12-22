# How to Deploy on Vercel

## 1. Prepare the Configuration
I have already pushed the necessary configuration files to the repository:
- `vercel.json`: Handles routing between the React frontend and Python backend.
- `frontend/src/App.jsx`: Updated to talk to the backend via Vercel's internal routing.

## 2. Vercel Project Setup (In the Dashboard)
1. **Import Project:** Select `dipak0000812/Home-price-prediction`.
2. **Framework Preset:** Select **Vite**.
3. **Root Directory:**
   - Click "Edit" next to Root Directory.
   - Select `frontend` folder? **NO**.
   - **KEEP IT AS `./` (Root)** because we are deploying a Monorepo (Backend + Frontend).
     *(See Note below if you want separate deployments).*
   
   **CRITICAL SETTING FOR MONOREPO:**
   - Actually, for the `vercel.json` I created to work, you should keep the **Root Directory as `./`**.
   - However, Vercel might try to auto-detect the frontend. If it asks, override the Build Command.
   - **Build Command:** `cd frontend && npm install && npm run build`
   - **Output Directory:** `frontend/dist`
   - **Install Command:** `cd frontend && npm install`

## 3. Environment Variables
You shouldn't need any for this basic setup, but if you add external databases later, add them here.

## 4. Deploy
Click **Deploy**. Vercel will:
1. Build the React app.
2. Set up the Python Serverless Function for `api/zeo_api.py`.
3. Route `/api/*` traffic to the Python script and everything else to the React app.

---
**Troubleshooting:**
If the build fails finding `requirements.txt`, ensure it is in the `api/` folder.
