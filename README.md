# ASL Translation to Text & Speech

Real-time American Sign Language (ASL) translation system using YOLO for hand sign detection and text-to-speech output.

---

## Features

- Real-time hand sign detection (A-Z alphabet)
- YOLO-based gesture recognition
- Text-to-speech output
- Temporal smoothing for stable predictions
- Jupyter notebooks for training and evaluation

---

## Installation

```bash
git clone https://github.com/doopii/asl-translation-to-text-speech.git
cd asl-translation-to-text-speech
pip install -r requirements.txt
```

---

## Usage

```bash
python app/main.py
```

**Controls:**
- `Q` - Quit
- `M` - Mute/unmute
- `P` - Pause/resume

---

## Project Structure

```
├── app/              # Main application
├── config/           # Configuration files
├── data/             # Training/validation datasets
├── models/           # Trained models
├── notebooks/        # Training & evaluation notebooks
└── runs/             # YOLO outputs
```

---

## Training

Use the Jupyter notebooks:
1. `01_data_exploration.ipynb` - Explore dataset
2. `02_model_training.ipynb` - Train model
3. `03_evaluation.ipynb` - Evaluate performance

---

## License

MIT License
