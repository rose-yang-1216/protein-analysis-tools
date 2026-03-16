from Bio.PDB import PDBParser
import sys

def parse_pdb(pdb_file):
    parser = PDBParser(QUIET=True)
    structure = parser.get_structure("protein", pdb_file)

    print(f"Structure ID: {structure.id}")

    for model in structure:
        print(f"Model {model.id}")
        for chain in model:
            print(f"  Chain {chain.id}")
            for residue in chain:
                resname = residue.get_resname()
                resid = residue.get_id()[1]
                print(f"    Residue {resname} {resid}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python parse_pdb.py <pdb_file>")
        sys.exit()

    pdb_file = sys.argv[1]
    parse_pdb(pdb_file)
