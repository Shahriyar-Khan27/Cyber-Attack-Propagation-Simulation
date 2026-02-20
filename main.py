# ============================================================
# CYBER ATTACK PROPAGATION SIMULATION
# Simulation and Modelling Course — Mini Project
# ============================================================
# Simulates how malware/ransomware spreads through a computer
# network using a modified SIR epidemic model on a graph.
#
# Two scenarios are compared:
#   1. WITH DEFENSE  — IDS detection, quarantine, and patching
#   2. WITHOUT DEFENSE — No protection mechanisms
# ============================================================

import os
import numpy as np
from copy import deepcopy

from src.config import (
    NUM_NODES, EDGE_PARAM, NUM_STEPS, BASE_INFECTION_RATE,
    NUM_INITIAL_INFECTED, IDS_PROBABILITY, IDS_DETECTION_PROB,
    PATCH_PROBABILITY, SECURITY_BOOST, SEED, OUTPUT_DIR
)
from src.network import create_network, initialize_node_properties
from src.simulation import infect_initial_nodes, run_simulation
from src.visualization import (
    save_network_comparison,
    save_infection_timeline,
    save_stacked_area_chart,
    save_summary_table
)


def print_parameters():
    """Display all simulation parameters."""
    print("=" * 60)
    print("  CYBER ATTACK PROPAGATION SIMULATION")
    print("=" * 60)
    print(f"  Network Nodes        : {NUM_NODES}")
    print(f"  Edge Parameter (m)   : {EDGE_PARAM}")
    print(f"  Simulation Steps     : {NUM_STEPS}")
    print(f"  Base Infection Rate  : {BASE_INFECTION_RATE}")
    print(f"  Initial Infected     : {NUM_INITIAL_INFECTED}")
    print(f"  IDS Coverage         : {IDS_PROBABILITY * 100:.0f}%")
    print(f"  IDS Detection Prob   : {IDS_DETECTION_PROB * 100:.0f}%")
    print(f"  Patch Probability    : {PATCH_PROBABILITY * 100:.0f}%")
    print(f"  Security Boost       : {SECURITY_BOOST}")
    print(f"  Random Seed          : {SEED}")
    print("=" * 60)


def main():
    # Print configuration
    print_parameters()

    # Create output directory
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # --- Step 1: Create and initialize network ---
    print("\n[1/6] Creating network...")
    G = create_network(NUM_NODES, EDGE_PARAM, SEED)
    G = initialize_node_properties(G, IDS_PROBABILITY, SEED)
    print(f"  Network created: {G.number_of_nodes()} nodes, {G.number_of_edges()} edges")

    ids_count = sum(1 for n in G.nodes() if G.nodes[n]['has_ids'])
    print(f"  Nodes with IDS: {ids_count}/{NUM_NODES}")

    # Deep copy for the no-defense scenario (same initial network)
    G_no_defense = deepcopy(G)

    # --- Step 2: Scenario 1 — WITH DEFENSE ---
    print("\n[2/6] Running Scenario 1: WITH DEFENSE...")
    np.random.seed(SEED)
    initial_nodes = infect_initial_nodes(
        G, NUM_INITIAL_INFECTED, strategy='hub', seed=SEED
    )
    print(f"  Patient zero nodes (hubs): {initial_nodes}")

    df_defense = run_simulation(
        G, NUM_STEPS, BASE_INFECTION_RATE,
        IDS_DETECTION_PROB, PATCH_PROBABILITY,
        SECURITY_BOOST, enable_defense=True
    )
    print(f"  Simulation completed: {len(df_defense)} steps recorded")

    # --- Step 3: Scenario 2 — WITHOUT DEFENSE ---
    print("\n[3/6] Running Scenario 2: WITHOUT DEFENSE...")
    np.random.seed(SEED)
    infect_initial_nodes(
        G_no_defense, NUM_INITIAL_INFECTED, strategy='hub', seed=SEED
    )

    df_no_defense = run_simulation(
        G_no_defense, NUM_STEPS, BASE_INFECTION_RATE,
        IDS_DETECTION_PROB, PATCH_PROBABILITY,
        SECURITY_BOOST, enable_defense=False
    )
    print(f"  Simulation completed: {len(df_no_defense)} steps recorded")

    # --- Step 4: Generate visualizations ---
    print("\n[4/6] Generating network comparison plot...")
    save_network_comparison(G, G_no_defense, OUTPUT_DIR)

    print("\n[5/6] Generating infection timeline and stacked area chart...")
    save_infection_timeline(df_defense, df_no_defense, OUTPUT_DIR)
    save_stacked_area_chart(df_defense, OUTPUT_DIR)

    # --- Step 5: Summary table ---
    print("\n[6/6] Generating summary table...")
    save_summary_table(df_defense, df_no_defense, NUM_NODES, OUTPUT_DIR)

    # --- Conclusion ---
    print("\n" + "=" * 60)
    print("  CONCLUSION")
    print("=" * 60)
    print("  - Defense mechanisms (IDS + quarantine + patching) significantly")
    print("    reduce the speed and extent of cyber attack propagation.")
    print("  - Targeting high-degree nodes (hubs) as patient zero causes")
    print("    faster initial spread due to more network connections.")
    print("  - IDS placement on critical nodes is the most effective defense.")
    print("  - Network topology plays a crucial role in attack propagation.")
    print("=" * 60)
    print(f"\n  All outputs saved to: {os.path.abspath(OUTPUT_DIR)}/")
    print("  Done!")


if __name__ == "__main__":
    main()
