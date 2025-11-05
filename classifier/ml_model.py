import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

class IrisClassifier:
    def __init__(self):
        # Load the iris dataset
        self.iris = load_iris()
        self.X = self.iris.data
        self.y = self.iris.target
        self.target_names = self.iris.target_names
        
        # Split the data
        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            self.X, self.y, test_size=0.25, random_state=42)
        
        # Initialize the model
        self.model = None
        self.accuracy = 0
        
    def train(self, n_neighbors=5):
        # Train the KNN model
        self.model = KNeighborsClassifier(n_neighbors=n_neighbors)
        self.model.fit(self.X_train, self.y_train)
        
        # Calculate accuracy
        y_pred = self.model.predict(self.X_test)
        self.accuracy = accuracy_score(self.y_test, y_pred)
        
        return self.accuracy
    
    def find_best_k(self, k_range=range(1, 31)):
        best_k = 1
        best_accuracy = 0
        
        for k in k_range:
            model = KNeighborsClassifier(n_neighbors=k)
            model.fit(self.X_train, self.y_train)
            y_pred = model.predict(self.X_test)
            accuracy = accuracy_score(self.y_test, y_pred)
            
            if accuracy > best_accuracy:
                best_accuracy = accuracy
                best_k = k
        
        # Train the model with the best k
        self.train(n_neighbors=best_k)
        
        return best_k, self.accuracy
    
    def predict(self, features):
        if self.model is None:
            self.find_best_k()
            
        # Convert input to numpy array and reshape
        features = np.array(features).reshape(1, -1)
        
        # Make prediction
        prediction_idx = self.model.predict(features)[0]
        
        # Return the species name
        return self.target_names[prediction_idx]

# Instantiate and train the classifier
iris_classifier = IrisClassifier()
best_k, accuracy = iris_classifier.find_best_k()
print(f"Best k: {best_k}, Accuracy: {accuracy:.4f}") 