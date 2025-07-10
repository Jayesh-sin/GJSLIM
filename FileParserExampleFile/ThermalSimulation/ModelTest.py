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
            continue  # skip lines that are not valid node entriesQ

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

# Create PyVista mesh (assuming PLOTA4 means tetrahedrons → VTK_TETRA = 10)
vtk_cells = []
for cell in cells:
    vtk_cells.append(4)         # number of nodes in tetrahedron
    vtk_cells.extend(cell)      # node indices

vtk_cells = np.array(vtk_cells)
cell_types = np.full(len(cells), 10)  # VTK_TETRA = 10

# Create and plot the mesh
grid = pv.UnstructuredGrid(vtk_cells, cell_types, points)
grid.plot(show_edges=True)
