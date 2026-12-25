# Placement prediction demo

A small legacy Flask app that predicts placement from CGPA and IQ.

From the repository root, after installing dependencies:

```bash
cd projects/placement-prediction
python app.py
```

Open http://127.0.0.1:5000. This is an educational local demo, not a validated model or production service. The existing `model.pkl` is preserved. Only load a pickle from a trusted source; it can execute code. The historical training notebook uses scaled input features, but the app supplies raw features. Predictions and compatibility of the serialized model are not verified; retrain/export a complete preprocessing pipeline before relying on it. The reorganized training notebook writes a separate local artifact rather than overwriting this model.
