
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from sklearn.metrics.pairwise import cosine_similarity
import random

# Download required NLTK data (only needs to be done once)
try:
    nltk.data.find('sentiment/vader_lexicon')
except LookupError:
    nltk.download('vader_lexicon')

# Sample music data (title, artist, genre, mood vector)
music_data = [
    {"title": "Happy Song", "artist": "Artist A", "genre": "Pop", "mood": [0.8, 0.2, 0.1]},  # Happy
    {"title": "Sad Ballad", "artist": "Artist B", "genre": "Classical", "mood": [0.1, 0.7, 0.2]},  # Sad
    {"title": "Energetic Rock", "artist": "Artist C", "genre": "Rock", "mood": [0.3, 0.3, 0.6]},  # Energetic
    {"title": "Calm Piano", "artist": "Artist D", "genre": "Classical", "mood": [0.2, 0.6, 0.2]},  # Calm
    {"title": "Upbeat Pop", "artist": "Artist E", "genre": "Pop", "mood": [0.7, 0.3, 0.1]},  # Upbeat
    {"title": "Melancholy Tune", "artist": "Artist F", "genre": "Indie", "mood": [0.1, 0.8, 0.1]},  # Melancholy
    {"title": "Driving Beat", "artist": "Artist G", "genre": "Electronic", "mood": [0.4, 0.2, 0.7]},  # Driving
    {"title": "Relaxing Ambient", "artist": "Artist H", "genre": "Ambient", "mood": [0.1, 0.5, 0.4]},  # Relaxing
    {"title": "Joyful Anthem", "artist": "Artist I", "genre": "Pop", "mood": [0.9, 0.1, 0.0]},  # Joyful
    {"title": "Pensive Song", "artist": "Artist J", "genre": "Folk", "mood": [0.2, 0.7, 0.1]}   # Pensive
]

def analyze_sentiment(text):
    """Analyzes the sentiment of the input text using VADER."""
    sid = SentimentIntensityAnalyzer()
    scores = sid.polarity_scores(text)
    # Map VADER scores to a mood vector (positive, negative, neutral)
    return [scores['pos'], scores['neg'], scores['neu']]

def generate_playlist(text, music_data, playlist_size=5):
    """Generates a playlist based on the sentiment of the text."""
    sentiment_vector = analyze_sentiment(text)
    
    # Calculate cosine similarity between sentiment vector and music mood vectors
    similarities = []
    for song in music_data:
        similarity = cosine_similarity([sentiment_vector], [song['mood']])[0][0]
        similarities.append((song, similarity))
    
    # Sort songs by similarity in descending order
    similarities.sort(key=lambda x: x[1], reverse=True)
    
    # Select the top 'playlist_size' songs
    playlist = [song_data[0] for song_data in similarities[:playlist_size]]
    
    return playlist

# Example usage:
user_text = "I am feeling very happy and excited today! The sun is shining and everything is going well."
playlist = generate_playlist(user_text, music_data)

print("Generated Playlist:")
for song in playlist:
    print(f"- {song['title']} by {song['artist']} ({song['genre']})")

user_text_2 = "I am feeling down and a bit sad. It's a rainy day."
playlist_2 = generate_playlist(user_text_2, music_data)

print("\nGenerated Playlist for a Sad Mood:")
for song in playlist_2:
    print(f"- {song['title']} by {song['artist']} ({song['genre']})")