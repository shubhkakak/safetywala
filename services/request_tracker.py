class RequestTracker:
    def __init__(self):
        self._requests = {}
    
    def add(self, chat_id, user_id):
        if chat_id not in self._requests:
            self._requests[chat_id] = set()
        self._requests[chat_id].add(user_id)

request_tracker = RequestTracker()
