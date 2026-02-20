# 🛡️ Cyber Attack Propagation Simulation

> A discrete-time simulation of malware spread through a computer network using a modified **SIR epidemic model** on a **Barabasi-Albert scale-free graph** — comparing a defended network against an unprotected one.

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat&logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-1.24+-013243?style=flat&logo=numpy&logoColor=white)
![NetworkX](https://img.shields.io/badge/NetworkX-3.1+-orange?style=flat)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.7+-11557C?style=flat)
![Pandas](https://img.shields.io/badge/Pandas-2.0+-150458?style=flat&logo=pandas&logoColor=white)

---

## 📸 Output Previews

| 🖧 Network Final State | 📈 Infection Timeline |
|---|---|
| ![Network Comparison](outputs/network_comparison.png) | ![Infection Timeline](outputs/infection_timeline.png) |

| 📊 Epidemic Curve | 📋 Summary Table |
|---|---|
| ![Stacked Area](outputs/stacked_area_chart.png) | ![Summary Table](outputs/summary_table.png) |

---

## 🧠 How It Works

The simulation adapts the classic **SIR (Susceptible → Infected → Recovered)** model from epidemiology into a cybersecurity context:

| 🔬 SIR State | 💻 Cyber Equivalent | Description |
|---|---|---|
| **Susceptible** | Healthy node | Machine not yet compromised |
| **Infected** | Compromised node | Machine actively spreading malware |
| **Recovered** | Quarantined node | Machine detected and isolated |

The network is generated using the **Barabasi-Albert** preferential attachment model, producing a realistic hub-and-spoke topology similar to real enterprise networks.

### 🔁 Each Time Step (in order)

```
1. 🦠 Infection Spread   →  P(infect) = base_rate × (1 − target_security_level)
2. 🔍 IDS Detection      →  Infected nodes with IDS: P(detect) = 0.6  [defense only]
3. 🩹 Security Patching  →  Healthy nodes: P(patch) = 0.05, boost = +0.2  [defense only]
```

The loop ends early if all active infections are contained (zero active spreaders).

---

## 📁 Project Structure

```
📦 cyber-attack-simulation
 ┣ 📄 main.py                 # Entry point — runs both scenarios end to end
 ┣ 📂 src/
 ┃ ┣ 📄 config.py             # All tunable parameters in one place
 ┃ ┣ 📄 network.py            # Barabasi-Albert graph creation & node setup
 ┃ ┣ 📄 simulation.py         # Core engine: infection, detection, patching
 ┃ ┗ 📄 visualization.py      # All four output plots
 ┣ 📂 outputs/                # Auto-generated plots (created on run)
 ┣ 📄 requirements.txt
 ┗ 📄 README.md
```

---

## ⚙️ Installation

```bash
git clone https://github.com/your-username/cyber-attack-simulation.git
cd cyber-attack-simulation
pip install -r requirements.txt
```

---

## ▶️ Usage

```bash
python main.py
```

All four plots are saved automatically to the `outputs/` folder.

---

## 🎛️ Configuration

All parameters are in [`src/config.py`](src/config.py). Change them without touching any simulation logic.

| Parameter | Default | Description |
|---|---|---|
| `NUM_NODES` | `50` | Number of machines in the network |
| `EDGE_PARAM` | `3` | Edges per new node (Barabasi-Albert `m`) |
| `NUM_STEPS` | `30` | Maximum simulation time steps |
| `BASE_INFECTION_RATE` | `0.3` | Base probability of infection per contact |
| `NUM_INITIAL_INFECTED` | `2` | Patient-zero count (targets hub nodes) |
| `IDS_PROBABILITY` | `0.2` | Fraction of nodes with IDS installed |
| `IDS_DETECTION_PROB` | `0.6` | Per-step detection probability for IDS nodes |
| `PATCH_PROBABILITY` | `0.05` | Per-step chance a healthy node gets patched |
| `SECURITY_BOOST` | `0.2` | Security level increase per patch (capped at 1.0) |
| `SEED` | `42` | Random seed for reproducibility |

---

## 📦 Requirements

```
numpy>=1.24.0
networkx>=3.1
matplotlib>=3.7.0
pandas>=2.0.0
```

---

## 🛠️ Tech Stack

| Library | Role |
|---|---|
| 🔢 **NumPy** | Random number generation and probability rolls |
| 🕸️ **NetworkX** | Graph creation, node attributes, neighbor traversal |
| 🐼 **Pandas** | Per-step stat collection and summary metrics |
| 📊 **Matplotlib** | All four output visualizations |

---

## 📌 Key Findings

- 🛡️ **Defense works** — Even with only 20% IDS coverage, the combination of detection, quarantine, and patching significantly limits the attack spread compared to an unprotected network.
- 🎯 **Hub nodes are highest risk** — Starting the infection at high-degree nodes causes rapid early spread because they connect to many machines at once.
- ⚡ **Quarantine beats patching** — Removing an active spreader immediately breaks the infection chain faster than gradually hardening healthy nodes.
- 🌐 **Topology matters** — The Barabasi-Albert structure means a few central nodes drive most of the early propagation, making them the most critical to protect.

---

## 📚 Course

Simulation and Modelling — Mini Project
