# quotes_app/views.py
from django.shortcuts import render
from django.middleware.csrf import get_token
from rest_framework import generics, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Quote
from .serializers import QuoteSerializer

# HTML page rendering (so template can access CSRF)
def quotes_page(request):
    # ensure CSRF cookie is set for client POSTs
    get_token(request)
    return render(request, "quotes.html")

# REST API: list & create
class QuoteListCreate(generics.ListCreateAPIView):
    queryset = Quote.objects.all().order_by('-id')
    serializer_class = QuoteSerializer

# REST API: retrieve, update, destroy
class QuoteDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Quote.objects.all()
    serializer_class = QuoteSerializer

# REST API: random quote (GET only)
@api_view(['GET'])
def random_quote(request):
    q = Quote.objects.order_by('?').first()  # fine for small DB / dev
    if q:
        serializer = QuoteSerializer(q)
        return Response(serializer.data)
    return Response({"detail": "No quotes available"}, status=status.HTTP_404_NOT_FOUND)
