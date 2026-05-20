posts = [
"Just finished my work out! #fitness #gym #motivation #healthy",
"Beautiful sunset today #nature #photography #sunset #peaceful",
"New recipe tried today #cooking #food #healthy #delicious",
"Weekend vibes #weekend #relaxation #peaceful #family",
"Morning jog completed #fitness #running #motivation #morning",
"Family dinner was amazing #family #food #weekend #love"
]
post_hashtags = []
all_hashtags = []
for post in posts:
    tags = [word[1:] for word in post.split() if word.startswith("#")]
    post_hashtags.append(set(tags))
    all_hashtags.extend(tags)
unique_hashtags = set(all_hashtags)
hashtag_count = {}
for tag in all_hashtags:
    hashtag_count[tag] = hashtag_count.get(tag, 0) + 1
trending = {}
for tag, count in hashtag_count.items():
    if count >= 2:
        trending[tag] = count
unique_per_post = []
for tags in post_hashtags:
    unique_tags = set()
    
    for tag in tags:
        if hashtag_count[tag] == 1:
            unique_tags.add(tag)
    
    unique_per_post.append(unique_tags)
top_trending = sorted(hashtag_count.items(),
                      key=lambda x: x[1],
                      reverse=True)[:3]
print("Social Media Hashtag Analytics:\n")
print("All Unique Hashtags Found:", len(unique_hashtags))
print()
print(unique_hashtags)
print("\nTrending Hashtags (appearing in 2+ posts):")
for tag, count in trending.items():
    print(f"#{tag} - {count} posts")
print("\nPost-Specific Unique Hashtags:")
for i, tags in enumerate(unique_per_post, start=1):
    print(f"Post {i}: {tags}")
print("\nTop 3 Trending Hashtags:")
for i, (tag, count) in enumerate(top_trending, start=1):
    print(f"{i}. #{tag} ({count} occurrences)")