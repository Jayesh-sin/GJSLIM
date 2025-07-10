from pathlib import Path
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import numpy as np

def parse_dat_file(file_path):
    """Parse .dat file to extract nodes and elements"""
    nodes = {}
    elements = []
    
    with open(file_path, "r") as f:
        lines = f.readlines()
    
    parsing_elements = False
    parsing_coordinates = False
    
    for line in lines:
        line = line.strip()
        
        if not line or line.startswith('!') or line.startswith('$ENTER') or line.startswith('$STRUCTURE'):
            continue
        
        if line.startswith('$ELEMENT TYPE'):
            parsing_elements = True
            parsing_coordinates = False
            continue
        
        if line.startswith('$COOR'):
            parsing_elements = False
            parsing_coordinates = True
            continue
        
        if parsing_elements and not line.startswith('$'):
            values = line.split()
            if len(values) >= 5:
                element_id = int(values[0])
                node_ids = [int(values[i]) for i in range(1, 5)]
                elements.append({
                    'id': element_id,
                    'nodes': node_ids
                })
        
        if parsing_coordinates and not line.startswith('$'):
            values = line.split()
            if len(values) >= 4:
                node_id = int(values[0])
                x = float(values[1])
                y = float(values[2])
                z = float(values[3])
                nodes[node_id] = np.array([x, y, z])
    
    return nodes, elements

def find_element_surfaces(element_nodes, nodes):
    """Find the external surfaces of 3D elements for visualization"""
    if len(element_nodes) != 4:
        return []
    
    # Get coordinates
    coords = []
    for node_id in element_nodes:
        if node_id in nodes:
            coords.append(nodes[node_id])
        else:
            return []
    
    # For a 4-node element, create a quadrilateral surface
    # This assumes the nodes are ordered to form a proper quad
    return [coords]  # Return as a single quad face

def create_3d_mesh_visualization(nodes, elements):
    """Create comprehensive 3D mesh visualization"""
    
    # Create figure with multiple subplots
    fig = plt.figure(figsize=(20, 15))
    
    # Extract all coordinates
    coords = np.array(list(nodes.values()))
    x_coords, y_coords, z_coords = coords[:, 0], coords[:, 1], coords[:, 2]
    
    # Calculate bounds for consistent scaling
    x_range = [x_coords.min(), x_coords.max()]
    y_range = [y_coords.min(), y_coords.max()]
    z_range = [z_coords.min(), z_coords.max()]
    
    # 1. Nodes only view
    ax1 = fig.add_subplot(2, 3, 1, projection='3d')
    ax1.scatter(x_coords, y_coords, z_coords, c='red', s=100, alpha=0.8)
    ax1.set_title('Nodes Only')
    ax1.set_xlabel('X'); ax1.set_ylabel('Y'); ax1.set_zlabel('Z')
    
    # Add node labels
    for node_id, coord in list(nodes.items())[:20]:  # Show first 20 node labels
        ax1.text(coord[0], coord[1], coord[2], str(node_id), fontsize=8)
    
    # 2. Wireframe view
    ax2 = fig.add_subplot(2, 3, 2, projection='3d')
    ax2.scatter(x_coords, y_coords, z_coords, c='red', s=50, alpha=0.6)
    
    for element in elements:
        element_nodes = element['nodes']
        coords = []
        for node_id in element_nodes:
            if node_id in nodes:
                coords.append(nodes[node_id])
        
        if len(coords) == 4:
            # Draw all edges of the quad
            # Connect nodes in order: 0-1-2-3-0
            coords_ordered = coords + [coords[0]]  # Close the loop
            coords_array = np.array(coords_ordered)
            ax2.plot(coords_array[:, 0], coords_array[:, 1], coords_array[:, 2], 
                    'b-', linewidth=2, alpha=0.8)
    
    ax2.set_title('Wireframe Mesh')
    ax2.set_xlabel('X'); ax2.set_ylabel('Y'); ax2.set_zlabel('Z')
    
    # 3. Solid surface view
    ax3 = fig.add_subplot(2, 3, 3, projection='3d')
    
    # Create surfaces for all elements
    surfaces = []
    colors = []
    color_map = plt.cm.viridis(np.linspace(0, 1, len(elements)))
    
    for i, element in enumerate(elements):
        element_surfaces = find_element_surfaces(element['nodes'], nodes)
        surfaces.extend(element_surfaces)
        colors.extend([color_map[i]] * len(element_surfaces))
    
    if surfaces:
        poly_collection = Poly3DCollection(surfaces, alpha=0.7, 
                                         facecolors=colors, 
                                         edgecolors='black', 
                                         linewidths=0.5)
        ax3.add_collection3d(poly_collection)
    
    # Add nodes on top
    ax3.scatter(x_coords, y_coords, z_coords, c='red', s=30, alpha=0.9)
    ax3.set_title('Solid Mesh')
    ax3.set_xlabel('X'); ax3.set_ylabel('Y'); ax3.set_zlabel('Z')
    
    # 4. Element-colored view
    ax4 = fig.add_subplot(2, 3, 4, projection='3d')
    
    # Color each element differently
    element_colors = plt.cm.Set3(np.linspace(0, 1, len(elements)))
    
    for i, element in enumerate(elements):
        element_nodes = element['nodes']
        coords = []
        for node_id in element_nodes:
            if node_id in nodes:
                coords.append(nodes[node_id])
        
        if len(coords) == 4:
            # Draw thick wireframe for each element
            coords_ordered = coords + [coords[0]]
            coords_array = np.array(coords_ordered)
            ax4.plot(coords_array[:, 0], coords_array[:, 1], coords_array[:, 2], 
                    color=element_colors[i], linewidth=3, alpha=0.8, 
                    label=f'Elem {element["id"]}')
            
            # Add element center point
            center = np.mean(coords, axis=0)
            ax4.scatter(center[0], center[1], center[2], 
                       c=[element_colors[i]], s=100, alpha=0.9)
    
    ax4.set_title('Element-Colored View')
    ax4.set_xlabel('X'); ax4.set_ylabel('Y'); ax4.set_zlabel('Z')
    
    # 5. Cross-section view (XY plane)
    ax5 = fig.add_subplot(2, 3, 5, projection='3d')
    
    # Show elements at different Z levels with different transparency
    z_levels = np.unique(z_coords)
    level_colors = plt.cm.plasma(np.linspace(0, 1, len(z_levels)))
    
    for element in elements:
        element_nodes = element['nodes']
        coords = []
        z_values = []
        
        for node_id in element_nodes:
            if node_id in nodes:
                coord = nodes[node_id]
                coords.append(coord)
                z_values.append(coord[2])
        
        if len(coords) == 4:
            avg_z = np.mean(z_values)
            # Find closest z level
            level_idx = np.argmin(np.abs(z_levels - avg_z))
            
            coords_ordered = coords + [coords[0]]
            coords_array = np.array(coords_ordered)
            ax5.plot(coords_array[:, 0], coords_array[:, 1], coords_array[:, 2], 
                    color=level_colors[level_idx], linewidth=2, 
                    alpha=0.8)
    
    ax5.scatter(x_coords, y_coords, z_coords, c=z_coords, cmap='plasma', s=50)
    ax5.set_title('Z-Level Visualization')
    ax5.set_xlabel('X'); ax5.set_ylabel('Y'); ax5.set_zlabel('Z')
    
    # 6. 3D Structure view
    ax6 = fig.add_subplot(2, 3, 6, projection='3d')
    
    # Create a more sophisticated 3D view
    for element in elements:
        element_nodes = element['nodes']
        coords = []
        for node_id in element_nodes:
            if node_id in nodes:
                coords.append(nodes[node_id])
        
        if len(coords) == 4:
            # Create filled quad
            quad = [coords]
            poly = Poly3DCollection(quad, alpha=0.6, 
                                  facecolors='lightblue', 
                                  edgecolors='darkblue', 
                                  linewidths=1)
            ax6.add_collection3d(poly)
    
    # Add nodes
    ax6.scatter(x_coords, y_coords, z_coords, c='red', s=50, alpha=1.0)
    ax6.set_title('3D Structure')
    ax6.set_xlabel('X'); ax6.set_ylabel('Y'); ax6.set_zlabel('Z')
    
    # Set consistent limits for all subplots
    for ax in [ax1, ax2, ax3, ax4, ax5, ax6]:
        ax.set_xlim(x_range)
        ax.set_ylim(y_range)
        ax.set_zlim(z_range)
        ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    return fig

def create_detailed_analysis(nodes, elements):
    """Create detailed mesh analysis and print results"""
    
    print("\n" + "="*60)
    print("DETAILED MESH ANALYSIS")
    print("="*60)
    
    # Basic stats
    print(f"Total Nodes: {len(nodes)}")
    print(f"Total Elements: {len(elements)}")
    
    # Coordinate analysis
    coords = np.array(list(nodes.values()))
    x_coords, y_coords, z_coords = coords[:, 0], coords[:, 1], coords[:, 2]
    
    print(f"\nCoordinate Ranges:")
    print(f"  X: {x_coords.min():.6f} to {x_coords.max():.6f} (span: {x_coords.max()-x_coords.min():.6f})")
    print(f"  Y: {y_coords.min():.6f} to {y_coords.max():.6f} (span: {y_coords.max()-y_coords.min():.6f})")
    print(f"  Z: {z_coords.min():.6f} to {z_coords.max():.6f} (span: {z_coords.max()-z_coords.min():.6f})")
    
    # Element details
    print(f"\nElement Details:")
    for i, element in enumerate(elements):
        if i < 10:  # Show first 10 elements
            print(f"  Element {element['id']}: Nodes {element['nodes']}")
        elif i == 10:
            print(f"  ... and {len(elements)-10} more elements")
            break
    
    # Node connectivity analysis
    node_usage = {}
    for element in elements:
        for node_id in element['nodes']:
            node_usage[node_id] = node_usage.get(node_id, 0) + 1
    
    print(f"\nNode Connectivity:")
    most_connected = max(node_usage, key=node_usage.get)
    least_connected = min(node_usage, key=node_usage.get)
    print(f"  Most connected node: {most_connected} (in {node_usage[most_connected]} elements)")
    print(f"  Least connected node: {least_connected} (in {node_usage[least_connected]} elements)")
    
    # Check for unique Z levels (might indicate layers)
    unique_z = np.unique(z_coords)
    print(f"\nZ-Levels (potential layers): {len(unique_z)}")
    for i, z in enumerate(unique_z):
        nodes_at_z = sum(1 for coord in coords if abs(coord[2] - z) < 1e-10)
        print(f"  Level {i+1}: Z = {z:.6f} ({nodes_at_z} nodes)")
    
    print("\n" + "="*60)

def main():
    """Main execution function"""
    
    # File path
    this_dir = Path(__file__).resolve().parent
    dat_path = this_dir / "TopoDesign.dat"
    
    try:
        print("Loading and parsing finite element mesh...")
        nodes, elements = parse_dat_file(dat_path)
        
        if not nodes or not elements:
            print("ERROR: No nodes or elements found in the file!")
            return
        
        # Detailed analysis
        create_detailed_analysis(nodes, elements)
        
        print("\nGenerating 3D visualizations...")
        
        # Create comprehensive visualization
        fig = create_3d_mesh_visualization(nodes, elements)
        
        print("Displaying mesh visualization...")
        print("- Use mouse to rotate and zoom the 3D views")
        print("- Close the window when done viewing")
        
        plt.show()
        
    except FileNotFoundError:
        print(f"ERROR: File not found: {dat_path}")
        print("Please ensure 'TopoDesign.dat' is in the same directory as this script.")
    except Exception as e:
        print(f"ERROR: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()