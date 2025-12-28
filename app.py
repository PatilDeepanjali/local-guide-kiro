# Temporary local guide prototype using product.md

def local_guide(query):
    if "kay challay" in query.lower():
        return "It means: What is going on?"
    if "jhakaas" in query.lower():
        return "It means: Very good or excellent"
    if "vada pav" in query.lower():
        return "A popular street food in Maharashtra made of potato fritter in a bun"
    if "dhule" in query.lower():    
        return "Dhule is a city in Maharashtra known for its local culture and traditions."
    
    return "This term is commonly used in Dhule city."

print("Dhule Local Guide (type 'exit' to quit)")

while True:
    q = input("Ask something local: ")
    if q.lower() == "exit":
        break
    print("Answer:", local_guide(q))
