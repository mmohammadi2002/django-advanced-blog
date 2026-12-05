import time
from django.http import HttpResponse, JsonResponse
from django.views.decorators.cache import cache_page
from .tasks import sendEmail
import requests
from django.core.cache import cache


def send_email(request):
    sendEmail.delay()
    return HttpResponse('<h1>Done sending</h1>')


@cache_page(60)
def test_mock_api(request):
    url = "https://c05bfd43-fa88-4d79-a344-45d3fefa5144.mock.pstmn.io/test/delay/5"
    response = requests.get(url)
        
    return JsonResponse(response.json())