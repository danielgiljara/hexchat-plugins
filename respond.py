import hexchat
import random

__module_name__ = "Respond"
__module_version__ = "1.0"
__module_description__ = "Respond"

def delayed_reply(userdata):
    # Retrieve the saved channel context and sender name
    ctx, emisor = userdata
    ctx.command(f"say Hola {emisor}")
    
    # Return False (or 0) so the timer runs only once and does not repeat
    return False

def respond(word, word_eol, userdata):
    # Strip IRC color/formatting codes from nick and message
    emisor = hexchat.strip(word[0])
    mensaje = hexchat.strip(word[1])
    mi_nick = hexchat.get_info("nick")

    # Ignore your own messages
    if emisor.lower() == mi_nick.lower():
        return hexchat.EAT_NONE

    # Check if your nick is anywhere in the message (case-insensitive)
    if mi_nick.lower() in mensaje.lower():
        # Save the current channel context before the delay starts
        ctx = hexchat.get_context()
        delay = random.randint(2000, 8000)
        hexchat.hook_timer(delay, delayed_reply, userdata=(ctx, emisor))

    return hexchat.EAT_NONE

# Hooks regular channel messages so it doesn't rely on HexChat's hilight settings
hexchat.hook_print("Channel Message", respond)
hexchat.hook_print("Channel Msg Hilight", respond)
hexchat.prnt("Respond plugin loaded.")

