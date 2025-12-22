# ZEO-ESTIMATE: Project Walkthrough

We have successfully built a premium Real Estate Valuation platform similar to Zillow's Zestimate.

## 1. Premium UI Experience
The application features a "Dark Mode" aesthetic with glassmorphism effects, powered by Tailwind CSS.

![Initial Page Load](/initial_page_load_1766383980567.png)

## 2. Interactive Map & Form
Users can select their exact location using an interactive Leaflet map, ensuring the model uses precise geospatial data for the valuation.

## 3. AI-Powered Valuation
Upon submitting the details, the system runs a two-step inference:
1. **Location Clustering:** Determines the economic "zone" of the property based on coordinates.
2. **Price Prediction:** Uses the zone + property details (BHK, Sqft, Condition) to estimate value.

![Estimation Result](/estimation_result_1766384028156.png)

## How to Run
1. **Start Backend:**
   ```bash
   cd api
   python zeo_api.py
   ```
2. **Start Frontend:**
   ```bash
   cd frontend
   npm run dev
   ```
