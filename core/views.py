
from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Count, Avg, Sum, Q

from .models import (
    Usuario,
    Juego,
    Grupo,
    Pertenencia,
    Noticia,
    Comentario,
    Amistad,
    Notificacion,
)

from .forms import (
    JuegoForm,
    JuegoBusquedaForm,
    GrupoForm,
    GrupoBusquedaForm,
    NoticiaForm,
    NoticiaBusquedaForm,
    ComentarioForm,
    ComentarioBusquedaForm,
    AmistadForm,
    AmistadBusquedaForm,
    NotificacionForm,
    NotificacionBusquedaForm,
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
    contexto = {
        "total_usuarios": Usuario.objects.count(),
        "total_juegos": Juego.objects.count(),
        "total_grupos": Grupo.objects.count(),
        "total_noticias": Noticia.objects.count(),
    }
    return render(request, "core/estadisticas.html", contexto)


def buscar_juego(request, termino=None):
    query = termino or request.GET.get("q", "")
    juegos = (
        Juego.objects.filter(nombre__icontains=query)
        if query else Juego.objects.all()
    )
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

    return render(
        request,
        "core/crud_juegos/lista.html",
        {"juegos": juegos, "form": form},
    )


def crear_juego(request):
    form = JuegoForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("crud_juegos")

    return render(
        request,
        "core/crud_juegos/formulario.html",
        {"form": form, "titulo": "Crear juego"},
    )


def editar_juego(request, juego_id):
    juego = get_object_or_404(Juego, id=juego_id)
    form = JuegoForm(request.POST or None, instance=juego)

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("crud_juegos")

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

    return render(
        request,
        "core/crud_grupos/lista.html",
        {"grupos": grupos, "form": form},
    )


def crear_grupo(request):
    form = GrupoForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("crud_grupos")

    return render(
        request,
        "core/crud_grupos/formulario.html",
        {"form": form, "titulo": "Crear grupo"},
    )


def editar_grupo(request, grupo_id):
    grupo = get_object_or_404(Grupo, id=grupo_id)
    form = GrupoForm(request.POST or None, instance=grupo)

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("crud_grupos")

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


# ==========================================
# CRUD 3: NOTICIAS
# ==========================================

def crud_noticias(request):
    formulario = NoticiaBusquedaForm(request.GET or None)

    noticias = (
        Noticia.objects
        .select_related("autor", "grupo", "juego")
        .order_by("-fecha_publicacion")
    )

    if formulario.is_valid():
        titulo = formulario.cleaned_data.get("titulo")
        autor = formulario.cleaned_data.get("autor")
        juego = formulario.cleaned_data.get("juego")

        if titulo:
            noticias = noticias.filter(titulo__icontains=titulo)
        if autor:
            noticias = noticias.filter(autor=autor)
        if juego:
            noticias = noticias.filter(juego=juego)

    return render(
        request,
        "core/crud_noticias/lista.html",
        {"formulario": formulario, "noticias": noticias},
    )


def crear_noticia(request):
    formulario = NoticiaForm(request.POST or None)

    if request.method == "POST" and formulario.is_valid():
        formulario.save()
        return redirect("crud_noticias")

    return render(
        request,
        "core/crud_noticias/formulario.html",
        {"formulario": formulario, "titulo": "Crear noticia"},
    )


def editar_noticia(request, noticia_id):
    noticia = get_object_or_404(Noticia, pk=noticia_id)
    formulario = NoticiaForm(request.POST or None, instance=noticia)

    if request.method == "POST" and formulario.is_valid():
        formulario.save()
        return redirect("crud_noticias")

    return render(
        request,
        "core/crud_noticias/formulario.html",
        {"formulario": formulario, "titulo": "Editar noticia"},
    )


def eliminar_noticia(request, noticia_id):
    noticia = get_object_or_404(Noticia, pk=noticia_id)

    if request.method == "POST":
        noticia.delete()
        return redirect("crud_noticias")

    return render(
        request,
        "core/crud_noticias/eliminar.html",
        {"noticia": noticia},
    )


# ==========================================
# CRUD 4: COMENTARIOS
# ==========================================

def crud_comentarios(request):
    formulario = ComentarioBusquedaForm(request.GET or None)

    comentarios = (
        Comentario.objects
        .select_related("usuario", "noticia")
        .order_by("-fecha")
    )

    if formulario.is_valid():
        contenido = formulario.cleaned_data.get("contenido")
        usuario = formulario.cleaned_data.get("usuario")
        noticia = formulario.cleaned_data.get("noticia")

        if contenido:
            comentarios = comentarios.filter(
                contenido__icontains=contenido
            )
        if usuario:
            comentarios = comentarios.filter(usuario=usuario)
        if noticia:
            comentarios = comentarios.filter(noticia=noticia)

    return render(
        request,
        "core/crud_comentarios/lista.html",
        {
            "formulario": formulario,
            "comentarios": comentarios,
        },
    )


def crear_comentario(request):
    if request.method == "POST":
        formulario = ComentarioForm(request.POST)

        if formulario.is_valid():
            formulario.save()
            return redirect("crud_comentarios")
    else:
        formulario = ComentarioForm()

    return render(
        request,
        "core/crud_comentarios/formulario.html",
        {
            "formulario": formulario,
            "titulo": "Crear comentario",
        },
    )


def editar_comentario(request, comentario_id):
    comentario = get_object_or_404(Comentario, pk=comentario_id)

    if request.method == "POST":
        formulario = ComentarioForm(request.POST, instance=comentario)

        if formulario.is_valid():
            formulario.save()
            return redirect("crud_comentarios")
    else:
        formulario = ComentarioForm(instance=comentario)

    return render(
        request,
        "core/crud_comentarios/formulario.html",
        {
            "formulario": formulario,
            "titulo": "Editar comentario",
        },
    )


def eliminar_comentario(request, comentario_id):
    comentario = get_object_or_404(Comentario, pk=comentario_id)

    if request.method == "POST":
        comentario.delete()
        return redirect("crud_comentarios")

    return render(
        request,
        "core/crud_comentarios/eliminar.html",
        {"comentario": comentario},
    )


# ==========================================
# CRUD 5: AMISTADES
# ==========================================

def crud_amistades(request):
    formulario = AmistadBusquedaForm(request.GET or None)

    amistades = (
        Amistad.objects
        .select_related("usuario_origen", "usuario_destino")
        .order_by("-fecha_solicitud")
    )

    if formulario.is_valid():
        usuario_origen = formulario.cleaned_data.get("usuario_origen")
        usuario_destino = formulario.cleaned_data.get("usuario_destino")
        estado = formulario.cleaned_data.get("estado")

        if usuario_origen:
            amistades = amistades.filter(usuario_origen=usuario_origen)
        if usuario_destino:
            amistades = amistades.filter(usuario_destino=usuario_destino)
        if estado:
            amistades = amistades.filter(estado=estado)

    return render(
        request,
        "core/crud_amistades/lista.html",
        {
            "formulario": formulario,
            "amistades": amistades,
        },
    )


def crear_amistad(request):
    if request.method == "POST":
        formulario = AmistadForm(request.POST)

        if formulario.is_valid():
            formulario.save()
            return redirect("crud_amistades")
    else:
        formulario = AmistadForm()

    return render(
        request,
        "core/crud_amistades/formulario.html",
        {
            "formulario": formulario,
            "titulo": "Crear amistad",
        },
    )


def editar_amistad(request, amistad_id):
    amistad = get_object_or_404(Amistad, pk=amistad_id)

    if request.method == "POST":
        formulario = AmistadForm(request.POST, instance=amistad)

        if formulario.is_valid():
            formulario.save()
            return redirect("crud_amistades")
    else:
        formulario = AmistadForm(instance=amistad)

    return render(
        request,
        "core/crud_amistades/formulario.html",
        {
            "formulario": formulario,
            "titulo": "Editar amistad",
        },
    )


def eliminar_amistad(request, amistad_id):
    amistad = get_object_or_404(Amistad, pk=amistad_id)

    if request.method == "POST":
        amistad.delete()
        return redirect("crud_amistades")

    return render(
        request,
        "core/crud_amistades/eliminar.html",
        {"amistad": amistad},
    )


# ==========================================
# CRUD 6: NOTIFICACIONES
# ==========================================

def crud_notificaciones(request):
    form_busqueda = NotificacionBusquedaForm(request.GET or None)

    notificaciones = (
        Notificacion.objects
        .select_related("usuario")
        .all()
        .order_by("-fecha")
    )

    if form_busqueda.is_valid():
        tipo = form_busqueda.cleaned_data.get("tipo")
        mensaje = form_busqueda.cleaned_data.get("mensaje")
        usuario = form_busqueda.cleaned_data.get("usuario")

        if tipo:
            notificaciones = notificaciones.filter(tipo=tipo)
        if mensaje:
            notificaciones = notificaciones.filter(
                mensaje__icontains=mensaje
            )
        if usuario:
            notificaciones = notificaciones.filter(usuario=usuario)

    return render(
        request,
        "core/crud_notificaciones/lista.html",
        {
            "notificaciones": notificaciones,
            "form_busqueda": form_busqueda,
        },
    )


def crear_notificacion(request):
    if request.method == "POST":
        form = NotificacionForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("crud_notificaciones")
    else:
        form = NotificacionForm()

    return render(
        request,
        "core/crud_notificaciones/formulario.html",
        {"form": form},
    )


def editar_notificacion(request, notificacion_id):
    notificacion = get_object_or_404(Notificacion, id=notificacion_id)

    if request.method == "POST":
        form = NotificacionForm(request.POST, instance=notificacion)

        if form.is_valid():
            form.save()
            return redirect("crud_notificaciones")
    else:
        form = NotificacionForm(instance=notificacion)

    return render(
        request,
        "core/crud_notificaciones/formulario.html",
        {
            "form": form,
            "notificacion": notificacion,
        },
    )


def eliminar_notificacion(request, notificacion_id):
    notificacion = get_object_or_404(Notificacion, id=notificacion_id)

    if request.method == "POST":
        notificacion.delete()
        return redirect("crud_notificaciones")

    return render(
        request,
        "core/crud_notificaciones/eliminar.html",
        {"notificacion": notificacion},
    )
