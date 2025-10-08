import numpy as np
arr_0d=np.array(10)
arr_1d=np.array([1,2,3])
arr_2d=np.array([[1,2,3],[4,5,6]])
arr_3d=np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])
print(arr_0d)
print(arr_1d)
print(arr_2d)
print(arr_3d)
#Return Dimensions
print(arr_0d.ndim)
print(arr_1d.ndim)
print(arr_2d.ndim)
print(arr_3d.ndim)
#Array of zeroes
zeros=np.zeros((2,3))
print(zeros)
#Array of ones
ones=np.ones((2,3))
print(ones)
#Array of random values
random_arr=np.random.random((2,2))
print(random_arr)
#Identity Matrix
eye=np.eye(3)
print(eye)
#Array with a range of values
range_arr=np.arange(0,10,2)
print(range_arr)
#Array Attributes
arr=np.array([[1,2,3],[4,5,6]])
print("Shape: ",arr.shape)
print("Size: ",arr.size)
print("Data Type: ",arr.dtype)
print("Number of Dimensions: ",arr.ndim)

'''You are working as a Data Engineer for a smart agriculture startup that collects sensor data from multiple greenhouses.
Each greenhouse has sensors that record temperature (°C) readings at different times of the day.
You received the following data:
Your tasks are:
Create NumPy arrays
Create a 2D NumPy array named temp_data to represent the temperature readings from both greenhouses.
Print the array.
Check array properties
Print the shape, size, data type, and number of dimensions of temp_data.
Add a third greenhouse
The third greenhouse (GH3) records [21, 23, 22].
Create a new array updated_temp_data that includes all three greenhouses.
Generate supporting data
Create a zeros array (2×3) called sensor_error_flags to represent whether there were any sensor errors (0 means no error).
Create an identity matrix of size 3×3 named greenhouse_identity to uniquely identify each greenhouse.
Display all arrays
Print updated_temp_data, sensor_error_flags, and greenhouse_identity.'''

#1
temp_data=np.array([[22,25,20],[24,26,23]])
#2
print("Shape: ",arr.shape)
print("Size: ",arr.size)
print("Data Type: ",arr.dtype)
print("Number of Dimensions: ",arr.ndim)
#3
new=np.array([[21,23,22]])
updated_temp_data=np.concatenate((temp_data,new),axis=0)
#4
sensor_error_flags=np.zeros((2,3),dtype=int)
greenhouse_identity=np.ones((2,3),dtype=int)
#5
print(sensor_error_flags)
print(greenhouse_identity)
print(updated_temp_data)

#--------------------------------------------------------------------------------------------------

'''Indexing and Slicing:
You are working as a Data Analyst at a fruit distribution company.
The company stores the number of fruit boxes shipped per day (for 1 week) in a 2D NumPy array where:
Each row represents a type of fruit.
Each column represents a day of the week (Mon–Sun).

 
Your Tasks
Create the 2D NumPy array
Create an array named shipments using the above data.
Access single elements (Indexing):
Get the number of Apples shipped on Wednesday.
Get the number of Oranges shipped on Sunday.
Access multiple elements (Slicing):
Extract all the weekday shipments (Mon–Fri) for all fruits.
Extract only the weekend shipments (Sat & Sun).
Extract the shipments of Apples from Wednesday to Saturday.
Bonus (Practice thinking):
Replace the Saturday shipment of Apples (currently 80) with 100 using indexing.'''

#1
shipments=np.array([[50,60,55,70,65,80,90],[40,45,50,60,55,70,75]])
#2
print("Apples shipped on Wednesday: ",shipments[0,2])
print("Oranges shipped on Sunday: ",shipments[1,6])
#3
print("Weekday shipments (Mon–Fri): ",shipments[:,:5])
print("Weekend shipments (Sat & Sun): ",shipments[:,5:])
print("Apples from Wednesday to Saturday: ",shipments[0,2:6])
#4
shipments[0,5]=100
print(shipments)

#Array operations
#a.Arithematic
a=np.array([1,2,3])
b=np.array([4,5,6])
#Element wise addition
print(a+b)
#Element wise multiplication
print(a*b)
#Scalar operations
print(a*2)
#b.Matrix operations
a=np.array([[1,2],[3,4]])
b=np.array([[5,6],[7,8]])
#Matrix multiplication
print(np.dot(a,b))
#Broadcasting
a=np.array([1,2,3])
b=2
print(a+b)
x=np.array([1,1,1])
y=np.array([1,1,1])
#--------------------------------------------------------------------------------------------------------


# 1. Arithmetic ufuncs
# Operate element-wise on arrays.
print("np.add(x, y):", np.add(x, y))
print("np.subtract(x, y):", np.subtract(x, y))
print("np.multiply(x, y):", np.multiply(x, y))
print("np.divide(x, y):", np.divide(x, y))
print("np.power(x, y):", np.power(x, y))
print("np.mod(x, y):", np.mod(x, y))
# 🔹 2. Exponential and Logarithmic ufuncs
# (You already covered these)
print("np.exp(x):", np.exp(x))
print("np.log(x):", np.log(x))
print("np.log10(x):", np.log10(x))
print("np.log2(x):", np.log2(x))
print("np.expm1(x):", np.expm1(x))    # exp(x) - 1
# 🔹 3. Trigonometric ufuncs
print("np.sin(x):", np.sin(x))
print("np.cos(x):", np.cos(x))
print("np.tan(x):", np.tan(x))
print("np.arcsin(x):", np.arcsin(x))
print("np.arccos(x):", np.arccos(x))
print("np.arctan(x):", np.arctan(x))
print("np.degrees(x):", np.degrees(x))
print("np.radians(x):", np.radians(x))
# 🔹 4. Rounding ufuncs
print("np.round(x):", np.round(x))
print("np.floor(x):", np.floor(x))
print("np.ceil(x):", np.ceil(x))
print("np.trunc(x):", np.trunc(x))
# 🔹 5. Statistical ufuncs
# (Operate along an axis or entire array)
print("np.min(x):", np.min(x))
print("np.max(x):", np.max(x))
print("np.mean(x):", np.mean(x))
print("np.std(x):", np.std(x))
print("np.var(x):", np.var(x))
print("np.sum(x):", np.sum(x))
print("np.prod(x):", np.prod(x))
#🔹 6. Logical ufuncs
print("np.logical_and(x, y):", np.logical_and(x, y))
print("np.logical_or(x, y):", np.logical_or(x, y))
print("np.logical_not(x):", np.logical_not(x))
print("np.logical_xor(x, y):", np.logical_xor(x, y))
# 🔹 7. Comparison ufuncs
# (Return Boolean arrays)
print("np.greater(x, y):", np.greater(x, y))
print("np.less(x, y):", np.less(x, y))
print("np.equal(x, y):", np.equal(x, y))
print("np.not_equal(x, y):", np.not_equal(x, y))
print("np.greater_equal(x, y):", np.greater_equal(x, y))
print("np.less_equal(x, y):", np.less_equal(x, y))
# 🔹 8. Bitwise ufuncs
# (Operate on integers)
print("np.bitwise_and(x, y):", np.bitwise_and(x, y))
print("np.bitwise_or(x, y):", np.bitwise_or(x, y))
print("np.bitwise_xor(x, y):", np.bitwise_xor(x, y))
print("np.invert(x):", np.invert(x))
#--------------------------------------------------------------------------------------------
'''You are a data engineer at a renewable-energy company that runs 3 solar farms.
Each farm has 4 solar panels, and each panel reports hourly energy production (kWh) for 3 hours during a test window.
 
Given data (raw)
Create arrays from these values:
production — shape (3 farms × 4 panels × 3 hours) represented as a 2D array per farm (you can stack/create as shown in tasks).
Farm A panels (rows = panels, cols = hours):

 
Tasks
Create arrays
Create three 2D NumPy arrays farmA, farmB, farmC (each shape (4,3)).
Stack them into a single 3D array production_all of shape (3, 4, 3).
Array attributes
Print the .shape, .size, .dtype, and .ndim of production_all.
Per-farm totals (arithmetic & aggregation)
Use aggregation ufuncs to compute the total energy per farm (sum across panels & hours) → total_per_farm (shape (3,)).
Compute mean, std, and var per farm.
Per-hour matrix multiplication idea (matrix op)
For a quick weighted estimate, create a hour_weights row vector of shape (3,) = [0.5, 1.0, 0.75] (weights for hour1, hour2, hour3).
Compute weighted_per_panel by performing a dot product between each farm's panel-row and hour_weights to get per-panel weighted energy. (Use np.dot / matrix multiplication appropriately.)
Broadcasting adjustments
The operator notices a fixed calibration offset of +0.5 kWh for all panels in Farm B. Use broadcasting to add this offset to Farm B data inside production_all (without recreating whole array manually).
Element-wise arithmetic (ufuncs: add/sub/mul/div/power/mod)
Compute a normalized version where you:
subtract the per-farm mean (use broadcasting),
divide by the per-farm std (broadcasting) — i.e., z-score normalize each farm's panel-hour readings.
Apply many ufuncs (use the ufuncs listed previously)
Apply the following element-wise operations (create variables for each) on the normalized data (or a copy) and show the resulting arrays (or summaries — shape/dtype/first row) where appropriate:
Exponential family: np.exp, np.expm1, np.log (note: handle non-positive inputs if needed), np.log10, np.log2.
Trigonometric: np.sin, np.cos, np.tan, np.arcsin, np.arccos, np.arctan, plus np.degrees, np.radians applied appropriately.
Rounding: np.round, np.floor, np.ceil, np.trunc.
Comparison & logical ufuncs: create a boolean mask high_output = production_all > 20 and apply np.logical_and, np.logical_or, np.logical_not, np.logical_xor combining masks (e.g., high_output and even_hours_mask). Also use comparison ufuncs like np.greater_equal, np.less.
Bitwise ufuncs (on integer arrays): create an integer array alerts = np.array([[1,0,1],[0,0,1],[1,1,0],[0,1,0]]) for each farm (shape match required) — then apply np.bitwise_and, np.bitwise_or, np.invert where sensible.
Arithmetic ufuncs again: np.add, np.subtract, np.multiply, np.divide, np.power, np.mod.
Aggregations over ufunc outputs: e.g., np.sum(np.exp(...)), np.mean(np.sin(...)).
Broadcast-based summary table
Use broadcasting to compute a (3,4) array panel_totals_per_farm = total per panel (sum across hours for each panel), and then compute a (3,) boolean needs_maintenance saying True if any panel in that farm has total < 40. Use np.min, np.max, np.any, np.all.
Final KPIs (aggregation)
Compute:
overall_total (sum of all farms),
peak_hour value (max across hours) and which farm & panel produced it (use np.argmax with careful unraveling),
average_per_panel across all farms.
'''

#1
farm_A=[[10,12,11],[9,11,10],[12,13,14],[8,7,9]]
farm_B=[[20,19,21],[18,20,19],[22,23,21],[17,18,16]]
farm_C=[[15,16,14],[14,13,15],[16,17,18],[12,11,13]]
production_all=np.array([farm_A,farm_B,farm_C])
#2
print("Shape: ",production_all.shape)
print("Size: ",production_all.size)
print("Data Type: ",production_all.dtype)
print("Number of Dimensions: ",production_all.ndim)
#3
total_per_farm=np.sum(production_all,axis=(1,2))
mean_per_farm = production_all.mean(axis=(1,2))
std_per_farm = production_all.std(axis=(1,2))
var_per_farm = production_all.var(axis=(1,2))
print("\nTotal per farm:", total_per_farm)
print("Mean per farm:", mean_per_farm)
print("Std per farm:", std_per_farm)
print("Var per farm:", var_per_farm)
#4
hour_weights=np.array([0.5,1,0.75])
weighted_per_panel = np.dot(production_all, hour_weights)
#5
production_all[1]=production_all[1]+0.5
#6
normalized=np.zeros_like(production_all)
for i in range(3):
    normalized[i] = (production_all[i] - mean_per_farm[i]) / std_per_farm[i]
#7
# Exponential family
exp_data = np.exp(normalized)
expm1_data = np.expm1(normalized)
log_data = np.log(np.clip(normalized, a_min=1e-5, a_max=None))
log10_data = np.log10(np.clip(normalized, a_min=1e-5, a_max=None))
log2_data = np.log2(np.clip(normalized, a_min=1e-5, a_max=None))

print("\nExponential Family Ufuncs:")
print("np.exp(normalized):\n", exp_data)
print("np.expm1(normalized):\n", expm1_data)
print("np.log(normalized):\n", log_data)
print("np.log10(normalized):\n", log10_data)
print("np.log2(normalized):\n", log2_data)

# Trigonometric
sin_data = np.sin(normalized)
cos_data = np.cos(normalized)
tan_data = np.tan(normalized)
arcsin_data = np.arcsin(np.clip(normalized, -1, 1))
arccos_data = np.arccos(np.clip(normalized, -1, 1))
arctan_data = np.arctan(normalized)
degrees_data = np.degrees(normalized)
radians_data = np.radians(normalized)

print("\nTrigonometric Ufuncs:")
print("np.sin(normalized):\n", sin_data)
print("np.cos(normalized):\n", cos_data)
print("np.tan(normalized):\n", tan_data)
print("np.arcsin(normalized):\n", arcsin_data)
print("np.arccos(normalized):\n", arccos_data)
print("np.arctan(normalized):\n", arctan_data)
print("np.degrees(normalized):\n", degrees_data)
print("np.radians(normalized):\n", radians_data)


# Rounding
round_data = np.round(normalized)
floor_data = np.floor(normalized)
ceil_data = np.ceil(normalized)
trunc_data = np.trunc(normalized)

print("\nRounding Ufuncs:")
print("np.round(normalized):\n", round_data)
print("np.floor(normalized):\n", floor_data)
print("np.ceil(normalized):\n", ceil_data)
print("np.trunc(normalized):\n", trunc_data)

#Comparison & logical ufuncs
high_output = production_all > 20
even_hours_mask = np.array([False, True, False])
even_hours_broadcast = np.broadcast_to(even_hours_mask, (3, 4, 3))

and_mask = np.logical_and(high_output, even_hours_broadcast)
or_mask = np.logical_or(high_output, even_hours_broadcast)
not_mask = np.logical_not(high_output)
xor_mask = np.logical_xor(high_output, even_hours_broadcast)

greater_equal = np.greater_equal(production_all, 15)
less_than = np.less(production_all, 10)

print("\nComparison & Logical Ufuncs:")
print("high_output (production_all > 20):\n", high_output)
print("and_mask (high_output and even_hours_broadcast):\n", and_mask)
print("or_mask (high_output or even_hours_broadcast):\n", or_mask)
print("not_mask (not high_output):\n", not_mask)
print("xor_mask (high_output xor even_hours_broadcast):\n", xor_mask)
print("greater_equal (production_all >= 15):\n", greater_equal)
print("less_than (production_all < 10):\n", less_than)

#Bitwise operations
alerts_farmA = np.array([[1,0,1],[0,0,1],[1,1,0],[0,1,0]])
alerts_farmB = np.array([[1,1,0],[1,0,0],[0,1,1],[1,0,1]])
alerts_farmC = np.array([[0,1,1],[1,1,0],[1,0,0],[0,1,1]])

alerts_all = np.array([alerts_farmA, alerts_farmB, alerts_farmC])
bitwise_and = np.bitwise_and(alerts_all, alerts_all[::-1])
bitwise_or = np.bitwise_or(alerts_all, alerts_all[::-1])
bitwise_not = np.invert(alerts_all)

print("\nBitwise Ufuncs:")
print("alerts_all:\n", alerts_all)
print("bitwise_and:\n", bitwise_and)
print("bitwise_or:\n", bitwise_or)
print("bitwise_not:\n", bitwise_not)

#More arithmetic ufuncs
add_result = np.add(production_all, 2)
sub_result = np.subtract(production_all, 2)
mul_result = np.multiply(production_all, 2)
div_result = np.divide(production_all, 2)
power_result = np.power(production_all, 2)
mod_result = np.mod(production_all, 3)

print("\nMore Arithmetic Ufuncs:")
print("np.add(production_all, 2):\n", add_result)
print("np.subtract(production_all, 2):\n", sub_result)
print("np.multiply(production_all, 2):\n", mul_result)
print("np.divide(production_all, 2):\n", div_result)
print("np.power(production_all, 2):\n", power_result)
print("np.mod(production_all, 3):\n", mod_result)

#Aggregation over ufuncs
sum_exp = np.sum(np.exp(normalized))
mean_sin = np.mean(np.sin(normalized))
print("\nAggregation over ufuncs:")
print("Sum of exp(normalized):", sum_exp)
print("Mean of sin(normalized):", mean_sin)

#8
panel_totals_per_farm = np.sum(production_all, axis=(1,2))
needs_maintenance = np.any(panel_totals_per_farm < 40, axis=0)
print("Panel Totals per Farm:\n", panel_totals_per_farm)
print("Needs Maintenance:\n", needs_maintenance)

#9
overall_total = production_all.sum()
peak_value = np.max(production_all)
peak_index = np.argmax(production_all)
farm_idx, panel_idx, hour_idx = np.unravel_index(peak_index, production_all.shape)
average_per_panel = np.mean(production_all, axis=(0,2))

print("\nOverall total:", overall_total)
print("Peak output value:", peak_value)
print(f"Produced at Farm {farm_idx}, Panel {panel_idx}, Hour {hour_idx}")
print("Average per panel:", average_per_panel)
#----------------------------------------------------------------------------------------

#Reshaping
arr=np.array([1,2,3,4,5,6])
reshaped=arr.reshape(2,3)
print(reshaped)

#Stacking and Splitting
#a.Stacking
a=np.array([1,2])
b=np.array([3,4])
#Vertical Stack
print(np.vstack((a,b)))
#Horizontal Stack
print(np.hstack((a,b)))

#b.Splitting
arr=np.array([1,2,3,4,5,6])
#Splitting into 3 parts
print(np.array_split(arr,3)) #Can also use split

#Advanced Indexing
#a.Boolean Indexing
arr=np.array([1,2,3,4,5])
print(arr[arr>3])
#b.Fancy Indexing
arr=np.array([10,20,30,40])
indices=[0, 2]
print(arr[indices])

#Copy vs View
#View shares memory
arr=np.array([1,2,3])
view=arr.view()
view[0]=10
print(arr)
print(view)
arr=np.array([1,2,3])
#Copy doesnt share memory
copy=arr.copy()
copy[0]=10
print(arr)
print(copy)

#Saving and Loading
#a. Save to a file
arr=np.array([1,2,3])
np.save("array.npy",arr)
#b.Load from a file
loaded_arr=np.load("array.npy")
print(loaded_arr)
#------------------------------------------------------------------------------------------
'''TasksArray Creation
Create a 1D array of numbers from 10 to 50.
Create a 3x3 array of random numbers between 0 and 1.
Array Attributes
Find the shape, size, and data type of the array you created in the previous task.
Basic Operations
Add 5 to every element of a 1D array.
Multiply two 2D arrays element-wise.
Indexing and Slicing
Create a 5x5 array of integers from 1 to 25. Extract:
The first row.
The last column.
A subarray of the first three rows and first two columns.
Aggregation
Create a 10-element array of random integers between 10 and 100. Find:
The maximum value.
The minimum value.
The mean and standard deviation.
Reshaping
Convert a 1D array of numbers from 1 to 12 into a 3x4 matrix.
Broadcasting
Create a 3x3 matrix of ones. Add a 1D array [1, 2, 3] to each row.
Filtering
Create a 1D array of random integers between 1 and 50. Extract all elements that are divisible by 5.
Matrix Multiplication
Create two 2x2 matrices and perform matrix multiplication.
Advanced Indexing
Given a 4x4 array, use fancy indexing to extract the diagonal elements.'''

a=np.array(range(10,51))
b=np.array([[1,0,1],[0,1,1],[1,1,0]])
#1
print("1D: ")
print("Shape: ",a.shape)
print("Size: ",a.size)
print("Data Type: ",a.dtype)
print("2D: ")
print("Shape: ",b.shape)
print("Size: ",b.size)
print("Data Type: ",b.dtype)
#2
c=a+5
d=b*(np.eye(3))
#3
n=np.array(range(1,26))
n=n.reshape((5,5))
print(n[0])
print(n[:,4])
print(n[:3,:2])
#4
np.random.seed(42)
arr=np.random.randint(10,101,10)
print(np.max(arr))
print(np.min(arr))
print(np.mean(arr))
print(np.std(arr))
#6
a2=np.array(range(1,13))
a2.reshape((3,4))
print(a2)
#7
ones=np.ones((3,3),dtype=int)
ones=ones+np.array([1,2,3])
print(ones)
#8
np.random.seed(42)
arr=np.random.randint(1,51,50)
print(arr[arr%5==0])
#9
a=np.array([[1,2],[3,4]])
b=np.array([[5,6],[7,8]])
print(np.dot(a,b))
#10
mat4=np.eye(4)
for i in range(len(mat4)):
  indices=[i,i]
  print(mat4[indices])

#----------------------------------------------------------------------------------------------------------------------