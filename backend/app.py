# File backend mẫu đơn giản

stories = [
    {"id": 1, "title": "Truyện mẫu 1", "author": "Tác giả A"},
    {"id": 2, "title": "Truyện mẫu 2", "author": "Tác giả B"},
]


def get_stories():
    return stories


if __name__ == "__main__":
    print("Danh sách truyện:")
    for story in get_stories():
        print(f"- {story['title']} - {story['author']}")
