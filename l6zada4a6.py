from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
import numpy as np
import matplotlib.pyplot as plt


def forel_clustering(X, radius):
    remaining = set(range(len(X)))
    centers = []
    clusters = []

    while remaining:
        current_index = next(iter(remaining))
        center = X[current_index]

        while True:
            distances = np.linalg.norm(X[list(remaining)] - center, axis=1)
            in_sphere_indices = [idx for idx, d in zip(remaining, distances) if d <= radius]

            if not in_sphere_indices:
                in_sphere_indices = [current_index]

            new_center = np.mean(X[in_sphere_indices], axis=0)

            if np.allclose(new_center, center, atol=1e-6):
                break

            center = new_center

        centers.append(center)
        clusters.append(in_sphere_indices)
        for idx in in_sphere_indices:
            remaining.remove(idx)

    return centers, clusters


# Load Iris dataset
iris = load_iris()
X = iris.data

# Normalize data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Choose radius
distances = np.linalg.norm(X_scaled[:, None, :] - X_scaled[None, :, :], axis=2)
np.fill_diagonal(distances, np.inf)
k = 5
nearest = np.sort(distances, axis=1)[:, k - 1]
recommended_min = float(np.percentile(nearest, 10))
recommended_max = float(np.percentile(nearest, 90))

print(
    f"Рекомендований діапазон радіуса (R) за 5-м сусідом: "
    f"{recommended_min:.4f} – {recommended_max:.4f}"
)

while True:
    user_input = input(
        "Вкажіть радіус (наприклад 0.8) або введіть 0 для авто: "
    ).strip()

    try:
        r_choice = float(user_input)
    except ValueError:
        print("Некоректне значення. Спробуйте ще раз.")
        continue

    if r_choice == 0:
        radius = float(np.mean(nearest))
        print(f"Автовибір радіуса: {radius:.4f}")
        break

    if r_choice > 0:
        radius = r_choice
        break

    print("Радіус має бути > 0 або 0 для авто.")

# Run FOREL clustering
centers_scaled, clusters = forel_clustering(X_scaled, radius)
centers_original = scaler.inverse_transform(np.array(centers_scaled))

# Save results
output_file = "iris_forel_clustering.txt"

with open(output_file, "w", encoding="utf-8") as f:
    f.write("=" * 80 + "\n")
    f.write("КЛАСТЕРИЗАЦІЯ IRIS DATASET МЕТОДОМ FOREL\n")
    f.write("=" * 80 + "\n\n")
    f.write(f"Радіус R = {radius:.4f}\n")
    f.write(f"Кількість кластерів: {len(clusters)}\n\n")

    f.write("ЦЕНТРИ КЛАСТЕРІВ (НОРМАЛІЗОВАНІ ДАНІ)\n")
    f.write("-" * 80 + "\n")
    f.write(f"{'Кластер':<10} {'Sepal L':<15} {'Sepal W':<15} {'Petal L':<15} {'Petal W':<15}\n")
    f.write("-" * 80 + "\n")
    for i, center in enumerate(centers_scaled):
        f.write(f"{i:<10} {center[0]:<15.4f} {center[1]:<15.4f} {center[2]:<15.4f} {center[3]:<15.4f}\n")

    f.write("\nЦЕНТРИ КЛАСТЕРІВ (ОРИГІНАЛЬНИЙ МАСШТАБ)\n")
    f.write("-" * 80 + "\n")
    f.write(f"{'Кластер':<10} {'Sepal L':<15} {'Sepal W':<15} {'Petal L':<15} {'Petal W':<15}\n")
    f.write("-" * 80 + "\n")
    for i, center in enumerate(centers_original):
        f.write(f"{i:<10} {center[0]:<15.4f} {center[1]:<15.4f} {center[2]:<15.4f} {center[3]:<15.4f}\n")

    f.write("\nРОЗМІРИ КЛАСТЕРІВ\n")
    f.write("-" * 80 + "\n")
    f.write(f"{'Кластер':<10} {'Розмір':<10}\n")
    f.write("-" * 80 + "\n")
    for i, cluster in enumerate(clusters):
        f.write(f"{i:<10} {len(cluster):<10}\n")

    f.write("\nПЕРШІ 20 ЗРАЗКІВ З КЛАСТЕРАМИ\n")
    f.write("-" * 80 + "\n")
    f.write(f"{'№':<5} {'Sepal L':<10} {'Sepal W':<10} {'Petal L':<10} {'Petal W':<10} {'Кластер':<10}\n")
    f.write("-" * 80 + "\n")

    labels = np.full(len(X), -1, dtype=int)
    for cluster_id, cluster_indices in enumerate(clusters):
        for idx in cluster_indices:
            labels[idx] = cluster_id

    for i in range(20):
        f.write(f"{i+1:<5} {X[i][0]:<10.2f} {X[i][1]:<10.2f} {X[i][2]:<10.2f} {X[i][3]:<10.2f} {labels[i]:<10}\n")

    f.write("\nВСІ ЗРАЗКИ З КЛАСТЕРАМИ\n")
    f.write("-" * 80 + "\n")
    f.write(f"{'№':<5} {'Sepal L':<10} {'Sepal W':<10} {'Petal L':<10} {'Petal W':<10} {'Кластер':<10}\n")
    f.write("-" * 80 + "\n")
    for i in range(len(X)):
        f.write(f"{i+1:<5} {X[i][0]:<10.2f} {X[i][1]:<10.2f} {X[i][2]:<10.2f} {X[i][3]:<10.2f} {labels[i]:<10}\n")

# Analisa впливу радіуса на кількість кластерів
radius_range = np.linspace(recommended_min, recommended_max, 15)
cluster_counts = []

for r in radius_range:
    _, temp_clusters = forel_clustering(X_scaled, r)
    cluster_counts.append(len(temp_clusters))

# Візуалізація результатів
plt.figure(figsize=(14, 5))

# Графік 1: Залежність кількості кластерів від радіуса
plt.subplot(1, 2, 1)
plt.plot(radius_range, cluster_counts, 'go-', linewidth=2, markersize=8)
plt.axvline(x=radius, color='r', linestyle='--', linewidth=2, label=f'Обраний радіус (R={radius:.4f})')
plt.axhline(y=len(clusters), color='r', linestyle='--', linewidth=1, alpha=0.5)
plt.xlabel('Радіус (R)', fontsize=12)
plt.ylabel('Кількість кластерів', fontsize=12)
plt.title('Вплив радіуса на кількість кластерів (FOREL)', fontsize=12)
plt.grid(True, alpha=0.3)
plt.legend()

# Графік 2: Візуалізація кластерів у 2D (перші 2 ознаки)
plt.subplot(1, 2, 2)
scatter = plt.scatter(X[:, 0], X[:, 1], c=labels, cmap='tab20' if len(clusters) <= 20 else 'hsv', 
                     s=80, alpha=0.6, edgecolors='black', linewidth=0.5)
plt.scatter(centers_original[:, 0], centers_original[:, 1], c='red', s=300, alpha=0.9, 
            marker='*', edgecolors='darkred', linewidths=2, label='Центри кластерів', zorder=5)
plt.xlabel(iris.feature_names[0], fontsize=12)
plt.ylabel(iris.feature_names[1], fontsize=12)
plt.title('FOREL кластеризація\n(Sepal length vs Sepal width)', fontsize=12)
plt.legend(fontsize=10)
if len(clusters) <= 20:
    plt.colorbar(scatter, label='Кластер')

plt.tight_layout()
plt.savefig('iris_forel_visualization.png', dpi=300, bbox_inches='tight')
print("✓ Візуалізацію збережено у файл: iris_forel_visualization.png")

print("✓ FOREL кластеризацію виконано успішно!")
print(f"✓ Результати збережено у файл: {output_file}")
print(f"✓ Кількість кластерів: {len(clusters)}")
print("✓ Центри кластерів (оригінальний масштаб):")
for i, center in enumerate(centers_original):
    print(f"  Кластер {i}: Sepal L={center[0]:.2f}, Sepal W={center[1]:.2f}, Petal L={center[2]:.2f}, Petal W={center[3]:.2f}")
