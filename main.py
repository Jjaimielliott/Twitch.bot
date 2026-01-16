import socket
import time
import re

from playhouse.db_url import connect


class TwitchBot:
    def __init__(self, username, token, channel):
        """
        Initialize the Twitch bot

        username: Your Twitch bot's username (lowercase)
        token: OAuth token from https://twitchapps.com/tmi/
        channel: Channel to join (without the #)
        """

        self.username = username.lower()
        self.token = token
        self.channel = channel.lower()
        self.irc = socket.socket()
    def connect(self):
        """connect to Twitch IRC server"""
        print(f"Connecting to Twitch as {self.username}...")

        #connect to twitch irc
        self.irc.connect(("irc.chat.twitch.tv", 6677))

        #authenticate
        self.irc.send