"""YouTube upload utility."""

import os
from pathlib import Path
from typing import Optional
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

from config.settings import settings
from src.models.content import VideoMetadata


class YouTubeUploader:
    """Utility for uploading videos to YouTube."""

    SCOPES = ['https://www.googleapis.com/auth/youtube.upload']

    def __init__(self):
        """Initialize the YouTube uploader."""
        self.credentials = None
        self.youtube = None

    def authenticate(self, credentials_file: Optional[Path] = None):
        """Authenticate with YouTube API.

        Args:
            credentials_file: Path to OAuth credentials JSON file
        """
        if credentials_file is None:
            credentials_file = Path("credentials.json")

        flow = InstalledAppFlow.from_client_secrets_file(
            str(credentials_file),
            self.SCOPES
        )
        self.credentials = flow.run_local_server(port=0)

        self.youtube = build('youtube', 'v3', credentials=self.credentials)

    def upload_video(
        self,
        video_path: Path,
        metadata: VideoMetadata
    ) -> str:
        """Upload a video to YouTube.

        Args:
            video_path: Path to video file
            metadata: Video metadata

        Returns:
            Video ID of uploaded video
        """
        if not self.youtube:
            raise RuntimeError("Must authenticate before uploading")

        body = {
            'snippet': {
                'title': metadata.title,
                'description': metadata.description,
                'tags': metadata.tags,
                'categoryId': metadata.category or '22',  # Default to People & Blogs
                'defaultLanguage': metadata.language
            },
            'status': {
                'privacyStatus': metadata.privacy,
                'selfDeclaredMadeForKids': False
            }
        }

        if metadata.scheduled_publish:
            body['status']['publishAt'] = metadata.scheduled_publish.isoformat()

        media = MediaFileUpload(
            str(video_path),
            chunksize=-1,
            resumable=True,
            mimetype='video/mp4'
        )

        request = self.youtube.videos().insert(
            part=','.join(body.keys()),
            body=body,
            media_body=media
        )

        response = None
        while response is None:
            status, response = request.next_chunk()
            if status:
                print(f"Upload progress: {int(status.progress() * 100)}%")

        video_id = response['id']
        print(f"Video uploaded successfully! ID: {video_id}")
        print(f"URL: https://www.youtube.com/watch?v={video_id}")

        return video_id
