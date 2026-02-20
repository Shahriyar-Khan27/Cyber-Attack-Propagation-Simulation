# ============================================================
# CONFIGURATION - Cyber Attack Propagation Simulation
# All tunable simulation parameters in one place
# ============================================================

# Network parameters
NUM_NODES = 50              # Number of computers in the network
EDGE_PARAM = 3              # Edges per new node in Barabasi-Albert model

# Simulation parameters
NUM_STEPS = 30              # Number of discrete time steps
BASE_INFECTION_RATE = 0.3   # Base probability of infection per contact
NUM_INITIAL_INFECTED = 2    # Number of "patient zero" nodes

# Defense parameters
IDS_PROBABILITY = 0.2       # Fraction of nodes with Intrusion Detection System
IDS_DETECTION_PROB = 0.6    # Probability that IDS detects an infection
PATCH_PROBABILITY = 0.05    # Probability of a node getting patched per step
SECURITY_BOOST = 0.2        # Security level increase when patched

# Reproducibility
SEED = 42

# Output
OUTPUT_DIR = "outputs"
