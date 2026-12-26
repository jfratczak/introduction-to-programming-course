# Lab 09 · How noisy is POMM?
# Run from the Lab09 folder:  python pomm_noise.py
# Write each step under its comment. Run after every step.

# ---------------------------------------------------------------- In class

# Step 1. Import NumPy and Matplotlib. Read columns 2, 8 and 10 with np.loadtxt.
#         Print the shape and the first three rows.
import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt("data/POMM.NA.tenv3", skiprows=1, usecols=(2, 8, 10))
print("shape:", data.shape) 
print(data[:3]) 
# Step 2. Make year, east_mm and north_mm from the three columns.
year = data[:, 0]
east_mm = data[:,1] * 1000
north_mm = data[:,2] *1000
# Step 3. Keep the days before the earthquake (year < 2004.742).
#         Make t and east. Print how many days, and the first and last year.
mask = year < 2004.742
t = year[mask]
east = east_mm[mask]
print("first and last year", t[0], t[-1])
# Step 4. Plot east against t. Save results/east_raw.png.
plt.plot(t, east, ".", markersize=2)
plt.xlabel("years")
plt.ylabel("east position")
plt.title("East position over the years")
plt.savefig("results/east_raw.png")
plt.close()            
# Step 5. Fit a straight line with np.polyfit. Print slope and intercept.
slope, intercept = np.polyfit(t, east, 1)
print("Slope:", slope)
print("Inercept [mm]", intercept)



# Step 6. Make trend and residual. Plot the residual. Save results/east_residual.png.
trend = slope * t + intercept
residual = east - trend
plt.plot(t, residual, ".", markersize=2)
plt.xlabel("years")
plt.ylabel("east position")
plt.title("East position over the years")
plt.axhline(0, color="black")
plt.savefig("results/east_residual.png")
plt.close()
# Step 7. Print the standard deviation of east and of residual.
print("Standard deviation of east", np.std(east))
print("Standard deviation of residual:", np.std(residual))

# Step 8. Add assert checks for the slope and the residual standard deviation.


# ---------------------------------------------------------------- Homework

# H1. Write detrend(t, x) and test it on hand-worked examples.
def detrend(t, x):
    t = np.array(t)
    x = np.array(x)
    slope, intercept = np.polyfit(t, x, 1)
    residual = x - (slope * t + intercept)
    return slope, intercept, residual

slope, intercept, residual = detrend(np.array([0, 1, 2]), np.array([1, 3, 5]))
assert np.isclose(slope, 2.0)
assert np.isclose(intercept, 1.0)
assert np.all(np.abs(residual) < 1e-9)

slope, intercept, residual = detrend(np.array([0, 1, 2]), np.array([1, 4, 5]))
assert np.abs(np.std(residual) - 0.4714) < 0.0001

# H2. Detrend the North component with your function. Save results/north_residual.png.
north = north_mm[mask]
slope_n, intercept_n, residual_n = detrend(t, north)

print("North slope:", slope_n)
print("North raw std:", np.std(north))
print("North detrended std:", np.std(residual_n))

plt.plot(t, residual_n, ".", markersize=2)
plt.xlabel("years")
plt.ylabel("north residual")
plt.title("North residual over the years")
plt.axhline(0, color="black")
plt.savefig("results/north_residual.png")
plt.close()

# H3. Divide the Lab 07 offsets by your standard deviations.
print("East ratio:", 37.706 / np.std(residual))
print("North ratio:", 10.535 / np.std(residual_n))

# H4. Read data/CRBT.NA.tenv3 and keep the days from 2005.0 onward. Detrend east and north
#     with your function. Plot both residuals. Save results/crbt_residual.png.
data_c = np.loadtxt("data/CRBT.NA.tenv3", usecols=(2, 8, 10), skiprows=1)
print("CRBT shape:", data_c.shape)

year_c = data_c[:, 0]
east_c_mm = data_c[:, 1] * 1000
north_c_mm = data_c[:, 2] * 1000

after = year_c >= 2005.0
print("Days after 2005:", after.sum())

tc = year_c[after]
east_c = east_c_mm[after]
north_c = north_c_mm[after]
print("First and last tc:", tc[0], tc[-1])

slope_ce, intercept_ce, res_ce = detrend(tc, east_c)
slope_cn, intercept_cn, res_cn = detrend(tc, north_c)

print("CRBT East:", slope_ce, np.std(east_c), np.std(res_ce))
print("CRBT North:", slope_cn, np.std(north_c), np.std(res_cn))

plt.plot(tc, res_ce, ".", markersize=2, label="east")
plt.plot(tc, res_cn, ".", markersize=2, label="north")
plt.axhline(0, color="black")
plt.xlabel("years")
plt.ylabel("residual (mm)")
plt.title("CRBT residuals after 2005")
plt.legend()
plt.savefig("results/crbt_residual.png")
plt.close()

assert np.abs(slope_ce - (-26.878)) < 0.01
assert np.abs(slope_cn - 34.763) < 0.01
assert np.abs(np.std(res_ce) - 2.486) < 0.01
assert np.abs(np.std(res_cn) - 2.842) < 0.01
print("CRBT checks passed.")