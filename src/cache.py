import valkey
from valkey.commands.json.path import Path
from loguru import logger


# Connect to the cache.
CACHE_CLIENT = valkey.Valkey()


# Cache data.
def cache_data(key, value):
    response = CACHE_CLIENT.json().set(key, Path.root_path(), value)
    if not response:
        logger.error(f"Failed to cache data for key \"{key}\"")

# Retrieve data from cache.
def get_cached_data(key):
    response = CACHE_CLIENT.json().get(key)
    if not response:
        logger.warning(f"Key \"{key}\" not found in cache")
    return response
