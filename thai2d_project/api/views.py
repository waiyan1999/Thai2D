import requests
from rest_framework.decorators import api_view
from rest_framework.response import Response

API_BASE = "https://api.thaistock2d.com"

@api_view(['GET'])
def live(request):
    
   
    """
    Fetches live 2D data from thaistock2d.com.
    """
    try:
        r = requests.get(f"{API_BASE}/live", timeout=10)
        r.raise_for_status()
        print("helllo workd")
        return Response(r.json())
    except Exception as e:
        return Response({"error": str(e)}, status=500)

@api_view(['GET'])
def history(request):
    """
    Fetches last 10 days of 2D results.
    """
    try:
        r = requests.get(f"{API_BASE}/2d_result", timeout=10)
        r.raise_for_status()
        return Response(r.json())
    except Exception as e:
        return Response({"error": str(e)}, status=500)

@api_view(['GET'])
def history_search(request):
    """
    Search 2D result by twod and date.
    """
    twod = request.GET.get('twod')
    date = request.GET.get('date')
    if not (twod and date):
        return Response({'error': 'twod and date required'}, status=400)
    try:
        url = f'{API_BASE}/2d_history?twod={twod}&date={date}'
        r = requests.get(url, timeout=10)
        r.raise_for_status()
        return Response(r.json())
    except Exception as e:
        return Response({'error': str(e)}, status=500)
