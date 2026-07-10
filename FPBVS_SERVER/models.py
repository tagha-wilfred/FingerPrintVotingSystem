from django.shortcuts import render
from django.http import HttpResponseForbidden

class ProtectedRouteMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Check the requested URL
        if request.path.startswith('/vote2/') and '/FE22A220/' in request.path:
            # Display the question and check the user's response
            if not self.verify_user_response(request):
                return HttpResponseForbidden("Access denied.")

        response = self.get_response(request)
        return response

    def verify_user_response(self, request):
        # Display a simple question to the user
        question = "What is the capital of France?"
        user_response = request.GET.get("response")

        # Check the user's response
        if user_response and user_response.lower() == "paris":
            return True
        else:
            return False