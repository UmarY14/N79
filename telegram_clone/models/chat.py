import json
class Chat:
    def __init__(self, chat_id: str):


        self.chat_id=chat_id
        self.users :list[Users] = list()
        self.messages = []        

    
    def __str__(self):
        return(self.chat_id)
         
       