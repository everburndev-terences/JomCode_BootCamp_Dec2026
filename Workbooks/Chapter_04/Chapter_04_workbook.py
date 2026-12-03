# Work Example 1 - Title Length Rules
title = "  Hello  ".strip()
valid = 1 <= len(title) <= 10
if valid:
    print("Ready", "\n")
else: 
    print("Check the Title", "\n")

# Work Example 2 - Choose One Status
views = 25
if views == 0:
    label = "New"
elif views < 100:
    label = "Growing"
else:
    label = "Popular"
print(label, "\n")

# Work Example 3 - Ownership Decision
signed_in = True
user_id = "user-a"
author_id = "user-b"
can_edit = signed_in and user_id == author_id
print(can_edit, "\n")
print(not signed_in, "\n")

# Work Example 4 - Missing and Empty Values
image_path = None
if image_path is None:
    print("No image")
title = ""
if not title:
    print("Blank title")
print(image_path == title, "\n")