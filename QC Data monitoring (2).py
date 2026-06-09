import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
qc_values = [100 , 102 , 98 , 105 , 110 , 95 , 99 , 101]
df =pd.DataFrame({
    "Day": range(1, len(qc_values) + 1),
    "QC": qc_values
})
print("\n-----QC Data-----")
print(df)
mean = np.mean(qc_values)
sd = np.std(qc_values)
print("\nMean:" , round(mean , 2))
print("SD:" , round(sd, 2))
plt.plot(df["Day"], df["QC"], marker= 'o')
plt.axhline(mean)
plt.axhline(mean + sd)
plt.axhline(mean - sd)
plt.axhline(mean + 2 * sd)
plt.axhline(mean  - 2 *sd)
plt.axhline(mean + 3* sd)
plt.axhline(mean - 3 * sd)
plt.title("Levvy-Jennings Chart")
plt.xlabel("Day")
plt.ylabel("QC Value")
plt.savefig("lj_chart.png")
plt.show()
print("\n-----QC Alerts -----")
for i in range(len(qc_values)):
    if qc_values[i] < mean -2 * sd or qc_values[i] < mean -2 * sd:
        print("Warning at Day", i + 1)
        if qc_values[i] > mean + 3* sd or qc_values[i] < mean - 3 * sd:
            print("Critical at Day", i + 1)
