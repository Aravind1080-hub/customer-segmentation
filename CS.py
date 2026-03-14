#import libraries
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# uploading dataset
file_type=input("select file( excel, csv, json):")
new_file=input("enter you file:")
try:
   if file_type=="excel":
      data=pd.read_excel(new_file)
   elif file_type=="json":
      data=pd.read_json(new_file)
   elif file_type=="csv":
      data=pd.read_csv(new_file)
   else:
      print("unsupported file error")
      exit()
except:
   print("File not found, please check the file path")
   exit()

data=data.drop(["CustomerID", "Genre","Age"],axis=1)
print(data)

# elbow method
wcss=[]
for i in range(1,11):
    model=KMeans(n_clusters=i, random_state=42)
    model.fit(data)
    wcss.append(model.inertia_)
# visualisation
plt.plot(range(1,11), wcss)
plt.title("Clusters")
plt.xlabel("No. of clusters ")
plt.ylabel("WCSS")
plt.show()
# kemans model
model=KMeans(n_clusters=3, random_state=42)
model.fit_predict(data)
labels=model.labels_
centroids=model.cluster_centers_
print(labels)
print(centroids)
# visualisation
plt.scatter(data.iloc[:,0],data.iloc[:,1], c=labels)
plt.scatter(centroids[:,0], centroids[:,1], marker='X', s=200)
plt.title("Customer Segmentation")
plt.xlabel("Annual income")
plt.ylabel("Spending score")
plt.show()


segment={
    0:"Careful customers",
    1:"impulsive customers",
    2:"Budget customers",
    3:"VIP customers"
}
# adding cluster & segments columns to the dataset
data["cluster"]=labels
data["segment"]=data["cluster"].map(segment)
print(data.to_string())
