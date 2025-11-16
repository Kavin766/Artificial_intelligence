# Simplified Naive Bayes Example

# Dataset
X = [
    [1.0, 2.0],
    [2.0, 1.0],
    [3.0, 5.0],
    [4.0, 4.0],
    [5.0, 5.0]
]
y = [0, 0, 1, 1, 1]  # 0 = Class A, 1 = Class B

# Train-test split
X_train, X_test = X[:4], X[4:]
y_train, y_test = y[:4], y[4:]

# Count class occurrences
def count_classes(y):
    classes = {}
    for label in y:
        classes[label] = classes.get(label, 0) + 1
    return classes

# Calculate mean and variance for each class
def mean_variance(X, y):
    stats = {}
    for xi, label in zip(X, y):
        if label not in stats:
            stats[label] = {'sum': [0, 0], 'count': 0}
        stats[label]['sum'][0] += xi[0]
        stats[label]['sum'][1] += xi[1]
        stats[label]['count'] += 1

    # Compute mean and fixed variance (simplified)
    for label in stats:
        c = stats[label]['count']
        stats[label]['mean'] = [s / c for s in stats[label]['sum']]
        stats[label]['var'] = [0.1, 0.1]
    return stats

# Prediction using simplified Gaussian Naive Bayes
def predict(X_test, stats):
    preds = []
    for x in X_test:
        probs = {}
        for label, values in stats.items():
            probs[label] = 1
            for i in range(len(x)):
                mean = values['mean'][i]
                var = values['var'][i]
                # Simplified probability (constant part)
                probs[label] *= (1 / (2.506628 * var ** 0.5))
        preds.append(max(probs, key=probs.get))
    return preds

# Run model
classes = count_classes(y_train)
mean_var = mean_variance(X_train, y_train)
predictions = predict(X_test, mean_var)

# Output
print("Predictions:", predictions)
print("Actual:", y_test)
accuracy = sum(p == a for p, a in zip(predictions, y_test)) / len(y_test)
print("Accuracy:", accuracy)