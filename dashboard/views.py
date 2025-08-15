# Imports
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import render

# Type imports
from django.core.handlers.wsgi import WSGIRequest


@login_required
def main(request: WSGIRequest) -> HttpResponse:
    return render(request, "index.html")