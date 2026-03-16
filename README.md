# Protein Analysis Tools

Lightweight Python utilities for analyzing protein structures using Biopython.

These scripts demonstrate simple structural analysis workflows commonly used in computational biology.

## Repository Structure

```
protein-analysis-tools/
│
├── parse_pdb.py                # Parse PDB structures
├── extract_chains_residues.py  # Extract chains and residues
├── structural_metrics.py       # Compute structural metrics
├── requirements.txt
│
└── data/
    └── example.pdb             # Example structure (PDB ID: 1CRN)
```

## Installation

Clone the repository and install dependencies:

pip install -r requirements.txt

## Example Usage

Run structural parsing:

python parse_pdb.py data/example.pdb

Extract chains and residues:

python extract_chains_residues.py data/example.pdb

Compute structural metrics:

python structural_metrics.py data/example.pdb

## Example Structure

Example structure used in this repository:

PDB ID: 1CRN (Crambin)  
Source: RCSB Protein Data Bank
