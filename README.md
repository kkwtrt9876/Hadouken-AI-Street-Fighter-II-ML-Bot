# 🥋 Hadouken-AI: Street Fighter II ML Bot

Hadouken-AI is an advanced Machine Learning project that implements an automated fighting bot for *Street Fighter II Turbo*. The bot leverages Deep Learning (Keras/TensorFlow) and Scikit-learn to make real-time combat decisions based on the game state extracted from the BizHawk emulator.

---

## 🧠 Model & Intelligence

The bot is trained using a supervised learning approach on human-play data. Key components include:

- **State Perception**: The bot receives a `GameState` object every frame, containing health, coordinates, and action states for both players.
- **Decision Engine**: Uses a trained Deep Learning model (`.h5`) and supplementary Scikit-learn models (`.joblib`) to predict the optimal button combinations for the current frame.
- **Action Execution**: Converts model predictions into `Command` objects that simulate SNES controller inputs.

---

## 🏗️ Project Structure

```bash
├── data/               # CSV datasets for training (data_1.csv, data_2.csv)
├── docs/               # Technical reports and project documentation
├── models/             # Trained models (.h5) and scalers (.joblib)
├── notebooks/          # Jupyter notebooks for model training and analysis
├── src/                # Core Python API and Bot logic
│   ├── bot3.py         # Main AI logic & model inference
│   ├── controller2.py  # Socket communication with BizHawk
│   ├── data_maker.py   # Dataset generation utility
│   ├── game_state.py   # Game state representation
│   └── player.py       # Player state encapsulation
├── .gitignore          # Git exclusion rules
├── README.md           # Project documentation
└── requirements.txt    # Python dependencies
```

---

## 🚀 Getting Started

### 1. Prerequisites
- **Emulator**: BizHawk (with SNES core).
- **ROM**: *Street Fighter II Turbo (U).smc*.
- **Python**: 3.6.3 or above.

### 2. Installation
```bash
# Clone the repository and install dependencies
pip install -r requirements.txt
```

### 3. Running the Bot
1. Open **BizHawk** and load the Street Fighter II ROM.
2. Open the **Tool Box** (Shift+T) in the emulator.
3. Start the Python controller:
   ```bash
   python src/controller2.py 1
   ```
4. Click the **Gyroscope Bot** icon in the Tool Box to connect.

---

## 📊 Data Collection
To train your own model, use `src/data_maker.py` while playing the game manually. This will record your actions and the corresponding game states into `data/`.

---

## 📄 License
This project is licensed under the MIT License.
