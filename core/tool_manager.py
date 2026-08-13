from tools.application import open_application
from tools.application import go_to_web
from tools.youtube import search_youtube


AVAILABLE_TOOLS = {
    'open_application': open_application,
    'go_to_web': go_to_web,
    'search_youtube': search_youtube
}
def execute_tool(name, args):
    tool = AVAILABLE_TOOLS.get(name)
    if tool:
        result = tool(**args)
        return result
    else:
        return 'Cant find the tool'
        
    