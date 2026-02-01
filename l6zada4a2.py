from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler, MinMaxScaler
import numpy as np

# Load the Iris dataset
iris = load_iris()
X = iris.data
y = iris.target

# Create output file
output_file = "iris_normalized_data.txt"

with open(output_file, 'w', encoding='utf-8') as f:
    f.write("=" * 80 + "\n")
    f.write("НОРМАЛІЗАЦІЯ ДАНИХ IRIS DATASET\n")
    f.write("=" * 80 + "\n\n")
    
    # Original data statistics
    f.write("ОРИГІНАЛЬНІ ДАНІ - СТАТИСТИКА\n")
    f.write("-" * 80 + "\n")
    f.write(f"{'Ознака':<25} {'Mean':<12} {'Std':<12} {'Min':<12} {'Max':<12}\n")
    f.write("-" * 80 + "\n")
    for i, feature_name in enumerate(iris.feature_names):
        f.write(f"{feature_name:<25} {np.mean(X[:, i]):<12.4f} {np.std(X[:, i]):<12.4f} "
                f"{np.min(X[:, i]):<12.4f} {np.max(X[:, i]):<12.4f}\n")
    
    # Method 1: StandardScaler (Z-score normalization)
    f.write("\n" + "=" * 80 + "\n")
    f.write("МЕТОД 1: СТАНДАРТИЗАЦІЯ (Z-SCORE NORMALIZATION)\n")
    f.write("=" * 80 + "\n")
    f.write("Формула: z = (x - mean) / std\n")
    f.write("Результат: mean = 0, std = 1\n\n")
    
    scaler_standard = StandardScaler()
    X_standard = scaler_standard.fit_transform(X)
    
    f.write("СТАТИСТИКА ПІСЛЯ СТАНДАРТИЗАЦІЇ\n")
    f.write("-" * 80 + "\n")
    f.write(f"{'Ознака':<25} {'Mean':<12} {'Std':<12} {'Min':<12} {'Max':<12}\n")
    f.write("-" * 80 + "\n")
    for i, feature_name in enumerate(iris.feature_names):
        f.write(f"{feature_name:<25} {np.mean(X_standard[:, i]):<12.4f} {np.std(X_standard[:, i]):<12.4f} "
                f"{np.min(X_standard[:, i]):<12.4f} {np.max(X_standard[:, i]):<12.4f}\n")
    
    f.write("\nПЕРШІ 10 ЗРАЗКІВ (СТАНДАРТИЗОВАНІ)\n")
    f.write("-" * 80 + "\n")
    f.write(f"{'№':<5} {'Sepal L':<12} {'Sepal W':<12} {'Petal L':<12} {'Petal W':<12} {'Class':<12}\n")
    f.write("-" * 80 + "\n")
    for i in range(10):
        f.write(f"{i+1:<5} {X_standard[i][0]:<12.4f} {X_standard[i][1]:<12.4f} "
                f"{X_standard[i][2]:<12.4f} {X_standard[i][3]:<12.4f} {iris.target_names[y[i]]:<12}\n")
    
    # Method 2: MinMaxScaler (Normalization to [0, 1])
    f.write("\n" + "=" * 80 + "\n")
    f.write("МЕТОД 2: MIN-MAX НОРМАЛІЗАЦІЯ\n")
    f.write("=" * 80 + "\n")
    f.write("Формула: x_norm = (x - min) / (max - min)\n")
    f.write("Результат: значення в діапазоні [0, 1]\n\n")
    
    scaler_minmax = MinMaxScaler()
    X_minmax = scaler_minmax.fit_transform(X)
    
    f.write("СТАТИСТИКА ПІСЛЯ MIN-MAX НОРМАЛІЗАЦІЇ\n")
    f.write("-" * 80 + "\n")
    f.write(f"{'Ознака':<25} {'Mean':<12} {'Std':<12} {'Min':<12} {'Max':<12}\n")
    f.write("-" * 80 + "\n")
    for i, feature_name in enumerate(iris.feature_names):
        f.write(f"{feature_name:<25} {np.mean(X_minmax[:, i]):<12.4f} {np.std(X_minmax[:, i]):<12.4f} "
                f"{np.min(X_minmax[:, i]):<12.4f} {np.max(X_minmax[:, i]):<12.4f}\n")
    
    f.write("\nПЕРШІ 10 ЗРАЗКІВ (MIN-MAX НОРМАЛІЗОВАНІ)\n")
    f.write("-" * 80 + "\n")
    f.write(f"{'№':<5} {'Sepal L':<12} {'Sepal W':<12} {'Petal L':<12} {'Petal W':<12} {'Class':<12}\n")
    f.write("-" * 80 + "\n")
    for i in range(10):
        f.write(f"{i+1:<5} {X_minmax[i][0]:<12.4f} {X_minmax[i][1]:<12.4f} "
                f"{X_minmax[i][2]:<12.4f} {X_minmax[i][3]:<12.4f} {iris.target_names[y[i]]:<12}\n")
    
    # Save all normalized data
    f.write("\n" + "=" * 80 + "\n")
    f.write("ВСІ ЗРАЗКИ - СТАНДАРТИЗОВАНІ ДАНІ\n")
    f.write("=" * 80 + "\n")
    f.write(f"{'№':<5} {'Sepal L':<12} {'Sepal W':<12} {'Petal L':<12} {'Petal W':<12} {'Class':<12}\n")
    f.write("-" * 80 + "\n")
    for i in range(len(X_standard)):
        f.write(f"{i+1:<5} {X_standard[i][0]:<12.4f} {X_standard[i][1]:<12.4f} "
                f"{X_standard[i][2]:<12.4f} {X_standard[i][3]:<12.4f} {iris.target_names[y[i]]:<12}\n")
    
    f.write("\n" + "=" * 80 + "\n")
    f.write("ВСІ ЗРАЗКИ - MIN-MAX НОРМАЛІЗОВАНІ ДАНІ\n")
    f.write("=" * 80 + "\n")
    f.write(f"{'№':<5} {'Sepal L':<12} {'Sepal W':<12} {'Petal L':<12} {'Petal W':<12} {'Class':<12}\n")
    f.write("-" * 80 + "\n")
    for i in range(len(X_minmax)):
        f.write(f"{i+1:<5} {X_minmax[i][0]:<12.4f} {X_minmax[i][1]:<12.4f} "
                f"{X_minmax[i][2]:<12.4f} {X_minmax[i][3]:<12.4f} {iris.target_names[y[i]]:<12}\n")
    
    # Comparison
    f.write("\n" + "=" * 80 + "\n")
    f.write("ПОРІВНЯННЯ МЕТОДІВ НОРМАЛІЗАЦІЇ\n")
    f.write("=" * 80 + "\n\n")
    f.write("StandardScaler (Z-score):\n")
    f.write("  + Зберігає форму розподілу\n")
    f.write("  + Не обмежує діапазон значень\n")
    f.write("  + Краще для алгоритмів, що використовують відстані (k-means)\n")
    f.write("  - Може мати викиди за межами [-3, 3]\n\n")
    f.write("MinMaxScaler:\n")
    f.write("  + Обмежує значення до діапазону [0, 1]\n")
    f.write("  + Зберігає нульові значення\n")
    f.write("  + Корисно для нейронних мереж\n")
    f.write("  - Чутливий до викидів\n")

print(f"Нормалізація завершена!")
print(f"Результати збережено у файл: {output_file}")
print(f"\nМетоди нормалізації:")
print(f"1. StandardScaler (Z-score): mean=0, std=1")
print(f"2. MinMaxScaler: діапазон [0, 1]")
print(f"\nФорма даних: {X.shape}")
print(f"Форма стандартизованих даних: {X_standard.shape}")
print(f"Форма min-max нормалізованих даних: {X_minmax.shape}")
