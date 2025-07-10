from pathlib import Path
import numpy as np
import pyvista as pv
import meshio
import matplotlib.pyplot as plt

def parse_permas_dat(dat_path):
    """Parse PERMAS .dat file and extract nodes and elements."""
    nodes = {}         # {node_id: [x, y, z]}
    elements = []      # [[n1, n2, n3, n4], ...]
    
    with open(dat_path, "r") as f:
        lines = f.readlines()
    
    reading_nodes = False
    reading_elements = False
    
    for line in lines:
        line = line.strip()
        # Skip empty or comment lines
        if not line or line.startswith("!") or line.startswith("*"):
            continue
        
        # Detect section headers
        if "$COOR" in line:
            reading_nodes = True
            reading_elements = False
            continue
        elif "$ELEMENT TYPE = PLOTA4" in line:
            reading_nodes = False
            reading_elements = True
            continue
        elif line.startswith("$"):
            reading_nodes = False
            reading_elements = False
            continue
        
        if reading_nodes:
            try:
                parts = line.split()
                node_id = int(parts[0])
                x, y, z = map(float, parts[1:4])  # Ensure we only take first 3 coordinates
                nodes[node_id] = [x, y, z]
            except (ValueError, IndexError) as e:
                print(f"Skipping invalid COOR line: {line} - Error: {e}")
                continue
        
        elif reading_elements:
            try:
                parts = line.split()
                if len(parts) >= 5:  # Element ID + 4 nodes for tetrahedron
                    node_ids = list(map(int, parts[1:5]))  # Take first 4 nodes for tetrahedron
                    elements.append(node_ids)
            except (ValueError, IndexError) as e:
                print(f"Skipping invalid ELEMENT line: {line} - Error: {e}")
                continue
    
    return nodes, elements

def create_volumetric_mesh(nodes, elements):
    """Create a volumetric mesh from nodes and elements."""
    print(f"Creating volumetric mesh with {len(nodes)} nodes and {len(elements)} elements")
    
    # Sort nodes by ID to ensure index consistency
    sorted_node_ids = sorted(nodes.keys())
    id_to_index = {nid: i for i, nid in enumerate(sorted_node_ids)}
    
    # Create points array
    points = np.array([nodes[nid] for nid in sorted_node_ids])
    
    # Convert element node IDs to indices
    cells = []
    valid_elements = 0
    
    for elem in elements:
        try:
            # Convert node IDs to indices
            cell_indices = [id_to_index[nid] for nid in elem]
            cells.append(cell_indices)
            valid_elements += 1
        except KeyError as e:
            print(f"Warning: Element references non-existent node {e}")
            continue
    
    print(f"Valid elements: {valid_elements}")
    
    if not cells:
        raise ValueError("No valid elements found!")
    
    # Format cells for PyVista (VTK format): [4, n0, n1, n2, n3, 4, ...]
    vtk_cells = np.hstack([[4] + cell for cell in cells])
    cell_types = np.full(len(cells), 10)  # VTK_TETRA = 10
    
    # Create PyVista unstructured grid
    grid = pv.UnstructuredGrid(vtk_cells, cell_types, points)
    
    return grid, points, cells

def calculate_mesh_quality(grid):
    """Calculate mesh quality metrics."""
    print("\n=== Mesh Quality Analysis ===")
    
    # Volume calculations
    volumes = grid.compute_cell_sizes()['Volume']
    print(f"Total volume: {np.sum(volumes):.6f}")
    print(f"Min cell volume: {np.min(volumes):.6f}")
    print(f"Max cell volume: {np.max(volumes):.6f}")
    print(f"Mean cell volume: {np.mean(volumes):.6f}")
    
    # Aspect ratio (measure of element quality)
    try:
        aspect_ratios = grid.compute_aspect_ratio()['AspectRatio']
        print(f"Min aspect ratio: {np.min(aspect_ratios):.3f}")
        print(f"Max aspect ratio: {np.max(aspect_ratios):.3f}")
        print(f"Mean aspect ratio: {np.mean(aspect_ratios):.3f}")
    except:
        print("Could not compute aspect ratios")
    
    return volumes

def export_volumetric_formats(grid, points, cells, base_name="volumetric_mesh"):
    """Export volumetric mesh in multiple formats."""
    print(f"\n=== Exporting Volumetric Mesh ===")
    
    # PyVista native formats
    vtu_file = f"{base_name}.vtu"
    vtk_file = f"{base_name}.vtk"
    
    grid.save(vtu_file)
    grid.save(vtk_file)
    print(f"✅ Saved PyVista formats: {vtu_file}, {vtk_file}")
    
    # Meshio format (good for other FEM software)
    try:
        meshio_file = f"{base_name}_meshio.vtu"
        meshio.write(
            meshio_file,
            meshio.Mesh(
                points=points,
                cells=[("tetra", np.array(cells))]
            )
        )
        print(f"✅ Saved meshio format: {meshio_file}")
    except Exception as e:
        print(f"❌ Failed to save meshio format: {e}")
    
    # CGNS format (for CFD applications)
    try:
        cgns_file = f"{base_name}.cgns"
        meshio.write(
            cgns_file,
            meshio.Mesh(
                points=points,
                cells=[("tetra", np.array(cells))]
            )
        )
        print(f"✅ Saved CGNS format: {cgns_file}")
    except Exception as e:
        print(f"❌ Failed to save CGNS format: {e}")

def create_surface_model(grid, base_name="surface_mesh"):
    """Extract and export surface mesh."""
    print(f"\n=== Creating Surface Model ===")
    
    # Extract surface
    surface = grid.extract_surface()
    
    # Clean up surface (remove duplicate points, etc.)
    surface = surface.clean()
    
    print(f"Surface mesh: {surface.n_points} points, {surface.n_cells} faces")
    
    # Export surface formats
    stl_file = f"{base_name}.stl"
    ply_file = f"{base_name}.ply"
    obj_file = f"{base_name}.obj"
    
    surface.save(stl_file)
    surface.save(ply_file)
    surface.save(obj_file)
    
    print(f"✅ Saved surface formats: {stl_file}, {ply_file}, {obj_file}")
    
    return surface

def visualize_mesh(grid, surface, show_plot=True):
    """Create visualization of the volumetric and surface mesh."""
    if not show_plot:
        return
    
    print(f"\n=== Creating Visualization ===")
    
    # Create plotter
    plotter = pv.Plotter(shape=(1, 2))
    
    # Plot volumetric mesh (with transparency)
    plotter.subplot(0, 0)
    plotter.add_mesh(grid, opacity=0.3, color='blue', show_edges=True)
    plotter.add_title("Volumetric Mesh")
    plotter.show_bounds()
    
    # Plot surface mesh
    plotter.subplot(0, 1)
    plotter.add_mesh(surface, color='red', show_edges=True)
    plotter.add_title("Surface Mesh")
    plotter.show_bounds()
    
    # Show plot
    try:
        plotter.show()
    except:
        print("Could not display interactive plot (may require GUI)")
        # Save screenshot instead
        plotter.screenshot("mesh_visualization.png")
        print("✅ Saved visualization: mesh_visualization.png")

def main():
    """Main function to process PERMAS file and create volumetric/surface models."""
    # === Step 1: Read and Parse the PERMAS .dat File ===
    this_dir = Path(__file__).resolve().parent
    dat_path = this_dir / "TopoDesign.dat"
    
    if not dat_path.exists():
        print(f"❌ Error: File {dat_path} not found!")
        return
    
    print(f"Reading PERMAS file: {dat_path}")
    nodes, elements = parse_permas_dat(dat_path)
    
    if not nodes or not elements:
        print("❌ Error: No nodes or elements found in file!")
        return
    
    # === Step 2: Create Volumetric Mesh ===
    try:
        grid, points, cells = create_volumetric_mesh(nodes, elements)
    except Exception as e:
        print(f"❌ Error creating mesh: {e}")
        return
    
    # === Step 3: Analyze Mesh Quality ===
    volumes = calculate_mesh_quality(grid)
    
    # === Step 4: Export Volumetric Formats ===
    export_volumetric_formats(grid, points, cells)
    
    # === Step 5: Create and Export Surface Model ===
    surface = create_surface_model(grid)
    
    # === Step 6: Visualization (optional) ===
    # Set to False if running without GUI
    visualize_mesh(grid, surface, show_plot=False)
    
    print(f"\n🎉 Processing completed successfully!")
    print(f"📊 Mesh statistics:")
    print(f"   - Nodes: {len(nodes)}")
    print(f"   - Elements: {len(elements)}")
    print(f"   - Surface faces: {surface.n_cells}")
    print(f"   - Total volume: {np.sum(volumes):.6f}")

if __name__ == "__main__":
    main()