"""
ASGI config for Django_channels_rnd project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.2/howto/deployment/asgi/
"""

import os

from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack
import channels_rnd.routing

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "Django_channels_rnd.settings")

application = ProtocolTypeRouter(
    {
        "http": get_asgi_application(),
        'websocket': AuthMiddlewareStack(
            URLRouter(
                channels_rnd.routing.websocket_urlpatterns
            )
        ),
    }
    
)
