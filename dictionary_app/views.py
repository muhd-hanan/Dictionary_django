from django.shortcuts import render
import requests

def index(request):
    return render(request, "index.html")

def dictionary_view(request):
    word = request.GET.get("word")
    result, error = None, None

    if word:
        try:
            url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{word}"
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                data = response.json()[0]
                result = {
                    "word": data.get("word"),
                    "phonetics": [p.get("audio") for p in data.get("phonetics", []) if p.get("audio")],
                    "meanings": [
                        {
                            "partOfSpeech": meaning["partOfSpeech"],
                            "definitions": [d["definition"] for d in meaning["definitions"][:3]]
                        }
                        for meaning in data.get("meanings", [])
                    ]
                }
            else:
                error = "No results found. Please try another word."
        except Exception as e:
            error = f"Error fetching data: {e}"

    return render(request, "index.html", {"result": result, "error": error})
