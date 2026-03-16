from Bio.PDB import PDBParser
import numpy as np
import sys

def compute_metrics(pdb_file):
    parser = PDBParser(QUIET=True)
    structure = parser.get_structure("protein", pdb_file)

    atoms = []
    residues = set()
    chains = set()

    for atom in structure.get_atoms():
        atoms.append(atom.coord)

    for model in structure:
        for chain in model:
            chains.add(chain.id)
            for residue in chain:
                residues.add(residue.get_id())

    coords = np.array(atoms)

    center_of_mass = coords.mean(axis=0)

    min_coords = coords.min(axis=0)
    max_coords = coords.max(axis=0)
    box_size = max_coords - min_coords

    print("Structural Metrics")
    print("------------------")
    print(f"Chains: {len(chains)}")
    print(f"Residues: {len(residues)}")
    print(f"Atoms: {len(atoms)}")
    print(f"Center of mass: {center_of_mass}")
    print(f"Bounding box (Å): {box_size}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python structural_metrics.py <pdb_file>")
        sys.exit()

    pdb_file = sys.argv[1]
    compute_metrics(pdb_file)
