# quotes_app/urls.py
from django.urls import path
from .views import quotes_page, QuoteListCreate, QuoteDetail, random_quote

urlpatterns = [
    path('', quotes_page, name='quotes-page'),                     # UI page
    path('api/quotes/', QuoteListCreate.as_view(), name='quotes-list-create'),
    path('api/quotes/<int:pk>/', QuoteDetail.as_view(), name='quotes-detail'),
    path('api/quotes/random/', random_quote, name='quotes-random'),
]
