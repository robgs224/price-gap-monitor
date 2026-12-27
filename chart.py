import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("pairs_history.csv", parse_dates=["time"])

for pair, rows in data.groupby("pair"):
    plt.plot(rows["time"], rows["net"], marker="o", label=pair)

plt.axhline(0, color="black", linewidth=1)   # break-even line
plt.title("Profit or loss after fees, per 100 sets")
plt.ylabel("Dollars")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.savefig("chart.png")
plt.show()