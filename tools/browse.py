import subprocess
def browse(app, query):
    search = query.replace(' ', '+').strip()
    if not app:
        subprocess.Popen(
            ['cmd', '/c', 'start', f"https://www.google.com/search?q={search}"],
            shell=False
        )
    else:
        subprocess.Popen(
            ['cmd', '/c', 'start', app, f"https://www.google.com/search?q={search}"],
            shell=False
        )
    return f'searching {query}'
if __name__ == '__main__':
    browse('chrome', 'ladsjf lkadsfklj asdf')