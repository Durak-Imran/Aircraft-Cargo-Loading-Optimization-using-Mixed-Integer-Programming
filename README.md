Here is a comprehensive `README.md` file tailored for your project. It covers the purpose of the code, the dependencies, how to set up the data, and how to run the model.

***

# Aircraft Cargo Loading Optimization Model

## Overview
This project uses **Python** and **Pyomo** to solve a complex **Aircraft Cargo Loading Problem**. The goal is to assign a specific set of cargo pallets to available positions within an aircraft while strictly adhering to safety, balance, and physical constraints.

The model is formulated as a **Mixed-Integer Linear Programming (MILP)** problem and utilizes the **CPLEX** solver to determine the optimal configuration.

## Features
The optimization model considers the following critical aviation constraints:
*   **Weight Limits:** Ensures individual position weight capacities are not exceeded.
*   **Spatial Constraints:** Handles locking distances (`Sj`, `Ej`) to prevent overlapping pallets.
*   **Center of Gravity (CG):** Validates cumulative weight limits across specific aircraft intervals (`G1`–`G4`).
*   **Compatibility:** Checks PAG (Fire Detection/Suppression) compatibility between pallets and positions.
*   **Aircraft Balance:** Calculates the Dry Operating Index (DOI) and ensures the final Center of Gravity falls within safe operational limits (Front vs. Aft distribution).

## Prerequisites

To run this project, you need the following installed on your machine:

1.  **Python 3.x**
2.  **CPLEX Optimization Studio** (The solver used in the code).
3.  **Python Libraries:**
    *   `pandas` (for data manipulation)
    *   `pyomo` (for mathematical modeling)
    *   `openpyxl` (for reading Excel files)

You can install the required Python libraries via pip:
```bash
pip install pandas pyomo openpyxl
```

## Data Structure (Excel)

The code relies on an Excel file named `grup39end395excel2.xlsx`. The file must contain the following sheets and columns:

### Sheet: `Sheet1` (Position Data)
*   **Wj:** Weight limit of positions.
*   **Sj / Ej:** Starting and Ending lock distances.
*   **G1j - G4j:** Cumulative weight limits for CG intervals.
*   **Hj:** H-arm value (moment arm) of positions.
*   **Pj:** PAG Detector coefficient (Position compatibility).
*   **Qa:** Coefficient for specific position logic.
*   **Rows 0/1, Col 12:** Parameters `n` (number of pallets) and `m` (number of positions).

### Sheet: `Pallets4` (Pallet Data)
*   **wi:** Weight of individual pallets.
*   **Ri:** PAG Detector coefficient (Pallet compatibility).
*   **DOW:** Dry Operating Weight of the aircraft.
*   **DOI:** Dry Operating Index of the aircraft.

## Configuration & Setup

### 1. File Path Adjustment
**Crucial Step:** The code currently points to a specific local path. You must update the `excel_file` variable in `grup39end395python2.py` to match the location of your Excel file.

Open the Python file and find this line:
```python
excel_file = "C:/Users/imran/OneDrive/Masaüstü/grup39end395excel2.xlsx"
```
Change it to your actual path, for example:
```python
excel_file = "data/grup39end395excel2.xlsx"
```

### 2. Solver Setup
Ensure the CPLEX solver is installed and accessible in your system's PATH. If you are using a different solver (e.g., Gurobi, GLPK, or CBC), modify the solver creation line:

```python
# Change 'cplex' to 'glpk' or 'gurobi' if needed
solver = SolverFactory('cplex')
```

## How to Run

Run the script using a Python terminal or IDE:

```bash
python grup39end395python2.py
```

## Output
Upon successful execution, the script will output:
1.  **Decision Variables:** A list of which Pallet is assigned to which Position (e.g., "Pallet 1 is assigned to Position 5").
2.  **Objective Value:** The total optimized metric (e.g., total weight loaded).
3.  **CPU Time:** The time taken by the solver to reach the solution.

## Mathematical Model Details
*   **Variables:**
    *   `X[pallet, position]`: Binary variable (1 if assigned, 0 otherwise).
    *   `Y`, `T`: Binary helper variables for spatial constraints.
    *   `K`, `D`: Continuous variables for cumulative weights and balance calculations.
*   **Objective Function:** Maximizes the total weight of the loaded pallets.

## Authors
*   Group 39
*   Project: END395 (Industrial Engineering / Operations Research)

---
*Note: This code was developed for an academic project and uses specific hardcoded logic for "Front" vs "Aft" sections (split at position 53).*