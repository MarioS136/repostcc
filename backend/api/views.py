from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.contrib.auth.hashers import check_password
from django.http import FileResponse
from .institution_db import ESTUDANTES_INSTITUCIONAIS
from .models import EstudanteInstitucional, TFC
from .serializers import TFCSerializer
import uuid
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import permission_classes
from rest_framework.permissions import AllowAny
from django.shortcuts import get_object_or_404
from .permissions import (
    IsAdminRole,
    IsEstudanteRole
)


@api_view(['POST'])
@permission_classes([AllowAny])
def login(request):

    username = request.data.get('username')
    numero_estudante = request.data.get('numero_estudante')
    senha = request.data.get('senha')

    # ADMIN DJANGO
    if username and senha:

        user = authenticate(
            username=username,
            password=senha
        )

        if user:

            refresh = RefreshToken.for_user(user)

            refresh['role'] = 'admin'
            refresh['nome'] = user.username

            return Response({
                'access': str(refresh.access_token),
                'refresh': str(refresh),
                'role': 'admin',
                'nome': user.username
            })

    # ESTUDANTE SIMULADO
    estudante = next(
        (
            e for e in ESTUDANTES_INSTITUCIONAIS
            if e["numero_estudante"] == numero_estudante
        ),
        None
    )

    if estudante and check_password(
        senha,
        estudante["bi_hash"]
    ):

        # criar user fake JWT
        from django.contrib.auth.models import User

        fake_user, created = User.objects.get_or_create(
            username=f"estudante_{numero_estudante}"
        )

        refresh = RefreshToken.for_user(fake_user)

        refresh['role'] = 'estudante'
        refresh['nome'] = estudante['nome']
        refresh['numero_estudante'] = estudante['numero_estudante']

        return Response({
            'access': str(refresh.access_token),
            'refresh': str(refresh),
            'role': 'estudante',
            'nome': estudante['nome'],
            'numero_estudante': estudante['numero_estudante']
        })

    return Response(
        {'erro': 'credenciais inválidas'},
        status=401
    )


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def criar_tfc(request):

    token = request.auth

    numero_estudante = token.get('numero_estudante')
    nome = token.get('nome')

    tfc = TFC.objects.create(
        autor_nome=nome,
        numero_estudante=numero_estudante,
        titulo=request.data.get('titulo'),
        resumo=request.data.get('resumo'),
        curso=request.data.get('curso'),
        ano=request.data.get('ano'),
        palavras_chave=request.data.get('palavras_chave'),
        arquivo=request.FILES.get('arquivo')
    )

    return Response({
        'status': 'sucesso'
    })

@api_view(['GET'])
def listar_tfcs(request):

    tfcs = TFC.objects.all()
    serializer = TFCSerializer(tfcs, many=True)

    return Response(serializer.data)

@api_view(['GET'])
def ver_tfc(request, pk):

    try:
        tfc = TFC.objects.get(id=pk)
        serializer = TFCSerializer(tfc)
        return Response(serializer.data)

    except TFC.DoesNotExist:
        return Response({"erro": "não encontrado"}, status=404)
    

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def meus_tfcs(request):

    token = request.auth

    numero_estudante = token.get('numero_estudante')

    tfcs = TFC.objects.filter(
        numero_estudante=numero_estudante
    )

    serializer = TFCSerializer(
        tfcs,
        many=True
    )

    return Response(serializer.data)


@api_view(['GET'])
def download_tfc(request, pk):

    try:
        tfc = TFC.objects.get(id=pk)

        return FileResponse(
            tfc.arquivo.open(),
            as_attachment=True
        )

    except:
        return Response({"erro": "arquivo não encontrado"})
    

@api_view(['GET'])
def tfcs_por_curso(request, curso):

    tfcs = TFC.objects.filter(curso=curso)

    serializer = TFCSerializer(tfcs, many=True)

    return Response(serializer.data)

def download_tfc_admin(request, pk):

    tfc = get_object_or_404(TFC, pk=pk)

    response = FileResponse(
        tfc.arquivo_pdf.open(),
        as_attachment=True,
        filename=f"{tfc.titulo}.pdf"
    )

    return response

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def apagar_tfc(request, pk):

    try:

        tfc = TFC.objects.get(pk=pk)

        role = request.auth.get('role')

        numero_estudante = request.auth.get(
            'numero_estudante'
        )

        # ADMIN
        if role == 'admin':

            tfc.delete()

            return Response({
                'status': 'apagado pelo admin'
            })

        # ESTUDANTE
        if role == 'estudante':

            if (
                tfc.numero_estudante
                != numero_estudante
            ):

                return Response(
                    {'erro': 'sem permissão'},
                    status=403
                )

            tfc.delete()

            return Response({
                'status': 'apagado'
            })

        return Response(
            {'erro': 'sem permissão'},
            status=403
        )

    except TFC.DoesNotExist:

        return Response(
            {'erro': 'TFC não encontrado'},
            status=404
        )
    
@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def editar_tfc(request, pk):

    try:

        tfc = TFC.objects.get(pk=pk)

        role = request.auth.get('role')

        numero_estudante = request.auth.get(
            'numero_estudante'
        )

        # admin pode tudo
        if role == 'admin':

            permitido = True

        # estudante só o próprio
        elif (
            role == 'estudante'
            and tfc.numero_estudante
            == numero_estudante
        ):

            permitido = True

        else:

            permitido = False

        if not permitido:

            return Response(
                {'erro': 'sem permissão'},
                status=403
            )

        tfc.titulo = request.data.get(
            'titulo',
            tfc.titulo
        )

        tfc.resumo = request.data.get(
            'resumo',
            tfc.resumo
        )

        tfc.save()

        return Response({
            'status': 'editado'
        })

    except TFC.DoesNotExist:

        return Response(
            {'erro': 'não encontrado'},
            status=404
        )
    
