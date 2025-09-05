import pyvista as pv

mesh = pv.Sphere(theta_resolution=30, phi_resolution=30)

plotter = pv.Plotter()
plotter.add_mesh(mesh)

def callback(cells):
    print("Picked cells:", cells)

plotter.enable_cell_picking(
    callback=callback,
    through=True,   # picks all cells under the box
    show=True,      # highlight selected cells
    color="red"
)

plotter.show()
