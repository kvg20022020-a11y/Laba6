from sklearn.datasets import load_iris
import numpy as np

# Load the Iris dataset
iris = load_iris()

# Access the data and target
X = iris.data
y = iris.target

# Open file for writing
output_file = "iris_dataset_info.txt"
with open(output_file, 'w', encoding='utf-8') as f:
    # Display dataset information
    f.write("=" * 60 + "\n")
    f.write("IRIS DATASET INFORMATION\n")
    f.write("=" * 60 + "\n")
    f.write(f"\nDataset description:\n")
    f.write(iris.DESCR + "\n\n")
    
    f.write(f"Feature names: {iris.feature_names}\n")
    f.write(f"Target names: {iris.target_names}\n")
    f.write(f"\nData shape: {X.shape}\n")
    f.write(f"Target shape: {y.shape}\n")
    
    f.write(f"\n{'=' * 60}\n")
    f.write("FIRST 10 SAMPLES\n")
    f.write("=" * 60 + "\n")
    for i in range(10):
        f.write(f"\nSample {i+1}:\n")
        f.write(f"  Features: {X[i]}\n")
        f.write(f"  Target: {y[i]} ({iris.target_names[y[i]]})\n")
    
    f.write(f"\n{'=' * 60}\n")
    f.write("BASIC STATISTICS\n")
    f.write("=" * 60 + "\n")
    for i, feature_name in enumerate(iris.feature_names):
        f.write(f"\n{feature_name}:\n")
        f.write(f"  Mean: {np.mean(X[:, i]):.2f}\n")
        f.write(f"  Std:  {np.std(X[:, i]):.2f}\n")
        f.write(f"  Min:  {np.min(X[:, i]):.2f}\n")
        f.write(f"  Max:  {np.max(X[:, i]):.2f}\n")
    
    f.write(f"\n{'=' * 60}\n")
    f.write("CLASS DISTRIBUTION\n")
    f.write("=" * 60 + "\n")
    unique, counts = np.unique(y, return_counts=True)
    for class_id, count in zip(unique, counts):
        f.write(f"{iris.target_names[class_id]}: {count} samples\n")
    
    f.write(f"\n{'=' * 60}\n")
    f.write("ALL SAMPLES\n")
    f.write("=" * 60 + "\n")
    f.write(f"\n{'Sample':<8} {'Sepal L':<10} {'Sepal W':<10} {'Petal L':<10} {'Petal W':<10} {'Class':<15}\n")
    f.write("-" * 70 + "\n")
    for i in range(len(X)):
        f.write(f"{i+1:<8} {X[i][0]:<10.1f} {X[i][1]:<10.1f} {X[i][2]:<10.1f} {X[i][3]:<10.1f} {iris.target_names[y[i]]:<15}\n")

print(f"Dataset information has been saved to '{output_file}'")
print(f"Total samples: {len(X)}")
print(f"Features: {len(iris.feature_names)}")
print(f"Classes: {len(iris.target_names)}")