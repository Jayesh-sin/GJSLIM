from pathlib import Path
import numpy as np
import pyvista as pv

# File path
this_dir = Path(__file__).resolve().parent
dat_path = this_dir / "TopoDesign.dat"

nodes = {}         # {node_id: [x, y, z]}
elements = []      # [[n1, n2, n3, n4], ...]

with open(dat_path, "r") as f:
    lines = f.readlines()

reading_nodes = False
reading_elements = False

for line in lines:
    line = line.strip()
    # Skip empty lines or comments
    if not line or line.startswith("!") or line.startswith("$"):
        if "$COOR" in line:
            reading_nodes = True
            reading_elements = False
        elif "$ELEMENT TYPE" in line:
            reading_elements = True
            reading_nodes = False
        continue
    
    if reading_nodes:
        parts = line.split()
        try:
            node_id = int(parts[0])
            x, y, z = map(float, parts[1:])
            nodes[node_id] = [x, y, z]
        except ValueError:
            continue  # skip lines that are not valid node entries
    
    elif reading_elements:
        parts = line.split()
        try:
            # element_id = int(parts[0])
            node_ids = list(map(int, parts[1:]))
            elements.append(node_ids)
        except ValueError:
            continue  # skip invalid element lines

# Convert nodes to list ordered by node ID for consistent indexing
sorted_node_ids = sorted(nodes.keys())
id_to_index = {nid: i for i, nid in enumerate(sorted_node_ids)}
points = np.array([nodes[nid] for nid in sorted_node_ids])

# Remap element node IDs to index-based format
cells = [[id_to_index[nid] for nid in elem] for elem in elements]

# Method 1: Create surface mesh with quadrilaterals (PLOTA4)
print("Creating surface mesh...")
vtk_cells_surface = []
for cell in cells:
    if len(cell) == 4:  # Quadrilateral
        vtk_cells_surface.append(4)  # number of nodes
        vtk_cells_surface.extend(cell)  # node indices
    elif len(cell) == 3:  # Triangle (in case some elements are triangular)
        vtk_cells_surface.append(3)
        vtk_cells_surface.extend(cell)

vtk_cells_surface = np.array(vtk_cells_surface)

# Determine cell types
cell_types_surface = []
for cell in cells:
    if len(cell) == 4:
        cell_types_surface.append(9)  # VTK_QUAD = 9
    elif len(cell) == 3:
        cell_types_surface.append(5)  # VTK_TRIANGLE = 5

cell_types_surface = np.array(cell_types_surface)

# Create surface mesh
surface_mesh = pv.UnstructuredGrid(vtk_cells_surface, cell_types_surface, points)

print("Surface mesh created with", surface_mesh.n_cells, "cells")

# Method 2: Convert to solid using different approaches

# Option A: Extrusion (if surface is planar or can be extruded)
print("\n=== Option A: Extrusion ===")
try:
    # Get surface normal (average of all face normals)
    surface_with_normals = surface_mesh.compute_normals()
    avg_normal = np.mean(surface_with_normals['Normals'], axis=0)
    avg_normal = avg_normal / np.linalg.norm(avg_normal)
    
    # Extrude the surface
    extrusion_distance = 0.1  # Adjust this value as needed
    extruded_mesh = surface_mesh.extrude(avg_normal * extrusion_distance, capping=True)
    print(f"Extruded mesh created with {extruded_mesh.n_cells} cells")
    
    # Plot the extruded solid
    extruded_mesh.plot(show_edges=True, title="Extruded Solid Model")
    
except Exception as e:
    print(f"Extrusion failed: {e}")

# Option B: Delaunay 3D (if surface forms a closed boundary)
print("\n=== Option B: Delaunay 3D Triangulation ===")
try:
    # Create point cloud from surface vertices
    point_cloud = pv.PolyData(points)
    
    # Perform 3D Delaunay triangulation to fill the volume
    delaunay_3d = point_cloud.delaunay_3d()
    print(f"Delaunay 3D mesh created with {delaunay_3d.n_cells} cells")
    
    # Plot the Delaunay solid
    delaunay_3d.plot(show_edges=True, title="Delaunay 3D Solid Model", opacity=0.7)
    
except Exception as e:
    print(f"Delaunay 3D failed: {e}")

# Option C: Voxelization (convert to voxel grid)
print("\n=== Option C: Voxelization ===")
try:
    # Create a voxel grid from the surface
    voxel_size = 0.05  # Adjust based on your model size
    voxels = pv.voxelize(surface_mesh, density=voxel_size)
    print(f"Voxel mesh created with {voxels.n_cells} cells")
    
    # Plot the voxelized solid
    voxels.plot(show_edges=False, title="Voxelized Solid Model")
    
except Exception as e:
    print(f"Voxelization failed: {e}")

# Option D: If you know the surface is closed, fill it
print("\n=== Option D: Fill Closed Surface ===")
try:
    # Convert to PolyData for surface operations
    if surface_mesh.n_cells > 0:
        # Extract surface
        surface_poly = surface_mesh.extract_surface()
        
        # Check if surface is closed
        is_closed = surface_poly.is_manifold
        print(f"Surface is manifold (closed): {is_closed}")
        
        if is_closed:
            # Fill the closed surface to create a solid
            filled_mesh = surface_poly.fill_holes(hole_size=1000)  # Adjust hole_size as needed
            
            # Convert back to volume mesh using voxelization or other method
            voxel_filled = pv.voxelize(filled_mesh, density=0.05)
            print(f"Filled mesh created with {voxel_filled.n_cells} cells")
            
            # Plot the filled solid
            voxel_filled.plot(show_edges=False, title="Filled Solid Model")
        else:
            print("Surface is not closed, cannot fill directly")
            
except Exception as e:
    print(f"Surface filling failed: {e}")

# Option E: Manual thickness addition
print("\n=== Option E: Manual Thickness Addition ===")
try:
    # Add thickness by offsetting the surface inward and outward
    thickness = 0.02  # Adjust thickness as needed
    
    # Compute normals
    surface_with_normals = surface_mesh.compute_normals()
    normals = surface_with_normals['Normals']
    
    # Create offset surfaces
    offset_points_out = points + normals * thickness/2
    offset_points_in = points - normals * thickness/2
    
    # Combine points
    thick_points = np.vstack([points, offset_points_out, offset_points_in])
    
    # Create point cloud and triangulate
    thick_point_cloud = pv.PolyData(thick_points)
    thick_mesh = thick_point_cloud.delaunay_3d()
    
    print(f"Thick mesh created with {thick_mesh.n_cells} cells")
    
    # Plot the thick solid
    thick_mesh.plot(show_edges=True, title="Thick Solid Model", opacity=0.8)
    
except Exception as e:
    print(f"Thickness addition failed: {e}")

# Save the meshes (choose the method that works best)
print("\n=== Saving Meshes ===")
try:
    # Save original surface
    surface_mesh.save("surface_mesh.vtk")
    print("Surface mesh saved as 'surface_mesh.vtk'")
    
    # Save one of the solid versions (modify as needed)
    if 'extruded_mesh' in locals():
        extruded_mesh.save("solid_extruded.vtk")
        print("Extruded solid saved as 'solid_extruded.vtk'")
    
    if 'delaunay_3d' in locals():
        delaunay_3d.save("solid_delaunay.vtk")
        print("Delaunay solid saved as 'solid_delaunay.vtk'")
        
except Exception as e:
    print(f"Saving failed: {e}")

print("\nConversion complete! Try different methods to see which works best for your geometry.")