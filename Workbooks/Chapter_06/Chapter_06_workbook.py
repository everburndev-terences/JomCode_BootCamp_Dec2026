# Practice 01: Number Each Post

titles = ["Hello", "Launch"]
for number, title in enumerate(titles, start=1):
    print(f"{number}, {title}", "\n")

# Practice 02: Filter and Transform

posts = [{"title": "Hello", "views": 2}, {"title": "Launch", "views": 12}]
popular = [p["title"].upper() for p in posts if p["views"] >= 10]
print(popular, "\n")

# Practice 03: A Bounded while Loop 

attempt = 0
while attempt < 3:
    attempt += 1
    print(f"Attempt {attempt}", "\n")

# Practice 04: Totals and Early Exit.

views = [3, 0, 7]
total = 0
for value in views:
    total += value
print(total)
for value in views:
    if value == 0:
        print("Unviewed post found")
        break