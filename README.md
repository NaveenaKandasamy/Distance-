
## Protein–Ligand Minimum Distance Analysis

Minimum protein–ligand interatomic distances were calculated using the GROMACS `gmx mindist` utility during 500 ns molecular dynamics simulations.

The analysis evaluates the closest atomic contacts between the protein and ligand groups across three molecular systems:

- Cognate
- Homogentisic acid
- DHBA

The minimum distance was plotted against simulation time to investigate changes in protein–ligand proximity throughout the simulations.

**X-axis:** Time (ns)

**Y-axis:** Minimum protein–ligand distance (nm)

**Software:** GROMACS and Python (NumPy, Matplotlib)
