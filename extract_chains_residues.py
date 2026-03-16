from Bio.PDB import PDBParser
import sys

def extract_info(pdb_file):
    parser = PDBParser(QUIET=True)
    structure = parser.get_structure("protein", pdb_file)

    chains = set()
    residues = []

    for model in structure:
        for chain in model:
            chains.add(chain.id)
            for residue in chain:
                resname = residue.get_resname()
                resid = residue.get_id()[1]
                residues.append((chain.id, resname, resid))

    print("Chains found:")
    for chain in sorted(chains):
        print(chain)

    print("\nFirst 10 residues:")
    for entry in residues[:10]:
        chain, resname, resid = entry
        print(f"Chain {chain} | {resname} {resid}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python extract_chains_residues.py <pdb_file>")
        sys.exit()

    pdb_file = sys.argv[1]
    extract_info(pdb_file)
