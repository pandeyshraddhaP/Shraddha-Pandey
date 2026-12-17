import html
# Full stack demo: database + back end + front end requests
import sqlite3

# Database layer: a real SQL database (in memory)
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE participant (id INTEGER PRIMARY KEY, first_name TEXT NOT NULL)")

# Back end layer: validates input, talks to the database, builds a response
def handle_request(method, path, form):
    if method == "POST" and path == "/register":
        name = form.get("name", "").strip()
        if not name:                                   # validation
            return 400, "<p>Please enter a name.</p>"
        safe = html.escape(name)                       # stops injected HTML or scripts
        db.execute("INSERT INTO participant (first_name) VALUES (?)", (name,))  # prepared statement
        db.commit()
        return 200, f"<p>Thanks, {safe}! You are registered.</p>"
    return 404, "<p>Page not found.</p>"

# Front end layer: the browser would send these requests
for form in [{"name": "shraddha"}, {"name": "prince"}, {"name": "<script>alert('hack')</script>"}]:
    status, body = handle_request("POST", "/register", form)
    print(f"Request: {form}\n  Response {status}: {body}\n")

print("Rows saved in the database:", db.execute("SELECT * FROM participant").fetchall())