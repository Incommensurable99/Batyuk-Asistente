def generate_response(message: str) -> str:
    """
    Genera una respuesta temporal dependiendo del mensaje del cliente.
    """

    message = message.lower().strip()

    if "hola" in message or "buenas" in message:
        return "¡Hola! Bienvenido a Batyuk. ¿En qué podemos ayudarte?"

    elif "productos" in message or "catálogo" in message:
        return "¡Claro! Estamos preparando nuestro catálogo. ¿Qué producto buscas?"

    elif "precio" in message or "cuesta" in message:
        return "Con gusto te ayudamos a consultar los precios de nuestros productos."

    elif "pedido" in message or "comprar" in message:
        return "¡Excelente! Cuéntanos qué producto deseas comprar."

    else:
        return "¡Gracias por contactar a Batyuk! ¿Podrías explicarnos un poco más qué necesitas?"