<div align="center">

# 🧬 Conserved Regions in Globin Proteins using Sequence Alignment & 3D Visualization

**Intelligence of Biological Systems (`22BIO201`) — Amrita Vishwa Vidyapeetham**

[![MATLAB](https://img.shields.io/badge/MATLAB-Bioinformatics%20Toolbox-0076A8?style=for-the-badge&logo=mathworks&logoColor=white)](#-pipeline--methodology)
[![PyMOL](https://img.shields.io/badge/PyMOL-3D%20Visualization-2C3E50?style=for-the-badge)](#-3d-structural-visualization-pymol)
[![Python](https://img.shields.io/badge/Python-NetworkX%20%7C%20Matplotlib-3776AB?style=for-the-badge&logo=python&logoColor=white)](#-bonus-ppi-network-analysis)
[![PDB](https://img.shields.io/badge/PDB-1A3N%20%7C%201A6M-00A98F?style=for-the-badge)](#-dataset--structures)

*Cross-species Multiple Sequence Alignment (MSA), Shannon entropy conservation scoring, and 3D PyMOL structural mapping across mammalian Hemoglobin and Myoglobin proteins — plus a Rheumatoid Arthritis Protein–Protein Interaction (PPI) network module. *

[Overview](#-project-overview) •
[Pipeline](#-pipeline--methodology) •
[Results](#-key-findings--results) •
[3D Visualization](#-3d-structural-visualization-pymol) •
[PPI Network](#-bonus-ppi-network-analysis) •
[Quick Start](#-quick-start)

</div>

---

## 📌 Project Overview

Proteins evolve across species, yet functionally critical residues—such as those stabilizing the globin fold and coordinating the heme/oxygen-binding pocket—remain strictly conserved. This project combines **MATLAB sequence bioinformatics** with **PyMOL structural biology** to:

1. Align five homologous **Hemoglobin** and **Myoglobin** sequences from human, horse, mouse, and sperm whale (`BLOSUM62` MSA).
2. Quantify positional conservation using **Shannon entropy** across `155` alignment columns.
3. Map the top conserved residues onto the experimental 3D structure of human deoxyhemoglobin (**PDB: `1A3N`, Chain A**) and visualize them in **PyMOL**.

In addition, the repository includes the companion `22BIO201` coursework artifacts, featuring a **Python (`networkx`) Protein–Protein Interaction (PPI) network analysis** for Rheumatoid Arthritis biomarkers.

---

## 🗂️ Repository Structure

```text
IBS/
├── README.md                            # Project documentation (you are here)
├── .gitignore                           # Excludes caches, temp Office/MATLAB files & checkpoints
└── Bio/
    ├── untitled2.mlx                    # MATLAB Live Script: FASTA loading, MSA, entropy & PDB mapping
    ├── globin_sequence.fasta            # 5 multi-species globin sequences (HBA, HBB, Myoglobin)
    ├── conservation_per_position.csv    # Per-position Shannon conservation scores (155 columns + Histidine flag)
    ├── 1a3n.pdb1                        # Human Deoxyhemoglobin 3D biological assembly (PDB: 1A3N)
    ├── 1a6m.pdb1                        # Sperm Whale Myoglobin 3D biological assembly (PDB: 1A6M)
    ├── rcsb_pdb_1A3N.fasta              # Reference FASTA sequences for PDB 1A3N (Chains A/C & B/D)
    ├── rcsb_pdb_1A6M.fasta              # Reference FASTA sequence for PDB 1A6M (Chain A)
    ├── commands for PyMol.txt           # Reproducible PyMOL selection, stick & surface coloring script
    ├── figure/
    │   └── 1.png                        # Rendered PyMOL 3D visualization of conserved regions
    ├── bio_report.pdf                   # Full 12-page IBS Project Report
    ├── bio_assignment/
    │   └── 2nd_ques.py                  # Python script: Rheumatoid Arthritis PPI graph & centrality
    ├── 2nd_assignment_ques.ipynb        # Jupyter Notebook version of the PPI network analysis
    ├── ppi_network.png                  # Exported PPI network visualization
    ├── Bio_220.docx                     # 22BIO201 course examination / outcomes reference
    └── BDB.pdf                          # Biological Databases reference material
```

---

## 🔬 Pipeline & Methodology

```mermaid
flowchart LR
    A["5 Globin FASTA Sequences<br/>(globin_sequence.fasta)"] --> B["Sequence Cleanup &<br/>BLOSUM62 MSA<br/>(multialign)"]
    B --> C["AA Profile & Shannon<br/>Entropy Conservation<br/>(conservation_per_position.csv)"]
    D["PDB Structure 1A3N<br/>Chain A (141 aa)<br/>(1a3n.pdb1)"] --> E["Needleman-Wunsch<br/>Consensus Alignment<br/>(nwalign)"]
    C --> E
    E --> F["Mapped Chain A Residues<br/>[2, 5, 17, 19, 28, 32, 34, 40]"]
    F --> G["PyMOL 3D Structural<br/>Rendering<br/>(figure/1.png)"]
```

---

## 🧪 Dataset & Structures

### Input Globin Sequences (`Bio/globin_sequence.fasta`)

| # | UniProt ID | Protein | Organism | Gene | Length |
| :---: | :--- | :--- | :--- | :---: | :---: |
| `1` | `P69905` | Hemoglobin subunit alpha (`HBA_HUMAN`) | *Homo sapiens* | `HBA1` | 142 aa |
| `2` | `P68871` | Hemoglobin subunit beta (`HBB_HUMAN`) | *Homo sapiens* | `HBB` | 147 aa |
| `3` | `P02185` | Myoglobin (`MYG_PHYMC`) | *Physeter macrocephalus* (Sperm whale) | `MB` | 154 aa |
| `4` | `P68082` | Myoglobin (`MYG_HORSE`) | *Equus caballus* (Horse) | `MB` | 154 aa |
| `5` | `P01942` | Hemoglobin subunit alpha (`HBA_MOUSE`) | *Mus musculus* | `Hba` | 142 aa |

### Reference 3D Structures
- **PDB `1A3N`** ([`Bio/1a3n.pdb1`](Bio/1a3n.pdb1)) — Human Deoxyhemoglobin (Chain A, `141` residues used as primary mapping template).
- **PDB `1A6M`** ([`Bio/1a6m.pdb1`](Bio/1a6m.pdb1)) — Sperm Whale Myoglobin (Chain A).

---

## 📊 Key Findings & Results

### 1. Conservation Metrics
- **Alignment Span**: `155` columns (`conservation_per_position.csv`)
- **Mean MSA Conservation**: `0.765`
- **Highly Conserved Columns (score `> 0.90`)**: `31` positions
- **Top 8 Conserved MSA Positions**: `[1, 4, 16, 18, 27, 31, 33, 39]`
- **Mapped PDB `1A3N` Chain A Residues**: `[2, 5, 17, 19, 28, 32, 34, 40]`

<details>
<summary><b>🧬 Inspect Shannon Entropy Formula & Top Conserved Columns (Click to Expand)</b></summary>

In `Bio/untitled2.mlx`, conservation at each alignment column $j$ is computed from the 20-amino-acid frequency distribution $P_{i,j}$ (excluding gaps):

$$H_j = -\sum_{i=1}^{20} P_{i,j} \log_2(P_{i,j}), \qquad \text{Conservation}_j = 1 - \frac{H_j}{\log_2(20)}$$

| MSA Position | Aligned Column | Consensus Residue | Conservation Score | Mapped Chain A Residue |
| :---: | :---: | :---: | :---: | :---: |
| `1` | `-M---` | `M` | `1.000` | `2` |
| `4` | `LLLLL` | `L` | `1.000` | `5` |
| `16` | `WWWWW` | `W` | `1.000` | `17` |
| `18` | `KKKKK` | `K` | `1.000` | `19` |
| `27` | `GGGGG` | `G` | `1.000` | `28` |
| `31` | `LLLLL` | `L` | `1.000` | `32` |
| `33` | `RRRRR` | `R` | `1.000` | `34` |
| `39` | `PPPPP` | `P` | `1.000` | `40` |

*Additionally, `conservation_per_position.csv` tracks conserved Histidine (`IsHistidine = 1`) positions such as positions `66` and `95` (score `1.000`), which play key roles in heme coordination.*

</details>

### 2. Pairwise Alignment vs. PDB `1A3N` Chain A (`nwalign`)

| Sequence | Raw Alignment Score | Normalized Score |
| :--- | :---: | :---: |
| **Human Hemoglobin α (`HBA1`)** | `303.33` | `1.00` |
| **Mouse Hemoglobin α (`Hba`)** | `268.67` | `0.89` |
| **Human Hemoglobin β (`HBB`)** | `117.33` | `0.39` |
| **Horse Myoglobin (`MB`)** | `34.67` | `0.11` |
| **Whale Myoglobin (`MB`)** | `32.67` | `0.11` |

---

## 🖼️ 3D Structural Visualization (PyMOL)

Conserved positions mapped onto **PDB `1A3N` (Chain A)** highlight invariant residues clustering around the structural core and heme-binding region:

<div align="center">
  <img src="Bio/figure/1.png" alt="Conserved residues mapped on 3D structure 1A3N Chain A in PyMOL" width="680" />
  <br />
  <sub><i>Figure: Conserved residues mapped onto PDB 1A3N (Chain A) in PyMOL — red surface/sticks indicate highly conserved positions.</i></sub>
</div>

<details>
<summary><b>🧪 PyMOL Script Commands (<code>Bio/commands for PyMol.txt</code>) (Click to Expand)</b></summary>

```pml
# 1. Open Bio/1a3n.pdb1 in PyMOL, then run:
select chainA, chain A
show cartoon, chainA

select conserved, chain A and resi 2+5+17+19+28+32+34+40
color red, conserved
show sticks, conserved

color orange, chain A and resi 2+5+17
color red, chain A and resi 19+28+32+34+40

label conserved, "%s-%s" % (chain,resi)

# Optional surface overlay
show surface, chain A
color grey, chain A
```

</details>

---

## 🕸️ Bonus: PPI Network Analysis

The `Bio/bio_assignment/2nd_ques.py` script (and `Bio/2nd_assignment_ques.ipynb`) models a simplified **Rheumatoid Arthritis Protein–Protein Interaction (PPI) Network** (`5` nodes, `5` edges) using `NetworkX` and `Matplotlib`:

<div align="center">
  <img src="Bio/ppi_network.png" alt="Simplified Protein-Protein Interaction Network in Rheumatoid Arthritis" width="560" />
</div>

<details>
<summary><b>📈 Network Topology & Degree Centrality Breakdown (Click to Expand)</b></summary>

- **Proteins (Nodes)**: `TNF-α`, `IL-6`, `MMP-3`, `VEGF`, `SAA`
- **Interactions (Edges)**: `(TNF-α, IL-6)`, `(TNF-α, MMP-3)`, `(IL-6, SAA)`, `(TNF-α, VEGF)`, `(IL-6, VEGF)`
- **Hub Proteins**: **`TNF-α`** and **`IL-6`** (highest degree centrality: `0.75` each, connected to 3 of 4 possible neighbors), followed by `VEGF` (`0.50`), `MMP-3` (`0.25`), and `SAA` (`0.25`).

</details>

---

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone https://github.com/ishuide/Conserved-Regions-in-Globin-Proteins-using-Sequence-Alignment-and-Visualization.git
cd Conserved-Regions-in-Globin-Proteins-using-Sequence-Alignment-and-Visualization
```

### 2. Run the MATLAB Sequence & Structure Pipeline
1. Open [`Bio/untitled2.mlx`](Bio/untitled2.mlx) in **MATLAB** (requires **Bioinformatics Toolbox**).
2. Update the file path variables (`"E:\Bio\globin_sequence.fasta"` and `"E:\Bio\1a3n.pdb1"`) to match your local clone path (e.g., `"Bio/globin_sequence.fasta"` and `"Bio/1a3n.pdb1"`).
3. Run all sections to reproduce the `BLOSUM62` MSA, entropy plot, and Chain A residue mapping.

### 3. Reproduce the PyMOL 3D Render
1. Open [`Bio/1a3n.pdb1`](Bio/1a3n.pdb1) in **PyMOL**.
2. Paste the commands from [`Bio/commands for PyMol.txt`](Bio/commands%20for%20PyMol.txt) into the PyMOL command prompt.

### 4. Run the Python PPI Network Script
```bash
pip install networkx matplotlib
python Bio/bio_assignment/2nd_ques.py
```

---

## 👥 Contributors & Documentation

- **Authors**: Ishwarya Murugesan, Kaushik Ram, Reshwanth, Rupanshi
- **Institution**: Department of Artificial Intelligence, Amrita Vishwa Vidyapeetham
- **Full Report**: [`Bio/bio_report.pdf`](Bio/bio_report.pdf)

---

<div align="center">

Made for **Intelligence of Biological Systems (`22BIO201`)** • Maintained by [@ishuide](https://github.com/ishuide)

</div>
