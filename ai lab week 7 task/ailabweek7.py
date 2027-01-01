#py -3.12 ailabweek7.py to run this code
graph = {
    "Helpdesk": ["Registration", "IT Support"],
    "Registration": ["Helpdesk", "Accounts"],
    "IT Support": ["Helpdesk", "Library"],
    "Accounts": ["Registration", "Examination"],
    "Library": ["IT Support", "Examination"],
    "Examination": ["Accounts", "Library"]
}
def clean_text(query):
    query = query.lower()
    words = query.split()
    return words
def find_service(words):
    text = " ".join(words)
    if "registration" in text or "admission" in text:
        return "Registration"
    elif "fee" in text or "payment" in text or "accounts" in text:
        return "Accounts"
    elif "computer" in text or "internet" in text or "technical" in text:
        return "IT Support"
    elif "book" in text or "library" in text:
        return "Library"
    elif "exam" in text or "result" in text:
        return "Examination"
    else:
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
        print("Thank you for using Campus Helpdesk!")
        break
    words = clean_text(query)
    service = find_service(words)
    if service is None:
        print("Please contact the university helpdesk.")
        continue
    route = bfs("Helpdesk", service)
    print("\nIdentified Service:", service)
    print("Route:", " -> ".join(route))
    print("Guidance: Please visit the", service, "department.")