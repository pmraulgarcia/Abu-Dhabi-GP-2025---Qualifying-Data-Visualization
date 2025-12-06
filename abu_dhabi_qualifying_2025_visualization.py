"""
Abu Dhabi GP 2025 - Qualifying Data Visualization
Round 24 - Championship Finale
Author: RaulGarciaMx
Date: December 6, 2025

This script generates comprehensive visualizations for the qualifying session
of the 2025 Abu Dhabi Grand Prix, the championship-deciding round.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
from matplotlib.gridspec import GridSpec
import seaborn as sns

# Set style for professional F1-style visualizations
plt.style.use('dark_background')
sns.set_palette("husl")

# Official F1 2025 Team Colors
TEAM_COLORS = {
    'Red Bull Racing': '#3671C6',
    'McLaren': '#FF8000',
    'Ferrari': '#E8002D',
    'Mercedes': '#27F4D2',
    'Aston Martin': '#229971',
    'Alpine': '#FF87BC',
    'Williams': '#64C4FF',
    'Racing Bulls': '#6692FF',
    'Kick Sauber': '#52E252',
    'Haas F1 Team': '#B6BABD'
}

# Qualifying Results Data (Official F1 2025 Abu Dhabi GP)
qualifying_data = {
    'Position': list(range(1, 21)),
    'Driver': [
        'Max Verstappen', 'Lando Norris', 'Oscar Piastri', 'George Russell',
        'Charles Leclerc', 'Fernando Alonso', 'Gabriel Bortoleto', 'Esteban Ocon',
        'Isack Hadjar', 'Yuki Tsunoda', 'Oliver Bearman', 'Carlos Sainz',
        'Liam Lawson', 'Kimi Antonelli', 'Lance Stroll', 'Lewis Hamilton',
        'Alex Albon', 'Nico Hulkenberg', 'Pierre Gasly', 'Franco Colapinto'
    ],
    'Team': [
        'Red Bull Racing', 'McLaren', 'McLaren', 'Mercedes',
        'Ferrari', 'Aston Martin', 'Kick Sauber', 'Haas F1 Team',
        'Racing Bulls', 'Red Bull Racing', 'Haas F1 Team', 'Williams',
        'Racing Bulls', 'Mercedes', 'Aston Martin', 'Ferrari',
        'Williams', 'Kick Sauber', 'Alpine', 'Alpine'
    ],
    'Q3_Time': [82.207, 82.408, 82.437, 82.645, 82.730, 82.902, 82.904, 82.913, 83.072, None,
                None, None, None, None, None, None, None, None, None, None],
    'Q2_Time': [82.877, 82.804, 82.970, 82.730, 83.035, 82.951, 83.129, 83.104, 83.410, 83.180,
                83.198, 83.242, 83.247, 83.253, 83.270, None, None, None, None, None],
    'Q1_Time': [82.877, 83.165, 82.605, 82.730, 83.311, 83.149, 83.296, 83.304, 83.453, 83.453,
                83.214, 83.367, 83.385, 82.813, 83.449, 84.068, 83.629, 83.714, 83.805, 84.120],
    'Gap_to_Pole': [0.000, 0.201, 0.230, 0.438, 0.523, 0.695, 0.697, 0.706, 0.865, None,
                     None, None, None, None, None, None, None, None, None, None],
    'Session_Out': ['Q3', 'Q3', 'Q3', 'Q3', 'Q3', 'Q3', 'Q3', 'Q3', 'Q3', 'Q3',
                     'Q2', 'Q2', 'Q2', 'Q2', 'Q2', 'Q1', 'Q1', 'Q1', 'Q1', 'Q1']
}

# Championship standings before the race
championship_data = {
    'Driver': ['Lando Norris', 'Max Verstappen', 'Oscar Piastri'],
    'Points': [394, 382, 378],
    'Gap_to_Leader': [0, 12, 16],
    'Quali_Position': [2, 1, 3]
}


def create_comprehensive_visualization():
    """
    Creates a comprehensive multi-panel visualization of the qualifying session.
    """
    fig = plt.figure(figsize=(20, 12))
    gs = GridSpec(3, 3, figure=fig, hspace=0.3, wspace=0.3)
    
    # Main title
    fig.suptitle('2025 ABU DHABI GRAND PRIX - QUALIFYING ANALYSIS\nRound 24 | Championship Finale | Yas Marina Circuit',
                 fontsize=22, fontweight='bold', y=0.98)
    
    # 1. Top 10 Qualifying Times Bar Chart
    ax1 = fig.add_subplot(gs[0, :2])
    create_qualifying_times_chart(ax1)
    
    # 2. Championship Contenders Focus
    ax2 = fig.add_subplot(gs[0, 2])
    create_championship_focus(ax2)
    
    # 3. Session Progression (Q1, Q2, Q3)
    ax3 = fig.add_subplot(gs[1, :])
    create_session_progression(ax3)
    
    # 4. Gap Analysis
    ax4 = fig.add_subplot(gs[2, :2])
    create_gap_analysis(ax4)
    
    # 5. Team Performance Summary
    ax5 = fig.add_subplot(gs[2, 2])
    create_team_summary(ax5)
    
    plt.savefig('outputs/abu_dhabi_2025_qualifying_analysis.png',
                dpi=300, bbox_inches='tight', facecolor='#0d1117')
    print("✓ Comprehensive visualization saved successfully!")
    
    return fig


def create_qualifying_times_chart(ax):
    """Top 10 qualifying times comparison."""
    top_10_drivers = qualifying_data['Driver'][:10]
    top_10_times = qualifying_data['Q3_Time'][:10]
    top_10_teams = qualifying_data['Team'][:10]
    top_10_gaps = qualifying_data['Gap_to_Pole'][:10]
    
    # Filter out None values for visualization
    valid_indices = [i for i, t in enumerate(top_10_times) if t is not None]
    plot_drivers = [top_10_drivers[i] for i in valid_indices]
    plot_times = [top_10_times[i] for i in valid_indices]
    plot_teams = [top_10_teams[i] for i in valid_indices]
    plot_gaps = [top_10_gaps[i] for i in valid_indices]
    
    # Create colors list
    colors = [TEAM_COLORS[team] for team in plot_teams]
    
    # Create bars
    bars = ax.barh(range(len(plot_times)), plot_times, color=colors, alpha=0.8, edgecolor='white', linewidth=1.5)
    
    # Customize
    ax.set_yticks(range(len(plot_times)))
    ax.set_yticklabels([f"P{i+1}  {driver}" for i, driver in enumerate(plot_drivers)], fontsize=11)
    ax.invert_yaxis()
    ax.set_xlabel('Lap Time (seconds)', fontsize=12, fontweight='bold')
    ax.set_title('Q3 FINAL TIMES - TOP 10', fontsize=14, fontweight='bold', pad=10)
    ax.grid(axis='x', alpha=0.3, linestyle='--')
    
    # Add time labels on bars with gap to pole
    for i, (bar, time, gap) in enumerate(zip(bars, plot_times, plot_gaps)):
        if time is not None:
            if gap == 0:
                label = f"1:22.207 (POLE)"
            else:
                label = f"1:{time-60:.3f} (+{gap:.3f})"
            ax.text(time - 0.15, bar.get_y() + bar.get_height()/2, label,
                   ha='right', va='center', fontsize=10, fontweight='bold', color='white')
    
    # Highlight pole position
    bars[0].set_edgecolor('gold')
    bars[0].set_linewidth(3)
    

def create_championship_focus(ax):
    """Championship contenders qualifying comparison."""
    drivers = championship_data['Driver']
    positions = championship_data['Quali_Position']
    points = championship_data['Points']
    
    # Create a visual representation
    colors_map = {'Lando Norris': TEAM_COLORS['McLaren'], 
                  'Max Verstappen': TEAM_COLORS['Red Bull Racing'],
                  'Oscar Piastri': TEAM_COLORS['McLaren']}
    
    colors = [colors_map[d] for d in drivers]
    
    y_pos = np.arange(len(drivers))
    
    ax.barh(y_pos, positions, color=colors, alpha=0.7, edgecolor='white', linewidth=2)
    ax.set_yticks(y_pos)
    ax.set_yticklabels([f"{d}\n{p} pts" for d, p in zip(drivers, points)], fontsize=10)
    ax.invert_yaxis()
    ax.invert_xaxis()
    ax.set_xlabel('Grid Position', fontsize=10, fontweight='bold')
    ax.set_title('CHAMPIONSHIP\nCONTENDERS', fontsize=12, fontweight='bold')
    ax.set_xticks([1, 2, 3])
    ax.set_xticklabels(['P1', 'P2', 'P3'])
    ax.grid(axis='x', alpha=0.3)
    
    # Add qualifying position labels
    for i, (pos, driver) in enumerate(zip(positions, drivers)):
        ax.text(pos - 0.1, i, f'P{pos}', ha='right', va='center', 
               fontsize=11, fontweight='bold', color='white')


def create_session_progression(ax):
    """Show progression through Q1, Q2, Q3."""
    # Prepare data for session progression
    sessions = ['Q1', 'Q2', 'Q3']
    
    # Top 15 drivers for clearer visualization
    drivers = qualifying_data['Driver'][:15]
    q1_times = qualifying_data['Q1_Time'][:15]
    q2_times = qualifying_data['Q2_Time'][:15]
    q3_times = qualifying_data['Q3_Time'][:15]
    teams = qualifying_data['Team'][:15]
    
    x_pos = np.arange(len(drivers))
    width = 0.25
    
    # Convert None to NaN for plotting
    q1_times = [t if t is not None else np.nan for t in q1_times]
    q2_times = [t if t is not None else np.nan for t in q2_times]
    q3_times = [t if t is not None else np.nan for t in q3_times]
    
    # Plot bars for each session
    ax.bar(x_pos - width, q1_times, width, label='Q1', alpha=0.6, color='#FF6B6B')
    ax.bar(x_pos, q2_times, width, label='Q2', alpha=0.6, color='#4ECDC4')
    ax.bar(x_pos + width, q3_times, width, label='Q3', alpha=0.6, color='#95E1D3')
    
    ax.set_ylabel('Lap Time (seconds)', fontsize=12, fontweight='bold')
    ax.set_title('SESSION PROGRESSION - Q1 → Q2 → Q3', fontsize=14, fontweight='bold', pad=10)
    ax.set_xticks(x_pos)
    ax.set_xticklabels([d.split()[-1] for d in drivers], rotation=45, ha='right', fontsize=9)
    ax.legend(loc='upper right', fontsize=10)
    ax.grid(axis='y', alpha=0.3, linestyle='--')
    
    # Add horizontal line at pole time
    ax.axhline(y=82.207, color='gold', linestyle='--', linewidth=2, alpha=0.7, label='Pole Time')


def create_gap_analysis(ax):
    """Gap to pole position analysis."""
    top_10_drivers = qualifying_data['Driver'][:10]
    top_10_gaps = qualifying_data['Gap_to_Pole'][:10]
    top_10_teams = qualifying_data['Team'][:10]
    
    # Filter out None values
    valid_indices = [i for i, g in enumerate(top_10_gaps) if g is not None]
    plot_drivers = [top_10_drivers[i] for i in valid_indices]
    plot_gaps = [top_10_gaps[i] for i in valid_indices]
    plot_teams = [top_10_teams[i] for i in valid_indices]
    
    colors = [TEAM_COLORS[team] for team in plot_teams]
    
    # Create scatter plot with connecting lines
    y_pos = range(len(plot_drivers))
    ax.scatter(plot_gaps, y_pos, s=200, c=colors, alpha=0.8, edgecolors='white', linewidth=2, zorder=3)
    
    # Connect with lines
    ax.plot(plot_gaps, y_pos, color='gray', alpha=0.5, linewidth=1.5, linestyle='--', zorder=1)
    
    ax.set_yticks(y_pos)
    ax.set_yticklabels([f"P{i+1} {driver}" for i, driver in enumerate(plot_drivers)], fontsize=11)
    ax.invert_yaxis()
    ax.set_xlabel('Gap to Pole Position (seconds)', fontsize=12, fontweight='bold')
    ax.set_title('GAP TO POLE - TOP 10', fontsize=14, fontweight='bold', pad=10)
    ax.grid(axis='x', alpha=0.3, linestyle='--')
    
    # Add gap labels
    for gap, y in zip(plot_gaps, y_pos):
        if gap == 0:
            label = "POLE"
        else:
            label = f"+{gap:.3f}s"
        ax.text(gap + 0.03, y, label, va='center', fontsize=9, fontweight='bold')
    
    # Add vertical line at pole
    ax.axvline(x=0, color='gold', linestyle='-', linewidth=2, alpha=0.7)


def create_team_summary(ax):
    """Team performance summary."""
    # Calculate average position per team
    team_positions = {}
    for team, pos in zip(qualifying_data['Team'], qualifying_data['Position']):
        if team not in team_positions:
            team_positions[team] = []
        team_positions[team].append(pos)
    
    team_avg = {team: np.mean(positions) for team, positions in team_positions.items()}
    sorted_teams = sorted(team_avg.items(), key=lambda x: x[1])
    
    teams = [t[0] for t in sorted_teams]
    avg_pos = [t[1] for t in sorted_teams]
    colors = [TEAM_COLORS[t] for t in teams]
    
    y_pos = np.arange(len(teams))
    ax.barh(y_pos, avg_pos, color=colors, alpha=0.7, edgecolor='white', linewidth=1.5)
    ax.set_yticks(y_pos)
    ax.set_yticklabels(teams, fontsize=9)
    ax.invert_yaxis()
    ax.invert_xaxis()
    ax.set_xlabel('Avg Grid Position', fontsize=10, fontweight='bold')
    ax.set_title('TEAM PERFORMANCE', fontsize=12, fontweight='bold')
    ax.grid(axis='x', alpha=0.3)
    
    # Add value labels
    for i, (avg, team) in enumerate(zip(avg_pos, teams)):
        ax.text(avg - 0.5, i, f'{avg:.1f}', ha='right', va='center', 
               fontsize=9, fontweight='bold', color='white')


def create_individual_charts():
    """
    Creates individual charts for detailed analysis.
    """
    print("\nGenerating individual analysis charts...")
    
    # 1. Championship Battle Chart
    fig1, ax1 = plt.subplots(figsize=(12, 8), facecolor='#0d1117')
    ax1.set_facecolor('#0d1117')
    
    drivers = championship_data['Driver']
    points = championship_data['Points']
    quali_pos = championship_data['Quali_Position']
    
    colors_map = {
        'Lando Norris': TEAM_COLORS['McLaren'],
        'Max Verstappen': TEAM_COLORS['Red Bull Racing'],
        'Oscar Piastri': TEAM_COLORS['McLaren']
    }
    
    x = np.arange(len(drivers))
    width = 0.35
    
    bars1 = ax1.bar(x - width/2, points, width, label='Championship Points', 
                    color=[colors_map[d] for d in drivers], alpha=0.8, edgecolor='white', linewidth=2)
    
    ax2 = ax1.twinx()
    bars2 = ax2.bar(x + width/2, quali_pos, width, label='Qualifying Position',
                    color=[colors_map[d] for d in drivers], alpha=0.5, edgecolor='yellow', linewidth=2)
    
    ax1.set_xlabel('Driver', fontsize=14, fontweight='bold')
    ax1.set_ylabel('Championship Points', fontsize=14, fontweight='bold', color='white')
    ax2.set_ylabel('Grid Position', fontsize=14, fontweight='bold', color='yellow')
    ax1.set_title('CHAMPIONSHIP BATTLE - POINTS vs QUALIFYING POSITION\nAbu Dhabi GP 2025 - Title Showdown',
                  fontsize=16, fontweight='bold', pad=20)
    ax1.set_xticks(x)
    ax1.set_xticklabels(drivers, fontsize=12, fontweight='bold')
    ax2.invert_yaxis()
    
    # Add value labels
    for bar in bars1:
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(height)}', ha='center', va='bottom', fontsize=12, fontweight='bold', color='white')
    
    for bar in bars2:
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height,
                f'P{int(height)}', ha='center', va='top', fontsize=12, fontweight='bold', color='yellow')
    
    ax1.legend(loc='upper left', fontsize=11)
    ax2.legend(loc='upper right', fontsize=11)
    ax1.grid(axis='y', alpha=0.3, linestyle='--')
    
    plt.tight_layout()
    plt.savefig('outputs/championship_battle_chart.png',
                dpi=300, bbox_inches='tight', facecolor='#0d1117')
    print("✓ Championship battle chart saved!")
    
    # 2. Full Grid Chart
    fig2, ax = plt.subplots(figsize=(14, 10), facecolor='#0d1117')
    ax.set_facecolor('#0d1117')
    
    positions = qualifying_data['Position']
    drivers_full = qualifying_data['Driver']
    teams_full = qualifying_data['Team']
    
    colors_full = [TEAM_COLORS[team] for team in teams_full]
    
    bars = ax.barh(range(20), positions, color=colors_full, alpha=0.7, edgecolor='white', linewidth=1.5)
    
    # Highlight championship contenders
    for i, driver in enumerate(drivers_full):
        if driver in ['Max Verstappen', 'Lando Norris', 'Oscar Piastri']:
            bars[i].set_edgecolor('gold')
            bars[i].set_linewidth(3)
    
    ax.set_yticks(range(20))
    ax.set_yticklabels([f"P{pos:2d}  {driver}" for pos, driver in zip(positions, drivers_full)], 
                       fontsize=11, fontweight='bold')
    ax.invert_yaxis()
    ax.invert_xaxis()
    ax.set_xlabel('Grid Position', fontsize=14, fontweight='bold')
    ax.set_title('COMPLETE STARTING GRID - 2025 ABU DHABI GP\nChampionship Finale | Round 24',
                 fontsize=16, fontweight='bold', pad=20)
    ax.set_xticks(range(1, 21))
    ax.grid(axis='x', alpha=0.3, linestyle='--')
    
    # Add session out indicators
    for i, (session, driver) in enumerate(zip(qualifying_data['Session_Out'], drivers_full)):
        color_map = {'Q1': '#FF6B6B', 'Q2': '#4ECDC4', 'Q3': '#95E1D3'}
        ax.text(20.5, i, session, ha='left', va='center', 
               fontsize=9, fontweight='bold', 
               bbox=dict(boxstyle='round,pad=0.3', facecolor=color_map[session], alpha=0.7))
    
    plt.tight_layout()
    plt.savefig('outputs/complete_starting_grid.png',
                dpi=300, bbox_inches='tight', facecolor='#0d1117')
    print("✓ Complete starting grid chart saved!")


def main():
    """
    Main execution function.
    """
    print("=" * 70)
    print("ABU DHABI GP 2025 - QUALIFYING DATA VISUALIZATION")
    print("Round 24 | Championship Finale | Yas Marina Circuit")
    print("=" * 70)
    print("\nGenerating visualizations...")
    
    # Create comprehensive visualization
    create_comprehensive_visualization()
    
    # Create individual charts
    create_individual_charts()
    
    print("\n" + "=" * 70)
    print("✓ ALL VISUALIZATIONS GENERATED SUCCESSFULLY!")
    print("=" * 70)
    print("\nOutput files:")
    print("1. abu_dhabi_2025_qualifying_analysis.png - Comprehensive multi-panel analysis")
    print("2. championship_battle_chart.png - Championship contenders comparison")
    print("3. complete_starting_grid.png - Full 20-driver starting grid")
    print("\nLocation: outputs/")
    print("=" * 70)


if __name__ == "__main__":
    main()
