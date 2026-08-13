import subprocess
def search_youtube(app, query):
    app = app.strip()
    
    query = query.replace(' ', '+')

    url = f'https://www.youtube.com/results?search_query={query}'
    if not app:
        subprocess.Popen(
            ['cmd', '/c', 'start', url],
            shell=False
        )
    else:
        subprocess.Popen(
            ['cmd', '/c', 'start', app, url],
            shell=False
        )
if __name__ == '__main__':
    search_youtube('opera', 'hello guys how are you all doing')