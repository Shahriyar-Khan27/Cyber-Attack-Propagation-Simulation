# ============================================================
# NETWORK MODULE - Network Creation & Node Initialization
# ============================================================

import networkx as nx
import numpy as np


def create_network(num_nodes, edge_param, seed):
    """
    Create a Barabasi-Albert scale-free network.

    This produces a realistic hub-and-spoke topology where a few nodes
    (servers/routers) have many connections while most nodes (endpoints)
    have few — similar to real enterprise networks.
    """
    G = nx.barabasi_albert_graph(num_nodes, edge_param, seed=seed)
    return G


def initialize_node_properties(G, ids_probability, seed):
    """
    Assign random security properties to each node in the network.

    Each node gets:
    - security_level: Random float in [0.1, 0.9] (how well-protected the machine is)
    - is_infected: Whether the node is currently compromised
    - is_quarantined: Whether the node has been isolated from the network
    - has_ids: Whether an Intrusion Detection System is installed
    - time_infected: The time step when infection occurred (-1 = never)
    """
    np.random.seed(seed)

    for node in G.nodes():
        G.nodes[node]['security_level'] = np.random.uniform(0.1, 0.9)
        G.nodes[node]['is_infected'] = False
        G.nodes[node]['is_quarantined'] = False
        G.nodes[node]['has_ids'] = np.random.random() < ids_probability
        G.nodes[node]['time_infected'] = -1

    return G
