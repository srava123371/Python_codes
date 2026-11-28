
class messenger:
    def send_message(self):
        print('text message is')
    def receive_message(self):
        print("message received")
class internal(messenger):
    pass
class whatsapp:
    def send_message(self):
        print('text photos')
    def receive_message(self):
        print('text photos received')
    def set_dp(self):
        print('dp is set')
    def set_status(self):
        print('status')
im = internal()
im.send_message()
im.receive_message()
