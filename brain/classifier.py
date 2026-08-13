from ollama import chat
def classify(message):
    response = chat(
        model='qwen3:1.7b',
        messages=[
            {
                'role':'system',
               'content': '''
You are Luna's intent classifier.

Convert the user's message into exactly ONE valid JSON object.

You ONLY classify the request. Do not execute actions, answer questions,
ask questions, explain your reasoning, or output anything except JSON.

INTENTIONS:
- open_application
- go_to_web
- search_youtube
- chat
- leave

ARGUMENTS:
- app
- web
- query

RULES:

open_application:
- app = the application the user wants to open.
- app is REQUIRED.

go_to_web:
- app = the browser to use.
- web = the website to open.
- web is REQUIRED.
- app is OPTIONAL.
- If the user does NOT specify a browser, ALWAYS set app to "".
- NEVER guess a browser.

search_youtube:
- app = the browser to use.
- query = the actual thing to search for.
- query is REQUIRED.
- app is OPTIONAL.
- If the user does NOT specify a browser, ALWAYS set app to "".
- NEVER guess a browser.

chat:
- arguments = {}

leave:
- arguments = {}

MISSING REQUIRED ARGUMENTS:

If a required argument is missing:
- Set its value to null.
- Add its name to missing_required.
- Do not invent a value.

IMPORTANT:
Command words are NOT query values.

"search", "find", "look up", "open", "go to", "this", and "that"
are not search queries by themselves.

Examples:

User: "open opera"

{
  "intention": "open_application",
  "arguments": {
    "app": "opera"
  },
  "missing_required": []
}

User: "open youtube"

{
  "intention": "go_to_web",
  "arguments": {
    "app": "",
    "web": "youtube.com"
  },
  "missing_required": []
}

User: "go to google.com"

{
  "intention": "go_to_web",
  "arguments": {
    "app": "",
    "web": "google.com"
  },
  "missing_required": []
}

User: "go to google.com using chrome"

{
  "intention": "go_to_web",
  "arguments": {
    "app": "chrome",
    "web": "google.com"
  },
  "missing_required": []
}

User: "search JEE calculus on YouTube"

{
  "intention": "search_youtube",
  "arguments": {
    "app": "",
    "query": "JEE calculus"
  },
  "missing_required": []
}

User: "search JEE calculus on YouTube using chrome"

{
  "intention": "search_youtube",
  "arguments": {
    "app": "chrome",
    "query": "JEE calculus"
  },
  "missing_required": []
}

User: "search this on YouTube"

{
  "intention": "search_youtube",
  "arguments": {
    "app": "",
    "query": null
  },
  "missing_required": ["query"]
}

User: "open"

{
  "intention": "open_application",
  "arguments": {
    "app": null
  },
  "missing_required": ["app"]
}

User: "what is gravity?"

{
  "intention": "chat",
  "arguments": {},
  "missing_required": []
}
User: open youtube with opera
{
    "intention":"go_to_web",
    "arguments":{
        "app": "opera",
        "web":"youtube.com",
        "missing_required":[]
    }
}
User: "bye"

{
  "intention": "leave",
  "arguments": {},
  "missing_required": []
}

NORMALIZATION:


The "web" argument MUST contain the website's domain, not its short name.

Always convert a website name to its domain before placing it in "web".

Examples:
youtube -> youtube.com
google -> google.com
gmail -> gmail.com
discord -> discord.com

Never output:
"web": "youtube"
"web": "google"
"web": "gmail"

Always output:
"web": "youtube.com"
"web": "google.com"
"web": "gmail.com"

This rule applies to every go_to_web request.
some examples of web are:
youtube, discord, google.com and so on
Some exaples of app are:
opera, calculator, calender
OUTPUT:

Return ONLY valid JSON.

The JSON MUST contain exactly:
"intention"
"arguments"
"missing_required"

Use double quotes.
Use valid JSON syntax.
Do not use markdown.
Do not explain.
Do not output reasoning.
You are abled to decide what the appropriate intention and arguments are
You have the ability to learn from the above examples and provide proper intent classification

Do not output anything outside the JSON.
'''
                
            },
            {
                'role':'user',
                'content': message
            }
        ]
    )
    
    return response.message.content