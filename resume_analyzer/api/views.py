from rest_framework.views import APIView
from rest_framework.response import Response

class ResumeListAPI(APIView):

    def get(self, request):

        data = [
            {
                "id": 1,
                "candidate_name": "Sakshi",
                "email": "sakshi@gmail.com"
            }
        ]

        return Response(data)