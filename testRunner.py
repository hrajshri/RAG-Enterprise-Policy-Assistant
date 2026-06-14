from qdrant_client import QdrantClient

client = QdrantClient(path="./qdrant_data")
# print collection name 
print(client.get_collections())

#print number of points in collection
count = client.count(
    collection_name="hr_policies"
)
print(count)