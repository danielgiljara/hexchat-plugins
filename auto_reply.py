import hexchat
import random

__module_name__ = "Private Auto-Responder"
__module_version__ = "1.0"
__module_description__ = "Automatically responds to private messages"

# Keep track of users already replied to during this session to prevent spam loops
replied_users = set()

def send_delayed_reply(userdata):
    sender, response, context = userdata
    
    # Switch to the original server/network context so the message goes to the right place
    context.set()
    hexchat.command(f"msg {sender} {response}")
    
    # Return False so the timer only runs once and doesn't repeat
    return False

def on_private_message(word, word_eol, userdata):
    # word[0] is the sender's nickname
    # word[1] is the message text
    sender = word[0]
    message = word[1]

    # Avoid replying to yourself or repeating replies to the same user
    if sender != hexchat.get_info("nick") and sender not in replied_users:
        replied_users.add(sender)

        response = f"Hola"
        
        # Generate a random delay between 2000ms (2s) and 8000ms (8s)
        delay_ms = random.randint(2000, 8000)
        
        # Capture the current context (server/channel) before the delay
        current_context = hexchat.get_context()
        
        # Schedule the callback
        hexchat.hook_timer(delay_ms, send_delayed_reply, userdata=(sender, response, current_context))

    # Return EAT_NONE so HexChat still displays the incoming message normally
    return hexchat.EAT_NONE

# Hook both events:
# 1. "Private Message" triggers when a user messages you without an open query tab
# 2. "Private Message to Dialog" triggers when the query tab is already open
hexchat.hook_print("Private Message", on_private_message)
hexchat.hook_print("Private Message to Dialog", on_private_message)

hexchat.prnt(f"{__module_name__} v{__module_version__} loaded.")

