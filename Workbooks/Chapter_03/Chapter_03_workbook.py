# # Work Example 1: Post Field Types
title = "Hello"
views = 12
published = True
image_path = None
print(type(title).__name__)
print(type(views).__name__)
print(type(published).__name__)
print(type(image_path).__name__, "\n")

# # Work Example 2: Post Field Types - Changes
title2 = "Practice Wazzup"
views2 = 12.53
published2 = False
image_path2 = None
print(type(title2).__name__)
print(title2)
print(type(views2).__name__)
print(views2)
print(type(published2).__name__)
print(published2)
print(type(image_path2).__name__)
print(image_path2, "\n")

# # Work Example 1: Size and Precedence of Numeric Types
size_bytes = 1_500_000
size_mb = size_bytes / 1_000_000
print(size_mb)
print(2 + 3 * 4)
print((2 + 3) * 4)
print(23 // 5, 23 % 5, "\n")

# # Work Example 2: Size and Precedence of Numeric Types - Changes.
size_bytes2 = 1_234_133
size_mb2 = size_bytes2 / 1_000_000
print(size_mb2)
print(10 + 3 * 5)
print((10 + 5) * 5)
print(60 // 6, 60 % 5, "\n")

# # Work Example 3: Clean and Preview Text
title = "  My  Story "
clean_title = title.strip()
print(clean_title)
print(clean_title[:5])
print("Go"[:5])
print(f"{clean_title}: {len(clean_title)} characters", "\n")
#String starts in 1, Index starts in 0. 

# # Work Example 3: Clean and Preview Text - Changes
title = "   My First   Changes   "
clean_title = title.strip()
print(clean_title)
print(clean_title[:11])
print("Go"[:15])
print(f"{clean_title}: {len(clean_title)} characters", "\n")

# # Work Example 4: Known-valid Input Conversion.
first = "12"
second = "8"
print(first + second)
total = int(first) + int(second)
print(total)
print(f"{total} posts published", "\n")

# # Work Example 4: Known-valid Input Conversion - Changes.
first = "12"
second = "8"
print(first + second)
total = int(first) + int(second)
print(total)
print(f"{total} posts published", "\n")