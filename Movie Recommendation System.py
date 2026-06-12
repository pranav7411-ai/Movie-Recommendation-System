movies = {
    "Action": ["Avengers", "John Wick", "Mad Max"],
    "Comedy": ["The Mask", "Mr. Bean", "Home Alone"],
    "Horror": ["The Conjuring", "Insidious", "Annabelle"],
    "Sci-Fi": ["Interstellar", "Inception", "The Matrix"]
}

print("=== Movie Recommendation System ===")
print("Available Genres:")
print("Action, Comedy, Horror, Sci-Fi")

genre = input("Enter your favorite genre: ")

if genre in movies:
    print("\nRecommended Movies:")
    
    for movie in movies[genre]:
        print("-", movie)

else:
    print("Sorry, genre not found.")