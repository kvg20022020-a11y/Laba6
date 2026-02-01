from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import numpy as np
import matplotlib.pyplot as plt

# Завантаження даних Iris
iris = load_iris()
X = iris.data
y = iris.target

# Нормалізація даних
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Створення файлу для результатів
output_file = "iris_kmeans_clustering.txt"

with open(output_file, 'w', encoding='utf-8') as f:
    f.write("=" * 80 + "\n")
    f.write("КЛАСТЕРИЗАЦІЯ IRIS DATASET МЕТОДОМ K-MEANS\n")
    f.write("=" * 80 + "\n\n")
    
    # Вибір кількості кластерів (користувач або авто)
    f.write("АНАЛІЗ ОПТИМАЛЬНОЇ КІЛЬКОСТІ КЛАСТЕРІВ\n")
    f.write("-" * 80 + "\n\n")

    inertias = []
    K_range = range(2, 11)

    for k in K_range:
        kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
        kmeans.fit(X_scaled)
        inertias.append(kmeans.inertia_)
        f.write(f"K = {k}: Inertia (сума квадратів відстаней) = {kmeans.inertia_:.4f}\n")

    def choose_k_elbow(inertias_list, k_values):
        if len(inertias_list) < 3:
            return k_values[0]
        second_diff = []
        for i in range(1, len(inertias_list) - 1):
            sd = inertias_list[i - 1] - 2 * inertias_list[i] + inertias_list[i + 1]
            second_diff.append(sd)
        best_index = int(np.argmax(second_diff)) + 1
        return k_values[best_index]

    while True:
        user_input = input("Вкажіть кількість кластерів (2-10) або 0 для авто: ").strip()
        try:
            k_choice = int(user_input)
        except ValueError:
            print("Некоректне значення. Спробуйте ще раз.")
            continue

        if k_choice == 0:
            n_clusters = choose_k_elbow(inertias, list(K_range))
            print(f"Автовибір: K = {n_clusters}")
            break
        if 2 <= k_choice <= 10:
            n_clusters = k_choice
            break

        print("Кількість кластерів має бути в діапазоні 2-10 або 0 для авто.")

    # Основна кластеризація з обраним K
    f.write("\n" + "=" * 80 + "\n")
    f.write(f"КЛАСТЕРИЗАЦІЯ З K={n_clusters}\n")
    f.write("=" * 80 + "\n\n")
    kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
    cluster_labels = kmeans.fit_predict(X_scaled)
    
    # Центри кластерів
    f.write("ЦЕНТРИ КЛАСТЕРІВ (НОРМАЛІЗОВАНІ ДАНІ)\n")
    f.write("-" * 80 + "\n")
    f.write(f"{'Кластер':<10} {'Sepal L':<15} {'Sepal W':<15} {'Petal L':<15} {'Petal W':<15}\n")
    f.write("-" * 80 + "\n")
    for i, center in enumerate(kmeans.cluster_centers_):
        f.write(f"{i:<10} {center[0]:<15.4f} {center[1]:<15.4f} {center[2]:<15.4f} {center[3]:<15.4f}\n")
    
    # Повернення центрів до оригінального масштабу
    centers_original = scaler.inverse_transform(kmeans.cluster_centers_)
    
    f.write("\n\nЦЕНТРИ КЛАСТЕРІВ (ОРИГІНАЛЬНИЙ МАСШТАБ)\n")
    f.write("-" * 80 + "\n")
    f.write(f"{'Кластер':<10} {'Sepal L':<15} {'Sepal W':<15} {'Petal L':<15} {'Petal W':<15}\n")
    f.write("-" * 80 + "\n")
    for i, center in enumerate(centers_original):
        f.write(f"{i:<10} {center[0]:<15.4f} {center[1]:<15.4f} {center[2]:<15.4f} {center[3]:<15.4f}\n")
    
    # Статистика кластерів
    f.write("\n\nСТАТИСТИКА КЛАСТЕРІВ\n")
    f.write("-" * 80 + "\n")
    f.write(f"{'Кластер':<10} {'Розмір':<10} {'Інерція':<15}\n")
    f.write("-" * 80 + "\n")
    
    for i in range(n_clusters):
        cluster_size = np.sum(cluster_labels == i)
        f.write(f"{i:<10} {cluster_size:<10} {'-':<15}\n")
    
    f.write(f"\nЗагальна інерція: {kmeans.inertia_:.4f}\n")
    f.write(f"Кількість ітерацій: {kmeans.n_iter_}\n")
    
    # Порівняння з реальними класами
    f.write("\n\n" + "=" * 80 + "\n")
    f.write("ПОРІВНЯННЯ З РЕАЛЬНИМИ КЛАСАМИ\n")
    f.write("=" * 80 + "\n\n")
    
    # Матриця відповідності
    f.write("МАТРИЦЯ ВІДПОВІДНОСТІ (рядки - реальні класи, стовпці - кластери)\n")
    f.write("-" * 80 + "\n")
    f.write(f"{'Клас':<15} {'Кластер 0':<15} {'Кластер 1':<15} {'Кластер 2':<15}\n")
    f.write("-" * 80 + "\n")
    
    for i, class_name in enumerate(iris.target_names):
        counts = [np.sum((y == i) & (cluster_labels == j)) for j in range(n_clusters)]
        f.write(f"{class_name:<15} {counts[0]:<15} {counts[1]:<15} {counts[2]:<15}\n")
    
    # Детальна інформація про перші 20 зразків
    f.write("\n\n" + "=" * 80 + "\n")
    f.write("ПЕРШІ 20 ЗРАЗКІВ З ПРИЗНАЧЕНИМИ КЛАСТЕРАМИ\n")
    f.write("=" * 80 + "\n")
    f.write(f"{'№':<5} {'Sepal L':<10} {'Sepal W':<10} {'Petal L':<10} {'Petal W':<10} "
            f"{'Реальний клас':<15} {'Кластер':<10}\n")
    f.write("-" * 80 + "\n")
    
    for i in range(20):
        f.write(f"{i+1:<5} {X[i][0]:<10.2f} {X[i][1]:<10.2f} {X[i][2]:<10.2f} {X[i][3]:<10.2f} "
                f"{iris.target_names[y[i]]:<15} {cluster_labels[i]:<10}\n")
    
    # Всі зразки
    f.write("\n\n" + "=" * 80 + "\n")
    f.write("ВСІ ЗРАЗКИ З КЛАСТЕРАМИ\n")
    f.write("=" * 80 + "\n")
    f.write(f"{'№':<5} {'Sepal L':<10} {'Sepal W':<10} {'Petal L':<10} {'Petal W':<10} "
            f"{'Реальний клас':<15} {'Кластер':<10}\n")
    f.write("-" * 80 + "\n")
    
    for i in range(len(X)):
        f.write(f"{i+1:<5} {X[i][0]:<10.2f} {X[i][1]:<10.2f} {X[i][2]:<10.2f} {X[i][3]:<10.2f} "
                f"{iris.target_names[y[i]]:<15} {cluster_labels[i]:<10}\n")
    
    # Висновки
    f.write("\n\n" + "=" * 80 + "\n")
    f.write("ВИСНОВКИ\n")
    f.write("=" * 80 + "\n\n")
    f.write("Алгоритм k-means успішно розділив дані Iris на 3 кластери.\n")
    f.write("Кожен кластер приблизно відповідає одному з трьох видів ірисів:\n")
    f.write("  - Iris Setosa\n")
    f.write("  - Iris Versicolor\n")
    f.write("  - Iris Virginica\n\n")
    f.write("Центри кластерів показують типові значення ознак для кожної групи.\n")

# Візуалізація методу ліктя (Elbow Method)
plt.figure(figsize=(10, 5))
plt.subplot(1, 2, 1)
plt.plot(list(K_range), inertias, 'bo-')
plt.xlabel('Кількість кластерів (K)')
plt.ylabel('Інерція (сума квадратів відстаней)')
plt.title('Метод ліктя для визначення оптимального K')
plt.grid(True)

# Візуалізація кластерів (2D проекція на перші 2 ознаки)
plt.subplot(1, 2, 2)
scatter = plt.scatter(X[:, 0], X[:, 1], c=cluster_labels, cmap='viridis', s=50, alpha=0.6)
plt.scatter(centers_original[:, 0], centers_original[:, 1], c='red', s=200, alpha=0.8, 
            marker='X', edgecolors='black', linewidths=2, label='Центри')
plt.xlabel(iris.feature_names[0])
plt.ylabel(iris.feature_names[1])
plt.title('K-means кластеризація (Sepal length vs Sepal width)')
plt.legend()
plt.colorbar(scatter, label='Кластер')

plt.tight_layout()
plt.savefig('iris_kmeans_visualization.png', dpi=300, bbox_inches='tight')

print(f"✓ Кластеризацію виконано успішно!")
print(f"✓ Результати збережено у файл: {output_file}")
print(f"✓ Візуалізацію збережено у файл: iris_kmeans_visualization.png")
print(f"\nОсновні результати:")
print(f"  Кількість кластерів: {n_clusters}")
print(f"  Загальна інерція: {kmeans.inertia_:.4f}")
print(f"  Кількість ітерацій: {kmeans.n_iter_}")
print(f"\nЦентри кластерів (оригінальний масштаб):")
for i, center in enumerate(centers_original):
    print(f"  Кластер {i}: Sepal L={center[0]:.2f}, Sepal W={center[1]:.2f}, "
          f"Petal L={center[2]:.2f}, Petal W={center[3]:.2f}")
