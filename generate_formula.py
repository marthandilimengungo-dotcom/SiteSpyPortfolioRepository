import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')

fig = plt.figure(figsize=(4, 1))
fig.text(0.5, 0.5, r"$Total\ Cost = \sum_{i=1}^{n} (Q_i \times P_i) + Overheads$", fontsize=20, ha='center', va='center')
plt.axis('off')
plt.savefig("assets/formula.png", dpi=200, bbox_inches='tight', transparent=True)
plt.close()

print("Done! Check your assets folder for formula.png")