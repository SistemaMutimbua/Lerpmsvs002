# consumers.py
from channels.generic.websocket import AsyncWebsocketConsumer
import json

class PainelFundadorConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        await self.channel_layer.group_add("painel_fundador", self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard("painel_fundador", self.channel_name)

    async def enviar_alerta(self, event):
        await self.send(text_data=json.dumps({
            'titulo': event['titulo'],
            'mensagem': event['mensagem'],
            'tipo': event['tipo']
        }))
