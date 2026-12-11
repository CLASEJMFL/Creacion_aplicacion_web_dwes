
from django.urls import path, re_path
from . import views

urlpatterns = [
    # ==========================================
    # RUTAS GENERALES
    # ==========================================

    path("", views.index, name="index"),

    path("usuarios/", views.lista_usuarios, name="usuarios"),
    path(
        "usuarios/<int:usuario_id>/",
        views.detalle_usuario,
        name="usuario_detalle",
    ),

    path("juegos/", views.lista_juegos, name="juegos"),

    path("grupos/", views.lista_grupos, name="grupos"),
    path(
        "grupos/<int:grupo_id>/",
        views.detalle_grupo,
        name="grupo_detalle",
    ),

    path("noticias/", views.lista_noticias, name="noticias"),
    path(
        "noticias/<int:noticia_id>/",
        views.detalle_noticia,
        name="noticia_detalle",
    ),

    path("estadisticas/", views.estadisticas, name="estadisticas"),

    path("buscar/<str:termino>/", views.buscar_juego, name="buscar_juego"),
    re_path(
        r"^buscar-regex/(?P<termino>[a-zA-Z0-9_-]+)/$",
        views.buscar_juego,
        name="buscar_juego_regex",
    ),

    # ==========================================
    # CRUD JUEGOS
    # ==========================================

    path("crud/juegos/", views.crud_juegos, name="crud_juegos"),
    path("crud/juegos/crear/", views.crear_juego, name="crear_juego"),
    path(
        "crud/juegos/editar/<int:juego_id>/",
        views.editar_juego,
        name="editar_juego",
    ),
    path(
        "crud/juegos/eliminar/<int:juego_id>/",
        views.eliminar_juego,
        name="eliminar_juego",
    ),

    # ==========================================
    # CRUD GRUPOS
    # ==========================================

    path("crud/grupos/", views.crud_grupos, name="crud_grupos"),
    path("crud/grupos/crear/", views.crear_grupo, name="crear_grupo"),
    path(
        "crud/grupos/editar/<int:grupo_id>/",
        views.editar_grupo,
        name="editar_grupo",
    ),
    path(
        "crud/grupos/eliminar/<int:grupo_id>/",
        views.eliminar_grupo,
        name="eliminar_grupo",
    ),

    # ==========================================
    # CRUD NOTICIAS
    # ==========================================

    path("crud/noticias/", views.crud_noticias, name="crud_noticias"),
    path("crud/noticias/crear/", views.crear_noticia, name="crear_noticia"),
    path(
        "crud/noticias/editar/<int:noticia_id>/",
        views.editar_noticia,
        name="editar_noticia",
    ),
    path(
        "crud/noticias/eliminar/<int:noticia_id>/",
        views.eliminar_noticia,
        name="eliminar_noticia",
    ),

    # ==========================================
    # CRUD COMENTARIOS
    # ==========================================

    path(
        "crud/comentarios/",
        views.crud_comentarios,
        name="crud_comentarios",
    ),
    path(
        "crud/comentarios/crear/",
        views.crear_comentario,
        name="crear_comentario",
    ),
    path(
        "crud/comentarios/editar/<int:comentario_id>/",
        views.editar_comentario,
        name="editar_comentario",
    ),
    path(
        "crud/comentarios/eliminar/<int:comentario_id>/",
        views.eliminar_comentario,
        name="eliminar_comentario",
    ),

    # ==========================================
    # CRUD AMISTADES
    # ==========================================

    path(
        "crud/amistades/",
        views.crud_amistades,
        name="crud_amistades",
    ),
    path(
        "crud/amistades/crear/",
        views.crear_amistad,
        name="crear_amistad",
    ),
    path(
        "crud/amistades/editar/<int:amistad_id>/",
        views.editar_amistad,
        name="editar_amistad",
    ),
    path(
        "crud/amistades/eliminar/<int:amistad_id>/",
        views.eliminar_amistad,
        name="eliminar_amistad",
    ),

    # ==========================================
    # CRUD NOTIFICACIONES
    # ==========================================

    path(
        "crud/notificaciones/",
        views.crud_notificaciones,
        name="crud_notificaciones",
    ),
    path(
        "crud/notificaciones/crear/",
        views.crear_notificacion,
        name="crear_notificacion",
    ),
    path(
        "crud/notificaciones/editar/<int:notificacion_id>/",
        views.editar_notificacion,
        name="editar_notificacion",
    ),
    path(
        "crud/notificaciones/eliminar/<int:notificacion_id>/",
        views.eliminar_notificacion,
        name="eliminar_notificacion",
    ),
]
