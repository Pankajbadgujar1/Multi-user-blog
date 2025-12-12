from django.shortcuts import render
from django.http import JsonResponse
from django.http import HttpResponse


# Create your views here.
def test_view(request):
	"""
	Simple test view for quick checks.
	Returns JSON with a success message.
	"""
	#return JsonResponse({"status": "ok", "message": "Test view reachable"})
	#return HttpResponse("Test view reachable.......")
	return render(request, 'html/test.html', {})
     