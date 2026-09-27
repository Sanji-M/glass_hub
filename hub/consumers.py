from channels.generic.websocket import WebsocketConsumer
from asgiref.sync import async_to_sync
from .models import Message
import json

class LoungeConsumer(WebsocketConsumer):

    def connect(self):
        self.accept()

        async_to_sync(self.channel_layer.group_add)(
            "lounge",
            self.channel_name

        )

    def disconnect(self, close_code):

        async_to_sync(self.channel_layer.group_discard)(
            "lounge",
             self.channel_name
    )
        
    def receive(self,text_data):
        data = json.loads(text_data)
        content = data['content']
        user = self.scope['user']
        message = Message.objects.create(user=user, content=content)
        async_to_sync(self.channel_layer.group_send)(
            "lounge",
            {
                "type": "chat_message",
                 "content": content,
                 "author": user.first_name or user.username,
                 "time": message.created_at.strftime("%b %d, %H:%M")
            }
        )

    def chat_message(self,event):
        self.send(
            text_data=json.dumps({

                "content": event['content'],
                "author": event['author'],
                "time": event['time']
            })


        )
