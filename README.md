# 12_dashboard_capstone — Streamlit App

A simple Streamlit dashboard showing **Canadian population** by province/territory over time, with selectable **start/end quarters**, a **location selector**, and **comparison** tab.

**Live Data Source:** [Statistics Canada](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1710000901)  
**CSV used in app:** Raw file hosted on the course repo (read at runtime).

##  Run locally

```bash
# (optional) create and activate a virtual env
# python -m venv .venv && .\.venv\Scripts\activate   # Windows
# source .venv/bin/activate                          # macOS/Linux

pip install -r requirements.txt
streamlit run main.py
```

##  Deploy on Render

1. **Create a `requirements.txt`**  
    Ensure all dependencies are listed.

2. **Add a `render.yaml` (optional but recommended):**
    ```yaml
    services:
      - type: web
         name: streamlit-dashboard
         env: python
         buildCommand: "pip install -r requirements.txt"
         startCommand: "streamlit run main.py"
         autoDeploy: true
    ```

3. **Push your code to GitHub.**

4. **Create a new Web Service on [Render](https://render.com):**
    - Connect your repo.
    - Set the start command to `streamlit run main.py`.
    - Select Python environment.

5. **Access your deployed app via the provided Render URL.**

##  Project Structure

```
├── main.py
├── requirements.txt
├── README.md
└── data/
     └── population.csv
```

##  Live Demo
The app is deployed on Render: [View Dashboard](https://12-dashboard-capstone.onrender.com)


##  Notes

- Make sure your data file is accessible to the app.
- For public deployment, avoid hardcoding secrets or credentials.
