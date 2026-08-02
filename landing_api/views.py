from django.shortcuts import render
from datetime import datetime
from firebase_admin import db
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

class LandingAPI(APIView):
    name = "Landing API"
    collection_name = "contacts"  # O el nombre de la colección que prefieras en Firebase

    def get(self, request):
        # 1. Referencia a la colección en Firebase
        ref = db.reference(f"{self.collection_name}")

        # 2. Obtiene todos los elementos
        data = ref.get()

        # 3. Devuelve los datos en formato JSON con estado 200 OK
        return Response(data, status=status.HTTP_200_OK)

    def post(self, request):
        data = request.data

        # 1. Referencia a la colección
        ref = db.reference(f"{self.collection_name}")

        # 2. Formatear la fecha actual del servidor al formato español
        current_time = datetime.now()
        custom_format = (
            current_time.strftime("%d/%m/%Y, %I:%M:%S %p")
            .lower()
            .replace("am", "a. m.")
            .replace("pm", "p. m.")
        )

        # 3. Añadir la estampa de tiempo a los datos recibidos
        data.update({"timestamp": custom_format})

        # 4. Guardar el nuevo registro en la base de datos de Firebase
        new_resource = ref.push(data)

        # 5. Devolver el ID generado y estado 201 CREATED
        return Response(
            {"id": new_resource.key}, status=status.HTTP_201_CREATED
        )