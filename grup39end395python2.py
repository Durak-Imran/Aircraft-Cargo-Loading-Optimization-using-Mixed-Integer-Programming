import time
import pandas as pd
from pyomo.environ import *

# Read data from Excel file
excel_file = "C:/Users/imran/OneDrive/Masaüstü/grup39end395excel2.xlsx"
Sheet = pd.read_excel(excel_file, sheet_name="Sheet1")
Pallets = pd.read_excel(excel_file, sheet_name="Pallets4")

# Define the data and parameters
n = Sheet.iloc[0,12]  # Number of pallets
m = Sheet.iloc[1,12]  # Number of positions
wi = Pallets.iloc[0:,2]  # Weight of pallets
Wj = Sheet.iloc[0:,6]  # Weight limit of positions
Sj = Sheet.iloc[0:,3]   # Starting lock distance of positions
Ej = Sheet.iloc[0:,4]  # Ending lock distance of positions
G1j = Sheet.iloc[0:,7]  # Cumulative weight limit of position for CG Interval 1
G2j = Sheet.iloc[0:,8]  # Cumulative weight limit of position for CG Interval 2
G3j = Sheet.iloc[0:,9] # Cumulative weight limit of position for CG Interval 3
G4j = Sheet.iloc[0:,10]  # Cumulative weight limit of position for CG Interval 4
Hj = Sheet.iloc[0:,5] # H-arm value of the positions
Pj = Sheet.iloc[0:,2]  # PAG Detector coefficient of positions
Ri = Pallets.iloc[0:,3] # PAG Detector coefficient of pallets
Wf = 0  # Total weight of the front section of the aircraft
Wa = 0 # Total weight of the aft section of the aircraft
W = 0 # Total weight of the aircraft
If = 0 # Total index value of the front section of the aircraft
Ia = 0 # Total index value of the aft section of the aircraft
I  = 0 # Total index value of the aircraft
Qa = Sheet.iloc[0:, 1]   #Coefficient of the position j                                                                                          
M = 9999 # Big M value
DOI = Pallets.iloc[1,5] #Dry Operating Index Value Of The Aircraft
DOW = Pallets.iloc[0,5] #Dry Operating Weight Value Of The Aircraft


# Create model
model = ConcreteModel()

# Define range sets
model.pallets = RangeSet(n)
model.positions = RangeSet(m)

# Decision variables (Explained in Project Report)
model.X = Var(model.pallets, model.positions, within=Binary)
model.F1 = 0 #Var(within=Binary)
model.F2 = 1 #Var(within=Binary)
model.F3 = 0 #Var(within=Binary)
model.F4 = 0 #Var(within=Binary)
model.Y = Var(model.positions, within=Binary)
model.K = Var(model.positions, within=NonNegativeReals)
model.D = Var(model.positions, within=NonNegativeReals)
model.T = Var(model.positions, within=Binary)


for pallet in model.pallets:
    for position in model.positions:
        model.X[pallet, position] = 0
    
# Objective function
model.obj = Objective(expr=sum(wi.values[pallet-1] * model.X[pallet, position] for pallet in model.pallets for position in model.positions), sense=maximize)

# Constraints
model.constraints = ConstraintList()

 #Constraint 1
for pallet in model.pallets:
    model.constraints.add(sum(model.X[pallet, position] for position in model.positions) == 1)

# Constraint 2
for position in model.positions:
    model.constraints.add(sum(wi[pallet-1] * model.X[pallet, position] for pallet in model.pallets) <= Wj[position-1])

# Constraint 3
for position in model.positions:
    for other_position in model.positions:
        if position != other_position:
            model.constraints.add(
                (-1 + model.Y[position]) * M - model.Y[other_position] * Sj[position-1] + Ej[position-1] * model.Y[other_position] <= M * model.T[other_position])
            model.constraints.add(
                model.Y[position] * Ej[position-1] - Sj[position-1] * model.Y[other_position] + (1 - model.Y[position]) * M <= M * (1 - model.T[other_position]))


# Constraint 4
for pallet in model.pallets:
    for position in model.positions:
        model.constraints.add(model.X[pallet, position] * Ri[pallet-1] <= Pj[position-1])
for pallet in model.pallets:
    for position in model.positions:
        model.constraints.add(model.X[pallet, position] * Ri[pallet-1] <= Pj[position-1])
        
# Constraint 5
for position in model.positions:
    model.constraints.add(sum(wi[pallet-1] * model.X[pallet, position] * Qa[position-1] for pallet in model.pallets) <= model.K[position])
for position in model.positions:
    model.constraints.add(model.K[position] * model.F1 <= G1j[position-1])
    model.constraints.add(model.K[position] * model.F2 <= G2j[position-1])
    model.constraints.add(model.K[position] * model.F3 <= G3j[position-1])
    model.constraints.add(model.K[position] * model.F4 <= G4j[position-1])

# Constraint 6
for position in model.positions:
    model.D[position] == (Hj[position-1] - 363495) * sum(wi[pallet-1] * model.X[pallet, position] for pallet in model.pallets) / 2500 
sum(model.D[pallet] * model.X[pallet, position] for pallet in model.pallets for position in model.positions if position <= 53) == If
sum(model.D[pallet] * model.X[pallet, position] for pallet in model.pallets for position in model.positions if position > 53) == Ia
I == Ia+ If+DOI
sum(wi[pallet-1] * model.X[pallet, position] for pallet in model.pallets for position in model.positions if position <= 53) == Wf
sum(wi[pallet-1] * model.X[pallet, position] for pallet in model.pallets for position in model.positions if position > 53) == Wa
W == Wa +Wf + DOW
"""
model.constraints.add(W >= 1200000)
model.constraints.add(W <= 1800000)
model.constraints.add(W - 1000 * I >= 1250000)
model.constraints.add(W - 2000 * I >= 240000)
"""

# Create the solver
solver = SolverFactory('cplex')

# Start the clock
start_time = time.time()

# Solve the model
solver.solve(model)

# Calculate the CPU time
cpu_time = time.time() - start_time

# Display the results
print("Decision Variables Xij:")
for pallet in model.pallets:
    for position in model.positions:
        if value(model.X[pallet, position]) > 0:
            print(f"Pallet {pallet} is assigned to Position {position}")

print("\nObjective Value:")
print(model.obj())

print("\nCPU Time:", cpu_time, "seconds")
