from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Count, Avg, Sum, Q

from .models import Usuario, Juego, Grupo, Pertenencia, Noticia
from .forms import (
    JuegoForm,
    JuegoBusquedaForm,
    GrupoForm,
    GrupoBusquedaForm,
)


# ==========================================
# VISTAS GENERALES
# ==========================================

def index(request):
    return render(request, "core/index.html")


def lista_usuarios(request):
    usuarios = Usuario.objects.all()
    return render(request, "core/lista_usuarios.html", {"usuarios": usuarios})


def detalle_usuario(request, usuario_id):
    usuario = get_object_or_404(Usuario, id=usuario_id)
    return render(request, "core/detalle_usuario.html", {"usuario": usuario})


def lista_juegos(request):
    juegos = Juego.objects.all()
    return render(request, "core/lista_juegos.html", {"juegos": juegos})


def lista_grupos(request):
    grupos = Grupo.objects.all()
    return render(request, "core/lista_grupos.html", {"grupos": grupos})


def detalle_grupo(request, grupo_id):
    grupo = get_object_or_404(Grupo, id=grupo_id)
    return render(request, "core/detalle_grupo.html", {"grupo": grupo})


def lista_noticias(request):
    noticias = Noticia.objects.all().order_by("-fecha_publicacion")
    return render(request, "core/lista_noticias.html", {"noticias": noticias})


def detalle_noticia(request, noticia_id):
    noticia = get_object_or_404(Noticia, id=noticia_id)
    return render(request, "core/detalle_noticia.html", {"noticia": noticia})


def estadisticas(request):
    total_usuarios = Usuario.objects.count()
    total_juegos = Juego.objects.count()
    total_grupos = Grupo.objects.count()
    total_noticias = Noticia.objects.count()

    contexto = {
        "total_usuarios": total_usuarios,
        "total_juegos": total_juegos,
        "total_grupos": total_grupos,
        "total_noticias": total_noticias,
    }

    return render(request, "core/estadisticas.html", contexto)


def buscar_juego(request):
    query = request.GET.get("q", "")
    juegos = Juego.objects.filter(nombre__icontains=query) if query else Juego.objects.all()

    return render(
        request,
        "core/buscar_juego.html",
        {"juegos": juegos, "query": query},
    )


def error_400(request, exception=None):
    return render(request, "400.html", status=400)


def error_403(request, exception=None):
    return render(request, "403.html", status=403)


def error_404(request, exception=None):
    return render(request, "404.html", status=404)


def error_500(request):
    return render(request, "500.html", status=500)


# ==========================================
# CRUD 1: JUEGOS
# ==========================================

def crud_juegos(request):
    form = JuegoBusquedaForm(request.GET or None)
    juegos = Juego.objects.all().order_by("nombre")

    if form.is_valid():
        nombre = form.cleaned_data.get("nombre")
        genero = form.cleaned_data.get("genero")
        fecha_lanzamiento = form.cleaned_data.get("fecha_lanzamiento")

        if nombre:
            juegos = juegos.filter(nombre__icontains=nombre)

        if genero:
            juegos = juegos.filter(genero=genero)

        if fecha_lanzamiento:
            juegos = juegos.filter(fecha_lanzamiento=fecha_lanzamiento)

    contexto = {
        "juegos": juegos,
        "form": form,
    }

    return render(request, "core/crud_juegos/lista.html", contexto)


def crear_juego(request):
    if request.method == "POST":
        form = JuegoForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("crud_juegos")
    else:
        form = JuegoForm()

    return render(
        request,
        "core/crud_juegos/formulario.html",
        {"form": form, "titulo": "Crear juego"},
    )


def editar_juego(request, juego_id):
    juego = get_object_or_404(Juego, id=juego_id)

    if request.method == "POST":
        form = JuegoForm(request.POST, instance=juego)

        if form.is_valid():
            form.save()
            return redirect("crud_juegos")
    else:
        form = JuegoForm(instance=juego)

    return render(
        request,
        "core/crud_juegos/formulario.html",
        {"form": form, "titulo": "Editar juego"},
    )


def eliminar_juego(request, juego_id):
    juego = get_object_or_404(Juego, id=juego_id)

    if request.method == "POST":
        juego.delete()
        return redirect("crud_juegos")

    return render(
        request,
        "core/crud_juegos/eliminar.html",
        {"juego": juego},
    )


# ==========================================
# CRUD 2: GRUPOS
# ==========================================

def crud_grupos(request):
    form = GrupoBusquedaForm(request.GET or None)
    grupos = Grupo.objects.all().order_by("nombre")

    if form.is_valid():
        nombre = form.cleaned_data.get("nombre")
        descripcion = form.cleaned_data.get("descripcion")
        fecha_creacion = form.cleaned_data.get("fecha_creacion")

        if nombre:
            grupos = grupos.filter(nombre__icontains=nombre)

        if descripcion:
            grupos = grupos.filter(descripcion__icontains=descripcion)

        if fecha_creacion:
            grupos = grupos.filter(fecha_creacion__date=fecha_creacion)

    contexto = {
        "grupos": grupos,
        "form": form,
    }

    return render(request, "core/crud_grupos/lista.html", contexto)


def crear_grupo(request):
    if request.method == "POST":
        form = GrupoForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("crud_grupos")
    else:
        form = GrupoForm()

    return render(
        request,
        "core/crud_grupos/formulario.html",
        {"form": form, "titulo": "Crear grupo"},
    )


def editar_grupo(request, grupo_id):
    grupo = get_object_or_404(Grupo, id=grupo_id)

    if request.method == "POST":
        form = GrupoForm(request.POST, instance=grupo)

        if form.is_valid():
            form.save()
            return redirect("crud_grupos")
    else:
        form = GrupoForm(instance=grupo)

    return render(
        request,
        "core/crud_grupos/formulario.html",
        {"form": form, "titulo": "Editar grupo"},
    )


def eliminar_grupo(request, grupo_id):
    grupo = get_object_or_404(Grupo, id=grupo_id)

    if request.method == "POST":
        grupo.delete()
        return redirect("crud_grupos")

    return render(
        request,
        "core/crud_grupos/eliminar.html",
        {"grupo": grupo},
    )