from django.shortcuts import render,redirect
from . models import Aluno

def criar_aluno(request):

    if request.method == "GET":
        alunos = Aluno.objects.all()
        return render(request,"criar_aluno.html",{"alunos":alunos})
    elif request.method == "POST":
        nome = request.POST.get("nome")
        email = request.POST.get("email")

        aluno = Aluno(
            nome = nome, 
            email = email
        )
        aluno.save()

        return redirect("criar_aluno")