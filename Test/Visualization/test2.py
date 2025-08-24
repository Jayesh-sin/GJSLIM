import pyvista as pv

# Create a cube as an UnstructuredGrid
ugrid = pv.Cube().triangulate().cast_to_unstructured_grid()
ugrid.save("example.vtu")  # Works now

# Still can save others
ugrid.save("example.vtk")   # Works
ugrid.extract_surface().save("example.stl")  # Works for STL
