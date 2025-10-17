"""
Main entry point for Profilator - YouTube Comment Extractor
"""

import ssl
import streamlit as st
import os
from googleapiclient.discovery import build
import datetime
import urllib3

# Désactiver complètement la vérification SSL (solution temporaire)
ssl._create_default_https_context = ssl._create_unverified_context
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# API Keys
YOUTUBE_API_KEY = os.getenv('YOUTUBE_API_KEY')

def search_youtube_videos(query, max_results=20):
    """Search YouTube for videos based on query"""
    youtube = build('youtube', 'v3', developerKey=YOUTUBE_API_KEY)

    request = youtube.search().list(
        part='snippet',
        q=query,
        type='video',
        order='relevance',
        maxResults=max_results
    )
    response = request.execute()
    return response['items']

def get_video_comments(video_id):
    """Get comments for a specific video"""
    youtube = build('youtube', 'v3', developerKey=YOUTUBE_API_KEY)

    comments = []
    try:
        request = youtube.commentThreads().list(
            part='snippet',
            videoId=video_id,
            maxResults=100  # Max per request
        )
        response = request.execute()

        for item in response['items']:
            comment = item['snippet']['topLevelComment']['snippet']['textDisplay']
            # Filtrer les commentaires non pertinents
            if len(comment.strip()) > 10 and not comment.lower().startswith(('http', 'www', 'subscribe')):
                comments.append(comment)

    except Exception as e:
        st.warning(f"Impossible de récupérer les commentaires pour la vidéo {video_id}: {str(e)}")

    return comments

def save_comments_to_file(comments, filename):
    """Save comments to a text file"""
    with open(filename, 'w', encoding='utf-8') as f:
        for comment in comments:
            f.write(comment + '\n\n')

def main():
    st.title("🔍 Extracteur de Commentaires YouTube - Profilator")
    st.write("Entrez un terme de recherche pour extraire les commentaires YouTube et les sauvegarder dans un fichier texte.")

    # Input field
    query = st.text_input("Terme de recherche:", value="robot tondeuse")

    if st.button("Extraire les commentaires"):
        if not YOUTUBE_API_KEY:
            st.error("Veuillez configurer votre clé API YouTube dans le fichier .env")
            return

        with st.spinner("Recherche des vidéos YouTube..."):
            videos = search_youtube_videos(query)

        st.success(f"Trouvé {len(videos)} vidéos")

        all_comments = []
        progress_bar = st.progress(0)

        for i, video in enumerate(videos):
            st.write(f"Extraction des commentaires de: {video['snippet']['title']}")
            video_id = video['id']['videoId']
            comments = get_video_comments(video_id)
            all_comments.extend(comments)
            progress_bar.progress((i + 1) / len(videos))

        # Save comments to file
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"comments_{query.replace(' ', '_')}_{timestamp}.txt"
        save_comments_to_file(all_comments, filename)

        st.success(f"Commentaires sauvegardés dans {filename} ({len(all_comments)} commentaires extraits)")

        # Download button for comments file
        with open(filename, 'r', encoding='utf-8') as f:
            st.download_button(
                label="Télécharger le fichier des commentaires",
                data=f,
                file_name=filename,
                mime="text/plain"
            )

if __name__ == "__main__":
    main()
