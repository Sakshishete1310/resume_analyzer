from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response

class ResumeListAPI(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):
        data = [
            {"id": 1, "candidate_name": "Sakshi", "email": "sakshi@gmail.com"}
        ]
        return Response(data)