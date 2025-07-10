from pathlib import Path
import numpy as np
import pyvista as pv

# === Step 1: Load .dat File ===
this_dir = Path(__file__).resolve().parent
dat_path = this_dir / "TopoDesign.dat"

nodes = {}
elements = []

with open(dat_path, "r") as f:
    lines = f.readlines()

reading_nodes = False
reading_elements = False

for line in lines:
    line = line.strip()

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
            continue

    elif reading_elements:
        parts = line.split()
        try:
            node_ids = list(map(int, parts[1:]))
            elements.append(node_ids)
        except ValueError:
            continue

# === Step 2: Process Nodes and Elements ===
sorted_node_ids = sorted(nodes.keys())
id_to_index = {nid: i for i, nid in enumerate(sorted_node_ids)}
points = np.array([nodes[nid] for nid in sorted_node_ids])

cells = [[id_to_index[nid] for nid in elem] for elem in elements]

# === Step 3: Build Surface Mesh ===
faces = []
for cell in cells:
    if len(cell) == 3:
        faces.append([3] + cell)  # Triangle
    elif len(cell) == 4:
        faces.append([4] + cell)  # Quad
faces = np.hstack(faces)

surface = pv.PolyData(points, faces)

# === Step 4: Delaunay 3D to Create Volume Mesh ===
volume = surface.delaunay_3d()

# === Step 5: Extract Tetrahedral Cells Only ===
tet_mesh = volume.extract_cells(volume.celltypes == pv.CellType.TETRA)

# === Step 6: Visualize ===
tet_mesh.plot(show_edges=True)
