"""
Authentication module for PiHR API
"""

from modules.utils import fetch_api

def get_user_session():
    """
    Get current user session information
    API: /pihr-web/user-sessions
    """
    return fetch_api('pihr-web/user-sessions')

def get_user_quick_links():
    """
    Get user quick links
    API: /users/user-quick-links
    """
    return fetch_api('users/user-quick-links')

def get_notifications():
    """
    Get user notifications
    API: /my-dashboard/notifications
    """
    return fetch_api('my-dashboard/notifications')