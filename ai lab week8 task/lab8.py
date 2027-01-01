# py -3.12 lab8.py to run this code
services = {
    "Registration": {
        "keywords": ["registration", "admission", "enrollment"],
        "response": "Please visit the Registration Office."
    },

    "Library": {
        "keywords": ["library", "book", "books"],
        "response": "Please visit the University Library."
    },

    "Accounts": {
        "keywords": ["fee", "payment", "accounts"],
        "response": "Please visit the Accounts Department."
    },

    "IT Support": {
        "keywords": ["computer", "internet", "technical"],
        "response": "Please visit the IT Support Department."
    },

    "Examination": {
        "keywords": ["exam", "examination", "result"],
        "response": "Please visit the Examination Department."
    }
}
graph = {
    "Helpdesk": ["Registration", "Library"],
    "Registration": ["Helpdesk", "Accounts"],
    "Library": ["Helpdesk", "IT Support"],
    "Accounts": ["Registration", "Examination"],
    "IT Support": ["Library", "Examination"],
    "Examination": ["Accounts", "IT Support"]
}
def clean_text(query):
    query = query.lower()
    query = query.replace("?", "").replace(".", "").replace(",", "")
    words = query.split()
    return words
def find_service(words):
    for service in services:
        for keyword in services[service]["keywords"]:
            if keyword in words:
                return service
    return None
def bfs(start, goal):
    queue = [[start]]
    visited = []
    while queue:
        path = queue.pop(0)
        node = path[-1]
        if node == goal:
            return path
        if node not in visited:
            visited.append(node)
            for neighbor in graph[node]:
                if neighbor not in visited:
                    new_path = path + [neighbor]
                    queue.append(new_path)
    return None
while True:
    query = input("\nEnter your question (type exit to stop): ")
    if query.lower() == "exit":
        print("Thank you for using Student Campus Guide!")
        break
    words = clean_text(query)
    service = find_service(words)
    if service is None:
        print("Sorry! Service not found.")
        print("Please contact the university helpdesk.")
    else:
        route = bfs("Helpdesk", service)
        print("\nIdentified Service:", service)
        print("Route:", " -> ".join(route))
        print("Response:", services[service]["response"])