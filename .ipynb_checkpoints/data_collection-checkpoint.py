import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
import json

# Spotify API credentials
client_id = 'f072475ae1ce4268839a583eff725919'
client_secret = '2cac8ae6fe53400a8c7c4cea61bfa435'

# Set up Spotipy with client credentials
client_credentials_manager = SpotifyClientCredentials(client_id=client_id, client_secret=client_secret)
sp = spotipy.Spotify(client_credentials_manager=client_credentials_manager)

# Dictionary of mood to playlist IDs
playlists = {
    'happy': '4XCCOQSZcfqMGPlnC5C1JS',
    'sad': '4gyertnXGs2sSeUWOAKUP2',
    'energetic': '3mSm688yR6UeaAJNf93Ydr',
    'calm': '4kOdiP5gbzocwxQ8s2UTOF',
    'depressed': '0vOQFJSQlHFxLrVLEd8X8N',
    'romantic': '3QjPAfUKDHcVTbcUmIHFb3',
    'motivated': '2hsKF6y5YnFdXS1T80cYjg',
    'party': '2lenzXFw5pRrd0C4QnpuNB'
}

# Function to get recommendations from a playlist
def get_recommendations(playlist_id):
    results = sp.playlist_tracks(playlist_id)
    recommendations = []
    for item in results['items']:
        track = item['track']
        recommendations.append({
            'id': track['id'],
            'name': track['name'],
            'artist': ', '.join([artist['name'] for artist in track['artists']]),
            'album': track['album']['name'],
            'duration': track['duration_ms'],
            'release_date': track['album']['release_date']
        })
    return recommendations

# Collect data for each mood
all_recommendations = {}
for mood, playlist_id in playlists.items():
    print(f'Collecting recommendations for mood: {mood}')
    recommendations = get_recommendations(playlist_id)
    all_recommendations[mood] = recommendations

# Save collected data to a JSON file
with open('recommendations.json', 'w') as f:
    json.dump(all_recommendations, f, indent=4)

print('Data collection complete. Recommendations saved to recommendations.json')
