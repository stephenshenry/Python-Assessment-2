"""Machine Learning with Scikit-Learn - KNN & Naive Bayes"""

import sklearn
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
)


def confirm_installation():
    """a. Confirm scikit-learn is installed and print its version."""
    print("a. scikit-learn version:", sklearn.__version__)


def load_dataset():
    """b. Load the Iris dataset using Pandas and display first 5 rows."""
    iris = load_iris()
    iris_df = pd.DataFrame(iris.data, columns=iris.feature_names)
    iris_df["target"] = iris.target
    print("\nb. First 5 rows of the Iris dataset:")
    print(iris_df.head())
    return iris_df, iris.target_names


def prepare_train_test_data(iris_df):
    """c. Prepare features (X) and labels (y); split into train/test."""
    features = iris_df.drop(columns=["target"])
    labels = iris_df["target"]

    x_train, x_test, y_train, y_test = train_test_split(
        features, labels, test_size=0.2, random_state=42
    )
    print("\nc. Data split into train/test sets:")
    print("   Training samples:", len(x_train))
    print("   Testing samples:", len(x_test))
    return x_train, x_test, y_train, y_test


def run_knn(x_train, x_test, y_train, y_test):
    """d. & e. Instantiate, fit and evaluate a KNN classifier."""
    knn_model = KNeighborsClassifier(n_neighbors=3)
    knn_model.fit(x_train, y_train)
    knn_predictions = knn_model.predict(x_test)

    print("\nd. KNN predictions on test data:", list(knn_predictions))

    knn_accuracy = accuracy_score(y_test, knn_predictions)
    print("\ne. KNN accuracy:", knn_accuracy)
    print("   KNN classification report:")
    print(classification_report(y_test, knn_predictions))

    # f. Mathematics behind KNN (as a comment block).
    # :
    # KNN classifies a new point by finding the 'k' training points
    # closest to it and taking a majority vote of their labels.
    # "Closest" is usually measured with the Euclidean distance
    # between two points p = (p1, p2, ..., pn) and q = (q1, q2, ...,
    # qn):
    #
    #   distance(p, q) = sqrt( (p1-q1)^2 + (p2-q2)^2 + ... + (pn-qn)^2 )
    #
    # Choosing k: a small k (e.g. 1) makes the model sensitive to
    # noise/outliers (overfitting), while a very large k can smooth
    # over real class boundaries (underfitting) and is also slower to
    # compute. A common practical approach is to test several odd
    # values of k (odd avoids tie votes in binary classification) and
    # pick the one with the best cross-validated accuracy. Here we
    # used k=3 as a reasonable, commonly-used starting point.
    # ------------------------------------------------------------

    return knn_model


def run_naive_bayes(x_train, x_test, y_train, y_test):
    """g. & h. Instantiate, fit and evaluate a Naive Bayes classifier."""
    nb_model = GaussianNB()
    nb_model.fit(x_train, y_train)
    nb_predictions = nb_model.predict(x_test)

    print("\ng. Naive Bayes predictions on test data:",
          list(nb_predictions))

    nb_accuracy = accuracy_score(y_test, nb_predictions)
    print("\nh. Naive Bayes accuracy:", nb_accuracy)
    print("   Naive Bayes confusion matrix:")
    print(confusion_matrix(y_test, nb_predictions))

    # i. Mathematics behind Naive Bayes (comment).
    # :
    # Naive Bayes is based on Bayes' theorem, which relates the probability of a class C given some observed features X to the probability of those features given the class:
    #
    #   P(C | X) = ( P(X | C) * P(C) ) / P(X)
    #
    # where P(C) is the prior probability of class C, P(X | C) is the likelihood of observing features X within class C, and P(X) is
    # the overall probability of X (a normalising constant, the same for every class, so it can be ignored when comparing classes).
    #
    # The "naive" part of the name comes from the class-conditionaL independence assumption: each feature is assumed to contribute
    # independently to the probability of the class, given the class,
    # i.e. P(X | C) = P(x1 | C) * P(x2 | C) * ... * P(xn | C). 
    # This assumption rarely holds perfectly in real data, but it makes thE model fast to train and often still gives useful predictions.
    # GaussianNB additionally assumes each feature's likelihood withiN a class follows a normal (Gaussian) distribution.
    # ______

    return nb_model


def main():
    confirm_installation()
    iris_df, target_names = load_dataset()
    x_train, x_test, y_train, y_test = prepare_train_test_data(iris_df)
    run_knn(x_train, x_test, y_train, y_test)
    run_naive_bayes(x_train, x_test, y_train, y_test)
    print("\nTarget classes:", list(target_names))


if __name__ == "__main__":
    main()
