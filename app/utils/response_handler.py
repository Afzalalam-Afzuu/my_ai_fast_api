def handle_response(success: bool, data=None, message: str = "", error_message:str=None) -> dict:

    response = {
        "success": success,
        "data": data,
        "message": message,
        "error_message": error_message
    }

    return response