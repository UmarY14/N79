from datetime import datetime


class Message:
    def __init__(self,
                 sender: str,
                 receiver : str,
                 message : str,
                 created_at : datetime | None = None):
        self.sender = sender
        self.receiver = receiver
        self.message = message
        self.created_at = created_at or datetime.now()
