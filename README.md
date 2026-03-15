# Patient Management API (FastAPI)

A simple FastAPI project for managing patient records (CRUD) stored in a JSON file.

## ✅ What it does

- Stores patient data in `pasents.json`
- Supports:
  - Create patient
  - Read all patients / single patient
  - Update patient (partial updates allowed)
  - Sort patients by `weight`, `height`, or `bmi`
- Uses **Pydantic models** with computed fields:
  - `bmi` (Body Mass Index)
  - `verdict` (Underweight / Normal / Overweight / Obese)

## ▶️ Run locally

```bash
python -m venv venv
source venv/bin/activate
pip install fastapi uvicorn
uvicorn main:app --reload
```

Then open: http://127.0.0.1:8000/docs

## 📦 Endpoints

- `GET /` - Health check
- `GET /view` - Get all patients
- `GET /patient/{patient_id}` - Get patient by ID
- `PUT /edit/{patient_id}` - Update patient (partial allowed)
- `POST /create` - Create new patient
- `GET /sort?sort_by=weight&order=asc` - Sort patients

## 🧪 Notes

- Data is saved in `pasents.json` (simple file persistence)
- Full validation is performed using Pydantic

## ✅ GitHub
Once pushed, you can share the repo link and include this README for anyone wanting to try it.
