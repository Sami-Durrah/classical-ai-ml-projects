import networkx as nx

# Initialize directed graph for semantic relations
G = nx.DiGraph()

#Nodes
#note: if node already exists, it gets updated 
# Company
G.add_node("Company", type="Organization", name="OnlineStore Inc.")

# Product categories
categories = ["Electronics", "Clothing", "Home & Kitchen"]
for category in categories:
    G.add_node(category, type="Category", name=category)

# Products
products = {
    "Smartphone": {"category": "Electronics", "price": 599},
    "Laptop": {"category": "Electronics", "price": 999},
    "T-Shirt": {"category": "Clothing", "price": 20},
    "Blender": {"category": "Home & Kitchen", "price": 49}
}

for product, attributes in products.items():
    G.add_node(product, type="Product", name=product, price=attributes["price"])

# Customers
customers = ["Alice", "Bob"]
for customer in customers:
    G.add_node(customer, type="Customer", name=customer)

# Orders
orders = ["Order1", "Order2"]
for order in orders:
    G.add_node(order, type="Order", id=order)

# --- Edges ---
# Company sells products
for product in products:
    G.add_edge("Company", product, relation="sells")

# Products belong to categories
for product, attributes in products.items():
    G.add_edge(product, attributes["category"], relation="belongs_to")

# Customers purchase orders
G.add_edge("Alice", "Order1", relation="placed")
G.add_edge("Bob", "Order2", relation="placed")

# Orders contain products
G.add_edge("Order1", "Smartphone", relation="contains")
G.add_edge("Order1", "T-Shirt", relation="contains")
G.add_edge("Order2", "Laptop", relation="contains")
G.add_edge("Order2", "Blender", relation="contains")

# Customers purchase products via orders
G.add_edge("Order1", "Smartphone", relation="purchased")
G.add_edge("Order1", "T-Shirt", relation="purchased")
G.add_edge("Order2", "Laptop", relation="purchased")
G.add_edge("Order2", "Blender", relation="purchased")

# Additional semantic relations (optional)
# e.g., Product features
G.add_node("Wireless", type="Feature")
G.add_node("4K", type="Feature")
G.add_edge("Smartphone", "Wireless", relation="has_feature")
G.add_edge("Laptop", "4K", relation="has_feature")

# delete a node
#note: when deleting a node, all edges connected to it are removed
G_demo = G.copy()  # demo on a copy, so "Alice" stays in G for the recommendation below
G_demo.remove_node("Alice")


# --- Visualization (optional) ---
# You can visualize the network using matplotlib
import matplotlib.pyplot as plt

pos = nx.spring_layout(G)
labels = {node: G.nodes[node]['name'] if 'name' in G.nodes[node] else node for node in G.nodes()}
edge_labels = {(u, v): G.edges[u, v]['relation'] for u, v in G.edges()}

plt.figure(figsize=(12,8))
nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=2000, font_size=10, arrows=True)
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_color='red')

plt.title("Semantic Network of Online Store")
plt.show()



#Example tasks
#Recommendation system: Predict which product a customer is likely to buy.
#Fraud detection: Predict if an order is fraudulent based on relationships.
#Product classification: Predict product categories using relationships and features.

#AI models like GNNs / convert knowledge graph to a json file and use it in machine learning / use Node2Vec to convert KG into embeddings 
from node2vec import Node2Vec

# Assume G is your NetworkX graph
node2vec = Node2Vec(G, dimensions=64, walk_length=10, num_walks=100, workers=2)
model = node2vec.fit(window=5, min_count=1)

# Get embedding vector for a node
embedding = model.wv['Smartphone']  # 64-dim vector
print(embedding[:10])  # first 10 dimensions

# Recommendation of products using cosine similarity between nodes embeddings 
from sklearn.metrics.pairwise import cosine_similarity

# Embeddings
customer_emb = model.wv['Alice']
product_emb = model.wv['Laptop']

# Similarity (how likely Alice is to buy Laptop)
sim = cosine_similarity([customer_emb], [product_emb])
print(sim)
