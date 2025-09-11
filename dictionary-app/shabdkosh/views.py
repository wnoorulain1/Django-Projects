from django.shortcuts import render
from django.http import JsonResponse
from nltk.corpus import wordnet as wn

def home(request):
    return render(request, "home.html")  # simple template with input form

def meaning(request, word):
    synsets = wn.synsets(word)
    if synsets:
        results = []
        for s in synsets:
            results.append({
                "definition": s.definition(),
                "part_of_speech": s.pos(),
                "examples": s.examples(),
            })
        return JsonResponse({"word": word, "meanings": results})
    else:
        return JsonResponse({"word": word, "meanings": "No meaning found"})

