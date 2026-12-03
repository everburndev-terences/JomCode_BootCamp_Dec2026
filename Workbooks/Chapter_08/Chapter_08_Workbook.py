#Practice Example 1: Import a Standard Module

from pathlib import Path
path = Path("posts") / "draft.json"
print(path.name)
print(path.suffix, "\n")

#Practice Example 2: A Class and An Instance

class Post:
    def __init__(self, title: str):
        self.title = title.strip()
    def preview(self) -> str:
        return self.title[:5]

post = Post(" Hello world ")
print(post.preview(), "\n")

#Practice Example 3: Annotations and Option Value

def image_label(path: str | None) -> str:
    return "No image" if path is None else path

print(image_label(None))
print(image_label("a/photo.png"), "\n")

#Practice Example 4: Qualified Names and Entry Points

import json
def main():
    print(json.dumps({"ok": True}))

if __name__ == "__main__":
    main()