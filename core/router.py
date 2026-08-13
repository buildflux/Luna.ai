def route(user_input):
    text = user_input.lower().strip()
    if text.startswith('open '):
        app = text[len('open'):].strip()
        
        return {
            "intention": "open_application",
            'arguments': {
                'app': app
            }
        }
    elif text in ['exit', 'bye', 'toodles']:
        return{
            'intention':'leave',
            'arguments': {}
        }
    else:
        return{
            'intention':'chat',
            'arguments': {}
        }
    
    