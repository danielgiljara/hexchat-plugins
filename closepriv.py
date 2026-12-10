import hexchat

__module_name__ = "ClosePriv"
__module_version__ = "1.0"
__module_description__ = "Cierra todas las pestañas de mensajes privados"

def close_privates(word, word_eol, userdata):
    for channel in hexchat.get_list("channels"):
        # type 3 corresponde a diálogos/mensajes privados (queries)
        if channel.type == 3:
            channel.context.command("CLOSE")
    return hexchat.EAT_ALL

hexchat.hook_command("CLOSEPRIV", close_privates, help="/CLOSEPRIV cierra todos los chats privados")
