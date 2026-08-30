from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
import uuid

# Simulación de base de datos local en memoria
data_list = []

# Datos de ejemplo iniciales
data_list.append({'id': str(uuid.uuid4()), 'name': 'User01', 'email': 'user01@example.com', 'is_active': True})
data_list.append({'id': str(uuid.uuid4()), 'name': 'User02', 'email': 'user02@example.com', 'is_active': True})
data_list.append({'id': str(uuid.uuid4()), 'name': 'User03', 'email': 'user03@example.com', 'is_active': False}) # Inactivo

class DemoRestApi(APIView):
    name = "Demo REST API"

    # ==========================================
    # 1. MÉTODO GET (Consultar usuarios activos)
    # ==========================================
    def get(self, request):
        # Filtramos la lista para incluir solo los usuarios donde 'is_active' sea True
        active_items = [item for item in data_list if item.get('is_active', False)]
        
        # Devolvemos la lista filtrada con el código 200 OK
        return Response(active_items, status=status.HTTP_200_OK)

    # ==========================================
    # 2. MÉTODO POST (Crear un nuevo usuario)
    # ==========================================
    def post(self, request):
        # Extraemos los datos enviados en el cuerpo de la solicitud
        data = request.data

        # Validación básica: Verificar que vengan los campos obligatorios
        if 'name' not in data or 'email' not in data:
            return Response(
                {'error': 'Faltan campos requeridos (name y email son obligatorios).'}, 
                status=status.HTTP_400_BAD_REQUEST
            )

        # Asignamos valores calculados automáticamente por el backend
        data['id'] = str(uuid.uuid4())
        data['is_active'] = True

        # Guardamos en nuestra lista en memoria
        data_list.append(data)

        # Respondemos con código 201 CREATED y los datos guardados
        return Response(
            {'message': 'Dato guardado exitosamente.', 'data': data}, 
            status=status.HTTP_201_CREATED
        )

# (Conserva las importaciones y la clase DemoRestApi que ya tenías escritas)

class DemoRestApiItem(APIView):
    name = "Demo REST API Item"

    # Auxiliar para buscar un elemento por su ID en la lista en memoria
    def _find_item(self, id):
        for item in data_list:
            if item.get('id') == id:
                return item
        return None

    # ==========================================
    # 1. MÉTODO PUT (Reemplazo completo)
    # ==========================================
    def put(self, request, id):
        item = self._find_item(id)
        if not item:
            return Response({'error': 'Elemento no encontrado.'}, status=status.HTTP_404_NOT_FOUND)

        data = request.data
        if 'id' not in data or 'name' not in data or 'email' not in data:
            return Response(
                {'error': 'Para un PUT se requieren todos los campos: id, name y email.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        if str(data['id']) != str(id):
            return Response(
                {'error': 'El id enviado en el cuerpo debe coincidir con el id de la ruta.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        item['id'] = str(id)
        item['name'] = data['name']
        item['email'] = data['email']
        item['is_active'] = data.get('is_active', True)

        return Response(
            {'message': 'Elemento actualizado completamente (PUT).', 'data': item},
            status=status.HTTP_200_OK
        )

    # ==========================================
    # 2. MÉTODO PATCH (Actualización parcial)
    # ==========================================
    def patch(self, request, id):
        item = self._find_item(id)
        if not item:
            return Response({'error': 'Elemento no encontrado.'}, status=status.HTTP_404_NOT_FOUND)

        data = request.data
        # Actualizamos solo los campos que vengan en el cuerpo de la solicitud
        if 'name' in data:
            item['name'] = data['name']
        if 'email' in data:
            item['email'] = data['email']
        if 'is_active' in data:
            item['is_active'] = data['is_active']

        return Response({'message': 'Elemento actualizado parcialmente (PATCH).', 'data': item}, status=status.HTTP_200_OK)

    # ==========================================
    # 3. MÉTODO DELETE (Eliminación Lógica)
    # ==========================================
    def delete(self, request, id):
        item = self._find_item(id) 
        if not item:
            return Response({'error': 'Elemento no encontrado.'}, status=status.HTTP_404_NOT_FOUND)

        # Borrado lógico: Desactivamos el campo 'is_active'
        item['is_active'] = False

        return Response({'message': f'Elemento con ID {id} eliminado lógicamente (desactivado).'}, status=status.HTTP_200_OK)