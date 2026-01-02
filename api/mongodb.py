"""
MongoDB connection and utilities
"""
from pymongo import MongoClient
from django.conf import settings

class MongoDB:
    _instance = None
    _client = None
    _db = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(MongoDB, cls).__new__(cls)
        return cls._instance

    def __init__(self):
        if self._client is None:
            self._client = MongoClient(settings.MONGODB_URI)
            self._db = self._client[settings.MONGODB_NAME]

    @property
    def db(self):
        return self._db

    def get_collection(self, collection_name):
        return self._db[collection_name]

    def close(self):
        if self._client:
            self._client.close()

# Singleton instance
mongodb = MongoDB()
