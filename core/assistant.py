from brain.qwen import ask_qwen
from brain.classifier import classify
from core.tool_manager import execute_tool
import json
class Luna:
    
    def __init__(self):
        self.running = True
        
    def process(self, user_input):
        result = classify(user_input)
        result = json.loads(result)
        print(result)
        if result['intention'] != 'chat':
            if  result['missing_required'] != None:
                execute_tool(result['intention'], result['arguments'])
                return f"opening {result['arguments']['app']}"
            else:
                pass
        response = ask_qwen(user_input)
        return response.message.content


    def run(self):
        while self.running:
            user_input = input('you: ').strip()
            if user_input.lower() in ['exit', 'bye', 'quit']:
                self.running = False
                print('Luna: Goodbye')
                continue
            response = self.process(user_input)
            print(f'Luna: {response}')