
import redis

class ShortTermMemory:
    def __init__(self, session_id="default"):
        try:
            self.client = redis.Redis(host="localhost", port=6379, decode_responses=True)
            self.use_redis = True
        except:
            self.use_redis = False
            self.buffer = []
        self.session_id = session_id

    def add(self, message):
        if self.use_redis:
            self.client.rpush(self.session_id, message)
            self.client.expire(self.session_id, 1800)
        else:
            self.buffer.append(message)

    def get(self):
        if self.use_redis:
            return self.client.lrange(self.session_id, 0, -1)
        return self.buffer
