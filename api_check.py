import requests

url = "https://jsonplaceholder.typicode.com/todos"
response = requests.get(url, timeout=10)

# Fail cleanly if the API call did not succeed
if response.status_code != 200:
    print(f"ERROR: API returned {response.status_code}")
    exit(1)

todos = response.json()   # list of dicts

completed = 0
pending = 0

# Loop through first 5 todos and count status
for todo in todos[:5]:
    title = todo["title"]
    done = todo["completed"]
    if done:
        print(f"DONE: {title}")
        completed += 1
    else:
        print(f"PENDING: {title}")
        pending += 1

print(f"\nCompleted: {completed}")
print(f"Pending: {pending}")