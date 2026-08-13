import subprocess

def open_application(app :str)-> str:
    app = app.strip()
    try:
        subprocess.Popen(
            ["cmd", "/c", "start", "", app],
            shell=False
        )
        return f'opening {app}'
    except Exception as e:
        return f"I couldn't open {app}: {e}"
def go_to_web(app, web :str)->str:
    app = app.strip()
    web = web.strip()
    if not app:
        try:
            subprocess.Popen(
                ['cmd', '/c', 'start', f'https://{web}/'],
                shell=False
            )
        except Exception as e:
            return f'coulnt complete task due to {e}'
    else:
        try:
            
            subprocess.Popen(
                ['cmd', '/c', 'start', app, web],
                shell=False
            )
            return f"going to {web}"
        except Exception as e:
            return 'couldnt complete task' 
# if __name__ == '__main__':
#     open_application('opera')
#     go_to_web('opera', 'youtube.com')
    