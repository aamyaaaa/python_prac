class User:
    def __init__(self,name):
        self.name = name
        self.rooms = []
        self.messages_sent = []

class Message:
    message_counter = 1

    def __init__(self ,sender, content):
        self.sender = sender
        self.content = content
        Message.message_counter = Message.message_counter+1
    
        
class ChatRoom:
    def __init__(self):
        self.users = []
        self.messages = []
    def add_user(self,user):
        self.users.append(user)
        user.rooms.append(self)
    def remove_user(self,user):
        self.users.remove(user)
        user.rooms.remove(self)
    def send_message(self,sender,content):
        new_msg = Message(sender, content)
        self.messages.append(new_msg)
        sender.messages_sent.append(new_msg)
    def view_history(self):
        print("----Chat History----")
        for msg in self.messages:
            print(f"{msg.sender.name}: {msg.content}")

my_room =ChatRoom()
alice = User("Alice")
bob = User("Bob")

my_room.add_user(alice)
my_room.add_user(bob)

my_room.send_message(alice,"I'm great!")
my_room.view_history()
