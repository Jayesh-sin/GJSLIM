import pyvista as pv

mesh = pv.Sphere()

plotter = pv.Plotter()
plotter.add_mesh(mesh)

def callback(point):
    print("Picked point:", point)   # prints coordinates of picked point

plotter.enable_point_picking(
    callback=callback,
    show_point=True,   # shows a sphere at picked point
    use_mesh=True      # picks the nearest mesh point
)

plotter.show()
