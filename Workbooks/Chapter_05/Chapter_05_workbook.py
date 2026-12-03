# Practice Example 1: A List of Titles.

titles = ["Hello", "Learning"]
titles.append("Launch")
print(titles[0])
print(titles[-1])
print(len(titles), "\n")

# Practice Example 2: A Post Dictionary. 
post = {"id": "p1", "title": "Hello"}
post["title"] = "Updated"
print(post["title"])
print(post.get("image_path"))
print("title" in post, "\n")

# Practice Example 3: Tuples and Unique Authors.

dimensions = (640, 480)
width, height = dimensions
authors = {"Ada", "Lin", "Ada"}
print(width, height)
print(sorted(authors), "\n")

# Practice Example 4: Copies and Shared References

post = {"title": "Original"}
alias = post
copy = post.copy()
alias["title"] = "Changed"
print(post["title"])
print(copy["title"])
