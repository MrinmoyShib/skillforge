import re
from urllib.parse import parse_qs, urlparse

ID_RE = re.compile(r'^[A-Za-z0-9_-]{11}$')


def _seconds(value):
    if not value:
        return 0
    if value.isdigit():
        return int(value)
    m = re.fullmatch(r'(?:(\d+)h)?(?:(\d+)m)?(?:(\d+)s)?', value)
    if not m or not any(m.groups()):
        return 0
    h, mi, s = (int(x or 0) for x in m.groups())
    return h * 3600 + mi * 60 + s


def parse_youtube_url(url):
    """Returns (video_id, start_seconds) or raises ValueError."""
    u = urlparse(url.strip())
    host = (u.hostname or '').replace('www.', '')
    q = parse_qs(u.query)
    if host == 'youtu.be':
        vid = u.path.lstrip('/')
    elif host in ('youtube.com', 'm.youtube.com'):
        vid = q.get('v', [''])[0] or u.path.split('/')[-1]
    else:
        raise ValueError('Not a YouTube URL')
    if not ID_RE.match(vid):
        raise ValueError('Could not find a valid video ID')
    return vid, _seconds((q.get('t') or q.get('start') or [''])[0])
