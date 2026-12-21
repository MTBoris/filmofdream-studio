"""Set (or retry) the custom thumbnail of an uploaded video. Nothing else is changed.

python scripts/yt_thumbnail.py VIDEO_ID THUMB.jpg
Used when the upload step printed «thumbnail failed» (028: HTTP 403 right after the upload). Prints YouTube's error body.
"""
import sys
import time
import urllib.error
import urllib.request

from yt_upload import token


def main(vid, thumb):
    tok = token()
    data = open(thumb, "rb").read()
    for attempt in range(3):
        req = urllib.request.Request(f"https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={vid}",
                                     data=data, method="POST",
                                     headers={"Authorization": "Bearer " + tok, "Content-Type": "image/jpeg"})
        try:
            urllib.request.urlopen(req, timeout=120).read()
            print("thumbnail set")
            return
        except urllib.error.HTTPError as e:
            print(f"thumbnail failed: HTTP {e.code} {e.read()[:800].decode('utf-8', 'replace')}")
            if attempt < 2:
                time.sleep(60)
    sys.exit(1)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
