from odbAccess import openOdb

# === Path to your ODB file ===
odb_path = "C:/Users/hiwi_sla/Documents/project/FileParserExampleFile/Job1_Upgraded.odb"

print(f"Opening ODB: {odb_path}")
odb = openOdb(path=odb_path)

print("\n=== 📂 Steps ===")
for step_name, step in odb.steps.items():
    print(f"\n🧱 Step: {step_name}")
    print(f"  Description: {step.description}")
    print(f"  Number of Frames: {len(step.frames)}")
    for i, frame in enumerate(step.frames):
        print(f"    ├─ Frame {i} — Time: {frame.frameValue}")
        print(f"    │   Available Field Outputs: {list(frame.fieldOutputs.keys())}")
        if i >= 1:  # only preview first 2 frames
            break

print("\n=== 🧩 Instances ===")
for inst_name, inst in odb.rootAssembly.instances.items():
    print(f"\n📦 Instance: {inst_name}")
    print(f"  Number of Nodes: {len(inst.nodes)}")
    print(f"  Number of Elements: {len(inst.elements)}")

print("\n=== 🔷 Node Sets ===")
for node_set in odb.rootAssembly.nodeSets.keys():
    print(f" - {node_set}")

print("\n=== 🔶 Element Sets ===")
for elem_set in odb.rootAssembly.elementSets.keys():
    print(f" - {elem_set}")

odb.close()
print("\n✅ ODB structure inspection complete.")
