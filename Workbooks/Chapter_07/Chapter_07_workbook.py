# Practice Example 1: A Reusable Preview.

def preview(text, limit=5):
    return text.strip()[:limit]

print(preview(" Hello world"))
print(preview(" Hello world", limit=8), "\n")

# Practice Example 2: Return Several results.

def clean_fields(title, body):
    return title.strip(), body.strip()

title, body = clean_fields(" Hi ", " Welcome ")
print(title)
print(body, "\n")

# Practice Example 3: Local Scope.

title = "Outside"
def label():
    title = "Inside"
    return title

print(label())
print(title, "\n")

# Practice Example 4: Guard Clauses.

def can_edit(user_id, author_id):
    if user_id is None:
        return False
    return user_id == author_id

print(can_edit(None, "a"))
print(can_edit("a", "a"))