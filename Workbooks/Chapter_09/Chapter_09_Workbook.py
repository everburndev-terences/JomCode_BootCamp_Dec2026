# Practice Example 1 - Handle a Known conversion Error.

def parse_count(text):
    try:
        return int(text)
    except ValueError:
        return None

print(parse_count("12"))
print(parse_count("twelve"), "\n")

# # try = is a keyword that defines a block of code to be executed while 
# catching any exceptions (errors) that may occur within it.

# # # ============================ # # # 
# Practice Example 2 - Raise A Useful Error

def clean_title(text):
    title = text.strip()
    if not title:
        raise ValueError("Title is required")
    return title

try:
    clean_title("    ")
except ValueError as error:
    print(error, "\n")

# Practice Example 3 - Boundary Assertions

def allowed_size(size):
    return 0 < size <= 5 * 1024 * 1024

assert not allowed_size(0)
assert allowed_size(5 * 1024 * 1024)
assert not allowed_size(5 * 1024 * 1024 + 1)
print("3 checks passed")

# Practice Example 4 - Inspect Intermediate Values

raw = "  Hello  "
cleaned = raw.strip()
print(repr(raw), len(raw))
print(repr(cleaned), len(cleaned))
assert len(cleaned) == 5 