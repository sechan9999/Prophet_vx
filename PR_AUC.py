# Complete working example: ROC-AUC vs Precision-Recall AUC
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_curve, auc, precision_recall_curve

# 1. Generate imbalanced data (real-world style: 1% positive)
X, y = make_classification(
    n_samples=10000,
    n_features=20,
    n_informative=10,
    n_classes=2,
    weights=[0.99, 0.01],   # Only 1% positive → extreme imbalance!
    random_state=42
)

# 2. Train a simple model
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# 3. Get prediction probabilities
y_proba = model.predict_proba(X_test)[:, 1]   # Probability of positive class

# 4. Calculate ROC Curve & AUC
fpr, tpr, _ = roc_curve(y_test, y_proba)
roc_auc = auc(fpr, tpr)

# 5. Calculate Precision-Recall Curve & AUC
precision, recall, _ = precision_recall_curve(y_test, y_proba)
pr_auc = auc(recall, precision)

# 6. Plot both curves side by side
plt.figure(figsize=(12, 5))

# ROC Curve
plt.subplot(1, 2, 1)
plt.plot(fpr, tpr, color='blue', lw=2, label=f'ROC-AUC = {roc_auc:.3f}')
plt.plot([0, 1], [0, 1], color='gray', linestyle='--', lw=2, label='Random (AUC = 0.50)')
plt.xlim([0.0, 1.0])
plt.ylim([0.0, 1.05])
plt.xlabel('False Positive Rate (1 - Specificity)')
plt.ylabel('True Positive Rate (Recall / Sensitivity)')
plt.title('ROC Curve\n(거짓말 잘하는 지표)')
plt.legend(loc="lower right")
plt.grid(True, alpha=0.3)

# Precision-Recall Curve
plt.subplot(1, 2, 2)
plt.plot(recall, precision, color='red', lw=2, label=f'PR-AUC = {pr_auc:.3f}')
plt.axhline(y=y_test.mean(), color='gray', linestyle='--', lw=2, label=f'Random (PR-AUC ≈ {y_test.mean():.3f})')
plt.xlim([0.0, 1.0])
plt.ylim([0.0, 1.05])
plt.xlabel('Recall (Sensitivity)')
plt.ylabel('Precision')
plt.title('Precision-Recall Curve\n(진짜 실무에서 쓰는 지표)')
plt.legend(loc="lower left")
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.suptitle("ROC-AUC vs Precision-Recall AUC on 1% Positive Data", fontsize=16, y=1.02)
plt.show()

# Print final scores
print(f"ROC-AUC:     {roc_auc:.3f}  ← Looks good but lies in imbalanced data!")
print(f"PR-AUC:      {pr_auc:.3f}  ← The real truth!")
print(f"Positive rate: {y_test.mean():.4f} → Only {int(y_test.sum())} positive cases in test set")