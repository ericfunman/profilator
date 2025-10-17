import ssl
import os
from googleapiclient.discovery import build
from dotenv import load_dotenv
import httplib2

# Désactiver complètement la vérification SSL
ssl._create_default_https_context = ssl._create_unverified_context

# Créer un http client qui ignore les certificats SSL
http = httplib2.Http(disable_ssl_certificate_validation=True)

# Charger les variables d'environnement
load_dotenv()
YOUTUBE_API_KEY = os.getenv('YOUTUBE_API_KEY')

print("🔍 Test de l'API YouTube avec contournement SSL avancé...")

if not YOUTUBE_API_KEY:
    print("❌ Clé API YouTube non trouvée")
    exit(1)

try:
    youtube = build('youtube', 'v3', developerKey=YOUTUBE_API_KEY, http=http)
    request = youtube.search().list(
        part='snippet',
        q='robot tondeuse',
        type='video',
        maxResults=1
    )
    response = request.execute()

    print("✅ SUCCÈS: API YouTube fonctionne!")
    print(f"📹 Trouvé {len(response['items'])} vidéo(s)")

    if response['items']:
        video = response['items'][0]
        print(f"🎬 Titre: {video['snippet']['title']}")
        print(f"📺 Chaîne: {video['snippet']['channelTitle']}")
        print(f"🆔 Video ID: {video['id']['videoId']}")

except Exception as e:
    print(f"❌ ERREUR: {str(e)}")
    print("💡 Vérifiez que votre clé API YouTube est valide et active")