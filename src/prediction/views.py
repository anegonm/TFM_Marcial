from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import render

from .serializers import PredictSerializer
from .predictor import predict

class PredictAPIView(APIView):
    def post(self, request):
        serializer = PredictSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        y, prob = predict(serializer.validated_data)

        return Response({
            "prediction": y,
            "probability": prob
        })
    
def form_view(request):
    return render(request, "prediction/form.html")
