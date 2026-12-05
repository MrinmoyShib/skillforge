from .base import *

DEBUG = True

ALLOWED_HOSTS = ['*']

EXECUTION_ENGINE = env('EXECUTION_ENGINE', default='judge0')

AUTH_COOKIE_SECURE = False
CSRF_COOKIE_SECURE = False
