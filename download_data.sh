#!/bin/bash

# Data Download Script
# Downloads datasets and creates CSV files in the data folder

# Create data directory
mkdir -p data
echo "Created data directory"

# Download Titanic dataset
echo "Downloading titanic.csv..."
curl -s "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv" -o data/titanic.csv
echo "Downloaded titanic.csv"

# Download Iris dataset
echo "Downloading iris.csv..."
curl -s "https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data" | \
sed '1i sepal_length,sepal_width,petal_length,petal_width,class' > data/iris.csv
echo "Downloaded iris.csv"

# Download Boston Housing dataset
echo "Downloading boston_housing.csv..."
curl -s "https://archive.ics.uci.edu/ml/machine-learning-databases/housing/housing.data" | \
sed '1i CRIM,ZN,INDUS,CHAS,NOX,RM,AGE,DIS,RAD,TAX,PTRATIO,B,LSTAT,MEDV' > data/boston_housing.csv
echo "Downloaded boston_housing.csv"

echo ""
echo "All datasets downloaded successfully!"
echo "Files saved in the 'data' folder:"
echo "- titanic.csv"
echo "- iris.csv"
echo "- boston_housing.csv"