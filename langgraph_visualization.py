# LangGraph Customer Support Agent - Graph Visualization
# Interactive visualization of the 11-stage workflow with execution tracking

import matplotlib.pyplot as plt
import networkx as nx
from matplotlib.patches import FancyBboxPatch
import numpy as np
from langgraph_agent import LangGraphAgent
import asyncio
import json

class LangGraphVisualizer:
    """Visualize the LangGraph Customer Support Agent workflow"""
    
    def __init__(self):
        self.agent = LangGraphAgent()
        self.stage_colors = {
            'deterministic': '#4CAF50',  # Green
            'non_deterministic': '#FF9800',  # Orange  
            'human': '#2196F3'  # Blue
        }
        self.server_colors = {
            'COMMON': '#E8F5E8',  # Light green
            'ATLAS': '#E3F2FD'   # Light blue
        }
        
    def create_workflow_graph(self):
        """Create the workflow graph structure"""
        G = nx.DiGraph()
        
        # Add nodes for each stage
        for i, stage in enumerate(self.agent.stages):
            G.add_node(stage.stage_name, 
                      stage_number=stage.stage_number,
                      mode=stage.mode.value,
                      abilities=len(stage.abilities),
                      color=self.stage_colors[stage.mode.value])
        
        # Add edges between consecutive stages
        stage_names = [stage.stage_name for stage in self.agent.stages]
        for i in range(len(stage_names) - 1):
            G.add_edge(stage_names[i], stage_names[i + 1])
            
        return G
    
    def visualize_workflow_structure(self, figsize=(16, 12)):
        """Create comprehensive workflow visualization"""
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=figsize)
        fig.suptitle('LangGraph Customer Support Agent - Workflow Visualization', fontsize=16, fontweight='bold')
        
        # 1. Main workflow graph
        self._plot_main_workflow(ax1)
        
        # 2. Stage modes distribution
        self._plot_stage_modes(ax2)
        
        # 3. MCP server distribution
        self._plot_mcp_distribution(ax3)
        
        # 4. Abilities per stage
        self._plot_abilities_per_stage(ax4)
        
        plt.tight_layout()
        return fig
    
    def _plot_main_workflow(self, ax):
        """Plot the main 11-stage workflow"""
        G = self.create_workflow_graph()
        
        # Create circular layout for better visibility
        pos = nx.circular_layout(G, scale=2)
        
        # Draw nodes with different colors based on mode
        for node in G.nodes():
            stage_data = G.nodes[node]
            color = stage_data['color']
            
            nx.draw_networkx_nodes(G, pos, nodelist=[node], 
                                 node_color=color, node_size=2000, 
                                 alpha=0.8, ax=ax)
        
        # Draw edges
        nx.draw_networkx_edges(G, pos, edge_color='gray', 
                             arrows=True, arrowsize=20, 
                             arrowstyle='->', ax=ax)
        
        # Add labels
        labels = {node: f"{G.nodes[node]['stage_number']}\n{node}" for node in G.nodes()}
        nx.draw_networkx_labels(G, pos, labels, font_size=8, font_weight='bold', ax=ax)
        
        ax.set_title('11-Stage Workflow Graph', fontweight='bold')
        ax.axis('off')
        
        # Add legend
        legend_elements = [plt.Line2D([0], [0], marker='o', color='w', 
                                    markerfacecolor=color, markersize=10, label=mode.title())
                          for mode, color in self.stage_colors.items()]
        ax.legend(handles=legend_elements, loc='upper right')
    
    def _plot_stage_modes(self, ax):
        """Plot distribution of stage execution modes"""
        modes = [stage.mode.value for stage in self.agent.stages]
        mode_counts = {mode: modes.count(mode) for mode in set(modes)}
        
        colors = [self.stage_colors[mode] for mode in mode_counts.keys()]
        wedges, texts, autotexts = ax.pie(mode_counts.values(), labels=mode_counts.keys(), 
                                         colors=colors, autopct='%1.0f%%', startangle=90)
        
        ax.set_title('Stage Execution Modes', fontweight='bold')
    
    def _plot_mcp_distribution(self, ax):
        """Plot MCP server distribution across abilities"""
        common_count = 0
        atlas_count = 0
        
        for stage in self.agent.stages:
            for ability in stage.abilities:
                if ability.server_type.value == 'COMMON':
                    common_count += 1
                else:
                    atlas_count += 1
        
        servers = ['COMMON', 'ATLAS']
        counts = [common_count, atlas_count]
        colors = ['#4CAF50', '#2196F3']
        
        bars = ax.bar(servers, counts, color=colors, alpha=0.7)
        ax.set_title('MCP Server Distribution', fontweight='bold')
        ax.set_ylabel('Number of Abilities')
        
        # Add value labels on bars
        for bar, count in zip(bars, counts):
            ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1,
                   str(count), ha='center', va='bottom', fontweight='bold')
    
    def _plot_abilities_per_stage(self, ax):
        """Plot number of abilities per stage"""
        stage_names = [stage.stage_name for stage in self.agent.stages]
        ability_counts = [len(stage.abilities) for stage in self.agent.stages]
        colors = [self.stage_colors[stage.mode.value] for stage in self.agent.stages]
        
        bars = ax.bar(range(len(stage_names)), ability_counts, color=colors, alpha=0.7)
        ax.set_title('Abilities per Stage', fontweight='bold')
        ax.set_xlabel('Stages')
        ax.set_ylabel('Number of Abilities')
        ax.set_xticks(range(len(stage_names)))
        ax.set_xticklabels(stage_names, rotation=45, ha='right')
        
        # Add value labels on bars
        for bar, count in zip(bars, ability_counts):
            ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.05,
                   str(count), ha='center', va='bottom', fontweight='bold')
    
    def visualize_execution_flow(self, execution_log, figsize=(14, 10)):
        """Visualize the execution flow with timing and results"""
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=figsize, height_ratios=[3, 1])
        fig.suptitle('Workflow Execution Flow', fontsize=16, fontweight='bold')
        
        # Timeline visualization
        stages = [entry['stage'] for entry in execution_log]
        timestamps = [entry['timestamp'] for entry in execution_log]
        
        # Convert timestamps to relative seconds
        from datetime import datetime
        base_time = datetime.fromisoformat(timestamps[0])
        relative_times = [(datetime.fromisoformat(ts) - base_time).total_seconds() 
                         for ts in timestamps]
        
        # Plot execution timeline
        colors = [self.stage_colors[entry['mode']] for entry in execution_log]
        bars = ax1.barh(range(len(stages)), [0.5] * len(stages), 
                       left=relative_times, color=colors, alpha=0.7, height=0.6)
        
        ax1.set_yticks(range(len(stages)))
        ax1.set_yticklabels(stages)
        ax1.set_xlabel('Execution Time (seconds)')
        ax1.set_title('Stage Execution Timeline')
        ax1.grid(True, alpha=0.3)
        
        # Add ability counts as text
        for i, (bar, entry) in enumerate(zip(bars, execution_log)):
            ability_count = len(entry['abilities_executed'])
            ax1.text(bar.get_x() + bar.get_width()/2, bar.get_y() + bar.get_height()/2,
                    f'{ability_count} abilities', ha='center', va='center', 
                    fontsize=8, fontweight='bold')
        
        # Execution summary
        total_abilities = sum(len(entry['abilities_executed']) for entry in execution_log)
        total_time = relative_times[-1] if relative_times else 0
        
        summary_text = f"""
        Execution Summary:
        • Total Stages: {len(execution_log)}
        • Total Abilities: {total_abilities}
        • Total Time: {total_time:.3f} seconds
        • Average Time per Stage: {total_time/len(execution_log):.3f} seconds
        """
        
        ax2.text(0.1, 0.5, summary_text, transform=ax2.transAxes, 
                fontsize=10, verticalalignment='center',
                bbox=dict(boxstyle="round,pad=0.3", facecolor="lightgray", alpha=0.5))
        ax2.axis('off')
        
        plt.tight_layout()
        return fig
    
    def create_interactive_demo(self):
        """Create an interactive demo showing both structure and execution"""
        print("🧩 LangGraph Customer Support Agent - Interactive Visualization")
        print("=" * 60)
        
        # Show workflow structure
        print("\n📊 Generating Workflow Structure Visualization...")
        structure_fig = self.visualize_workflow_structure()
        plt.show()
        
        # Run a sample execution
        print("\n🚀 Running Sample Customer Support Workflow...")
        sample_input = {
            "customer_name": "Alice Johnson",
            "email": "alice.johnson@example.com",
            "query": "My premium account isn't working properly. I can't access advanced features.",
            "priority": "high",
            "ticket_id": "VIZ_DEMO_001"
        }
        
        print(f"Input: {json.dumps(sample_input, indent=2)}")
        
        # Execute workflow (this would be async in Jupyter)
        return sample_input, structure_fig
    
    def show_stage_details(self):
        """Show detailed information about each stage"""
        print("\n📋 Stage Details:")
        print("-" * 50)
        
        for stage in self.agent.stages:
            mode_emoji = {'deterministic': '⚡', 'non_deterministic': '🎯', 'human': '👤'}
            print(f"\n{stage.stage_number:2d}. {mode_emoji[stage.mode.value]} {stage.stage_name} ({stage.mode.value})")
            print(f"    Prompt: {stage.user_prompt}")
            print(f"    Abilities ({len(stage.abilities)}):")
            
            for ability in stage.abilities:
                server_emoji = '🏠' if ability.server_type.value == 'COMMON' else '🌐'
                print(f"      {server_emoji} {ability.name} - {ability.description}")

# For Jupyter notebook usage
async def run_visualization_demo():
    """Jupyter-compatible visualization demo"""
    visualizer = LangGraphVisualizer()
    
    # Show stage details
    visualizer.show_stage_details()
    
    # Create interactive demo
    sample_input, structure_fig = visualizer.create_interactive_demo()
    
    # Execute the workflow
    result = await visualizer.agent.execute_workflow(sample_input)
    
    # Show execution flow
    print("\n📈 Generating Execution Flow Visualization...")
    execution_fig = visualizer.visualize_execution_flow(result['execution_log'])
    plt.show()
    
    print("\n✅ Visualization Demo Complete!")
    return result

# For regular Python execution
def main():
    """Main function for regular Python execution"""
    visualizer = LangGraphVisualizer()
    
    # Show stage details
    visualizer.show_stage_details()
    
    # Create and show visualizations
    sample_input, structure_fig = visualizer.create_interactive_demo()
    
    # Run async workflow
    async def run_workflow():
        result = await visualizer.agent.execute_workflow(sample_input)
        execution_fig = visualizer.visualize_execution_flow(result['execution_log'])
        plt.show()
        return result
    
    result = asyncio.run(run_workflow())
    print("\n✅ Visualization Demo Complete!")
    return result

if __name__ == "__main__":
    main()
