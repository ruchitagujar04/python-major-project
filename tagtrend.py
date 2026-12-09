
# Case Study 86: TagTrend - Hashtag Trend Counter


import re

# Sample social media posts
posts = [
    "Learning Python is fun! #Python #Coding #AI",
    "Artificial Intelligence is growing #AI #Technology",
    "I love coding #Python #Coding",
    "New technology trends #Technology #AI",
    "Programming makes life easier #Coding #Programming",
    "Explore the world of AI #AI #Innovation",
    "Python is beginner friendly #Python #Learning",
    "Technology is changing the world #Technology",
    "Keep learning every day #Learning #Motivation",
    "Innovation starts with ideas #Innovation #Future"
]


def count_hashtags(posts):
    """
    Extract hashtags from posts and count their frequency.
    Hashtags are counted without considering uppercase/lowercase.
    """

    hashtag_count = {}

    for post in posts:

        # Validate input
        if not isinstance(post, str):
            raise ValueError("All posts must be strings.")

        # Extract hashtags
        hashtags = re.findall(r"#([A-Za-z0-9_]+)", post)

        for tag in hashtags:
            tag = tag.lower()

            if tag in hashtag_count:
                hashtag_count[tag] += 1
            else:
                hashtag_count[tag] = 1

    return hashtag_count


def sort_dictionary(hashtag_count):
    """
    Sort dictionary alphabetically.
    """
    return dict(sorted(hashtag_count.items()))


def display_results(hashtag_count):
    """
    Display top 5 hashtags and hashtags used once.
    """

    ranked_hashtags = sorted(
        hashtag_count.items(),
        key=lambda item: (-item[1], item[0])
    )

    print("\n--- TOP 5 TRENDING HASHTAGS ---")

    for tag, count in ranked_hashtags[:5]:
        print(f"#{tag} : {count}")

    print("\n--- HASHTAGS USED ONLY ONCE ---")

    single_use = [
        tag for tag, count in ranked_hashtags
        if count == 1
    ]

    if single_use:
        for tag in single_use:
            print(f"#{tag}")
    else:
        print("No single-use hashtags found.")


# ==========================
# TASK 1
# ==========================

print("TAGTREND - HASHTAG TREND COUNTER")

counts = count_hashtags(posts)

print("\nTotal Unique Hashtags:", len(counts))

print("\nOriginal Dictionary:")
print(counts)

display_results(counts)

# ==========================
# TASK 2
# ==========================

print("\n--- ALPHABETICALLY SORTED DICTIONARY ---")

sorted_counts = sort_dictionary(counts)

for tag, count in sorted_counts.items():
    print(f"#{tag} : {count}")

# ==========================
# TASK 3 - TESTING
# ==========================

print("\n========== TESTING ==========")

# Test 1: Typical Input
print("\nTEST 1: Typical Input")

typical_posts = [
    "Hello #Python #AI",
    "Learning #Python",
    "Welcome to #AI",
    "Love #Coding"
]

print(count_hashtags(typical_posts))

# Test 2: Boundary Input
print("\nTEST 2: Boundary Input")

boundary_posts = [
    "#Python!!!"
]

print(count_hashtags(boundary_posts))

# Test 3: Invalid Input
print("\nTEST 3: Invalid Input")

invalid_posts = [
    "Hello #Python",
    123,
    "#AI"
]

try:
    print(count_hashtags(invalid_posts))

except ValueError as error:
    print("Error:", error)

print("\nProgram Executed Successfully!")
