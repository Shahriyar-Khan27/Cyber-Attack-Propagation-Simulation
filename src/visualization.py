# ============================================================
# VISUALIZATION MODULE - All Plotting & Graph Drawing Functions
# ============================================================

import os
import networkx as nx
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import pandas as pd


# Consistent color scheme
COLORS = {
    'susceptible': '#2ecc71',   # Green
    'infected': '#e74c3c',      # Red
    'quarantined': '#95a5a6',   # Gray
    'ids_border': '#3498db',    # Blue
}


def _get_node_colors(G):
    """Assign colors to nodes based on their current state."""
    colors = []
    for node in G.nodes():
        n_data = G.nodes[node]
        if n_data['is_quarantined']:
            colors.append(COLORS['quarantined'])
        elif n_data['is_infected']:
            colors.append(COLORS['infected'])
        else:
            colors.append(COLORS['susceptible'])
    return colors


def _get_node_edge_colors(G):
    """Blue border for nodes with IDS, otherwise match node color."""
    edge_colors = []
    node_colors = _get_node_colors(G)
    for i, node in enumerate(G.nodes()):
        if G.nodes[node]['has_ids']:
            edge_colors.append(COLORS['ids_border'])
        else:
            edge_colors.append(node_colors[i])
    return edge_colors


def _get_node_sizes(G, base_size=300):
    """Node size proportional to degree (more connections = bigger node)."""
    degrees = dict(G.degree())
    max_deg = max(degrees.values()) if degrees else 1
    sizes = [base_size + (degrees[n] / max_deg) * 500 for n in G.nodes()]
    return sizes


def save_network_comparison(G_defense, G_no_defense, output_dir):
    """
    Draw side-by-side network graphs showing final state:
    Left = With Defense, Right = Without Defense.
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))

    # Use same layout for both graphs (based on defense graph structure)
    pos = nx.spring_layout(G_defense, seed=42)

    # --- With Defense ---
    nx.draw_networkx(
        G_defense, pos, ax=ax1,
        node_color=_get_node_colors(G_defense),
        edgecolors=_get_node_edge_colors(G_defense),
        node_size=_get_node_sizes(G_defense),
        edge_color='#cccccc', alpha=0.9,
        with_labels=True, font_size=7, font_color='white', font_weight='bold',
        linewidths=2
    )
    ax1.set_title('With Defense (IDS + Quarantine + Patching)', fontsize=13, fontweight='bold')

    # --- Without Defense ---
    nx.draw_networkx(
        G_no_defense, pos, ax=ax2,
        node_color=_get_node_colors(G_no_defense),
        edgecolors=_get_node_edge_colors(G_no_defense),
        node_size=_get_node_sizes(G_no_defense),
        edge_color='#cccccc', alpha=0.9,
        with_labels=True, font_size=7, font_color='white', font_weight='bold',
        linewidths=2
    )
    ax2.set_title('Without Defense (No Protection)', fontsize=13, fontweight='bold')

    # Legend
    legend_patches = [
        mpatches.Patch(color=COLORS['susceptible'], label='Susceptible (Safe)'),
        mpatches.Patch(color=COLORS['infected'], label='Infected (Compromised)'),
        mpatches.Patch(color=COLORS['quarantined'], label='Quarantined (Isolated)'),
        mpatches.Patch(color=COLORS['ids_border'], label='Has IDS (Blue Border)'),
    ]
    fig.legend(handles=legend_patches, loc='lower center', ncol=4, fontsize=11,
               frameon=True, fancybox=True, shadow=True)

    fig.suptitle('Cyber Attack Propagation — Network Final State Comparison',
                 fontsize=15, fontweight='bold', y=0.98)
    plt.tight_layout(rect=[0, 0.06, 1, 0.95])

    filepath = os.path.join(output_dir, 'network_comparison.png')
    fig.savefig(filepath, dpi=150, bbox_inches='tight')
    plt.close(fig)
    print(f"  Saved: {filepath}")


def save_infection_timeline(df_defense, df_no_defense, output_dir):
    """
    Line plots comparing infection progression:
    Subplot 1: Total infected over time
    Subplot 2: New infections per step
    """
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8), sharex=True)

    # Subplot 1: Total infected
    ax1.plot(df_defense['step'], df_defense['total_infected'],
             'o-', color=COLORS['infected'], label='With Defense', linewidth=2, markersize=4)
    ax1.plot(df_no_defense['step'], df_no_defense['total_infected'],
             's--', color='#c0392b', label='Without Defense', linewidth=2, markersize=4)
    ax1.set_ylabel('Total Infected Nodes', fontsize=12)
    ax1.set_title('Total Infection Count Over Time', fontsize=13, fontweight='bold')
    ax1.legend(fontsize=11)
    ax1.grid(True, alpha=0.3)
    ax1.fill_between(df_defense['step'], df_defense['total_infected'], alpha=0.1, color=COLORS['infected'])
    ax1.fill_between(df_no_defense['step'], df_no_defense['total_infected'], alpha=0.1, color='#c0392b')

    # Subplot 2: New infections per step
    ax2.bar(df_defense['step'] - 0.2, df_defense['new_infections'],
            width=0.4, color=COLORS['infected'], label='With Defense', alpha=0.8)
    ax2.bar(df_no_defense['step'] + 0.2, df_no_defense['new_infections'],
            width=0.4, color='#c0392b', label='Without Defense', alpha=0.8)
    ax2.set_xlabel('Time Step', fontsize=12)
    ax2.set_ylabel('New Infections', fontsize=12)
    ax2.set_title('New Infections Per Time Step', fontsize=13, fontweight='bold')
    ax2.legend(fontsize=11)
    ax2.grid(True, alpha=0.3)

    fig.suptitle('Cyber Attack Propagation — Infection Timeline',
                 fontsize=15, fontweight='bold')
    plt.tight_layout()

    filepath = os.path.join(output_dir, 'infection_timeline.png')
    fig.savefig(filepath, dpi=150, bbox_inches='tight')
    plt.close(fig)
    print(f"  Saved: {filepath}")


def save_stacked_area_chart(df, output_dir):
    """
    Stacked area chart showing Susceptible / Active Infected / Quarantined
    proportions over time — the classic epidemic curve.
    """
    fig, ax = plt.subplots(figsize=(12, 6))

    steps = df['step']
    susceptible = df['susceptible']
    active_infected = df['active_infected']
    quarantined = df['total_quarantined']

    ax.stackplot(
        steps, susceptible, active_infected, quarantined,
        labels=['Susceptible (Safe)', 'Active Infected', 'Quarantined (Isolated)'],
        colors=[COLORS['susceptible'], COLORS['infected'], COLORS['quarantined']],
        alpha=0.85
    )

    ax.set_xlabel('Time Step', fontsize=12)
    ax.set_ylabel('Number of Nodes', fontsize=12)
    ax.set_title('Cyber Attack Propagation — Network Status Over Time (With Defense)',
                 fontsize=14, fontweight='bold')
    ax.legend(loc='center right', fontsize=11)
    ax.grid(True, alpha=0.3)
    ax.set_xlim(steps.min(), steps.max())

    plt.tight_layout()

    filepath = os.path.join(output_dir, 'stacked_area_chart.png')
    fig.savefig(filepath, dpi=150, bbox_inches='tight')
    plt.close(fig)
    print(f"  Saved: {filepath}")


def save_summary_table(df_defense, df_no_defense, num_nodes, output_dir):
    """
    Create and save a comparison summary table as both console output and image.
    """
    def compute_metrics(df, label):
        peak_infected = df['total_infected'].max()
        peak_step = df.loc[df['total_infected'].idxmax(), 'step']
        total_ever_infected = df['total_infected'].iloc[-1]
        pct_compromised = f"{(total_ever_infected / num_nodes) * 100:.1f}%"
        final_active = df['active_infected'].iloc[-1]
        total_quarantined = df['total_quarantined'].iloc[-1]

        return {
            'Scenario': label,
            'Peak Infected': peak_infected,
            'Peak at Step': int(peak_step),
            'Total Ever Infected': total_ever_infected,
            '% Network Compromised': pct_compromised,
            'Final Active Infected': final_active,
            'Total Quarantined': total_quarantined
        }

    metrics_defense = compute_metrics(df_defense, 'With Defense')
    metrics_no_defense = compute_metrics(df_no_defense, 'Without Defense')

    summary_df = pd.DataFrame([metrics_defense, metrics_no_defense])
    summary_df = summary_df.set_index('Scenario')

    # Print to console
    print("\n" + "=" * 70)
    print("SIMULATION RESULTS — SUMMARY COMPARISON")
    print("=" * 70)
    print(summary_df.to_string())
    print("=" * 70)

    # Save as image
    fig, ax = plt.subplots(figsize=(14, 3))
    ax.axis('off')
    ax.set_title('Cyber Attack Simulation — Summary Comparison',
                 fontsize=14, fontweight='bold', pad=20)

    table = ax.table(
        cellText=summary_df.values,
        colLabels=summary_df.columns,
        rowLabels=summary_df.index,
        cellLoc='center',
        loc='center'
    )
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.auto_set_column_width(col=list(range(len(summary_df.columns))))
    table.scale(1.2, 1.8)

    # Style header row
    for (row, col), cell in table.get_celld().items():
        if row == 0:
            cell.set_facecolor('#2c3e50')
            cell.set_text_props(color='white', fontweight='bold')
        elif col == -1:
            cell.set_facecolor('#34495e')
            cell.set_text_props(color='white', fontweight='bold')

    plt.tight_layout()

    filepath = os.path.join(output_dir, 'summary_table.png')
    fig.savefig(filepath, dpi=150, bbox_inches='tight')
    plt.close(fig)
    print(f"  Saved: {filepath}")

    return summary_df
