from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from apps.catalog.models import SearchSession
from .serializers import SearchSessionSerializer
from .service import run_search


@api_view(['GET'])
def health(_request):
    return Response({'status': 'ok'})


@api_view(['GET'])
def search_products(request):
    query = request.query_params.get('query', '').strip()
    location = request.query_params.get('location', '').strip()
    if not query:
        return Response({'error': 'query is required'}, status=status.HTTP_400_BAD_REQUEST)

    session = run_search(query=query, location=location)
    data = SearchSessionSerializer(session).data
    return Response(data)


@api_view(['GET'])
def search_session(request, session_id):
    session = get_object_or_404(SearchSession.objects.prefetch_related('offers__product'), pk=session_id)
    data = SearchSessionSerializer(session).data
    return Response(data)
