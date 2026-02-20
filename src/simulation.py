# ============================================================
# SIMULATION MODULE - Core Simulation Engine
# Handles infection spread, detection, patching, and the main loop
# ============================================================

import numpy as np
import pandas as pd


def infect_initial_nodes(G, num_initial, strategy='hub', seed=42):
    """
    Select and infect the initial 'patient zero' nodes.

    Strategies:
    - 'hub': Infect the highest-degree (most connected) nodes — worst case scenario
    - 'random': Infect randomly chosen nodes
    """
    np.random.seed(seed + 100)  # Offset seed to avoid correlation with node properties

    if strategy == 'hub':
        # Sort nodes by degree (number of connections) in descending order
        nodes_by_degree = sorted(G.degree(), key=lambda x: x[1], reverse=True)
        initial_nodes = [node for node, degree in nodes_by_degree[:num_initial]]
    else:
        all_nodes = list(G.nodes())
        initial_nodes = list(np.random.choice(all_nodes, size=num_initial, replace=False))

    for node in initial_nodes:
        G.nodes[node]['is_infected'] = True
        G.nodes[node]['time_infected'] = 0

    return initial_nodes


def attempt_infection_spread(G, base_infection_rate, current_step):
    """
    Each infected, non-quarantined node attempts to infect its neighbors.

    Infection probability = base_infection_rate * (1 - neighbor's security_level)
    A node with higher security is harder to infect.
    """
    newly_infected = []

    # Get list of currently active infected nodes (not quarantined)
    active_infected = [
        n for n in G.nodes()
        if G.nodes[n]['is_infected'] and not G.nodes[n]['is_quarantined']
    ]

    for node in active_infected:
        for neighbor in G.neighbors(node):
            n_data = G.nodes[neighbor]

            # Skip if already infected or quarantined
            if n_data['is_infected'] or n_data['is_quarantined']:
                continue

            # Calculate infection probability
            prob = base_infection_rate * (1.0 - n_data['security_level'])

            # Roll the dice
            if np.random.random() < prob:
                n_data['is_infected'] = True
                n_data['time_infected'] = current_step
                newly_infected.append(neighbor)

    return newly_infected


def run_detection(G, ids_detection_prob):
    """
    Nodes with Intrusion Detection Systems (IDS) attempt to detect infections.
    Detected infections lead to quarantine (node isolation).
    """
    newly_quarantined = []

    for node in G.nodes():
        n_data = G.nodes[node]

        # Only check infected, non-quarantined nodes that have IDS
        if n_data['is_infected'] and not n_data['is_quarantined'] and n_data['has_ids']:
            if np.random.random() < ids_detection_prob:
                n_data['is_quarantined'] = True
                newly_quarantined.append(node)

    return newly_quarantined


def apply_patching(G, patch_probability, security_boost):
    """
    Uninfected nodes have a small chance of receiving a security patch,
    which increases their security_level (making them harder to infect).
    """
    patched_count = 0

    for node in G.nodes():
        n_data = G.nodes[node]

        # Only patch uninfected, non-quarantined nodes
        if not n_data['is_infected'] and not n_data['is_quarantined']:
            if np.random.random() < patch_probability:
                n_data['security_level'] = min(1.0, n_data['security_level'] + security_boost)
                patched_count += 1

    return patched_count


def collect_stats(G):
    """Count nodes in each state for the current time step."""
    total_infected = sum(1 for n in G.nodes() if G.nodes[n]['is_infected'])
    total_quarantined = sum(1 for n in G.nodes() if G.nodes[n]['is_quarantined'])
    active_infected = sum(
        1 for n in G.nodes()
        if G.nodes[n]['is_infected'] and not G.nodes[n]['is_quarantined']
    )
    susceptible = sum(
        1 for n in G.nodes()
        if not G.nodes[n]['is_infected'] and not G.nodes[n]['is_quarantined']
    )
    return total_infected, total_quarantined, active_infected, susceptible


def run_simulation(G, num_steps, base_infection_rate, ids_detection_prob,
                   patch_probability, security_boost, enable_defense=True):
    """
    Run the full cyber attack propagation simulation.

    Each time step:
    1. Infected nodes attempt to spread to neighbors
    2. IDS nodes attempt to detect and quarantine infections (if defense enabled)
    3. Uninfected nodes may receive security patches (if defense enabled)
    4. Statistics are recorded

    Returns a DataFrame with per-step statistics.
    """
    records = []

    # Record initial state (step 0)
    total_inf, total_quar, active_inf, susceptible = collect_stats(G)
    records.append({
        'step': 0,
        'total_infected': total_inf,
        'new_infections': total_inf,  # Initial infections
        'active_infected': active_inf,
        'total_quarantined': total_quar,
        'susceptible': susceptible
    })

    for step in range(1, num_steps + 1):
        # Phase 1: Infection spread
        newly_infected = attempt_infection_spread(G, base_infection_rate, step)

        # Phase 2: Detection & quarantine (if defense is enabled)
        if enable_defense:
            run_detection(G, ids_detection_prob)
            apply_patching(G, patch_probability, security_boost)

        # Collect statistics
        total_inf, total_quar, active_inf, susceptible = collect_stats(G)

        records.append({
            'step': step,
            'total_infected': total_inf,
            'new_infections': len(newly_infected),
            'active_infected': active_inf,
            'total_quarantined': total_quar,
            'susceptible': susceptible
        })

        # Early termination: no active infected nodes left
        if active_inf == 0:
            print(f"  Attack fully contained at step {step}!")
            break

    return pd.DataFrame(records)
