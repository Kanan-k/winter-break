
posts = []

while True:

    post = input("Enter post (or exit): ")

    if post == "exit":
        break

    hashtags = post.split()

    for tag in hashtags:
        if tag.startswith("#"):
            posts.append(tag.lower())

    # Count hashtags
    count = {}

    for tag in posts:
        if tag in count:
            count[tag] = count[tag] + 1
        else:
            count[tag] = 1

    print("\nTrending Hashtags:")

    for tag in count:
        print(tag, ":", count[tag])

