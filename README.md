# GameLoop

# Creación Aplicación Web Parte I

## 1. Descripción del proyecto

**GameLoop** es una aplicación web desarrollada con Django que permite
crear una comunidad de usuarios relacionada con los videojuegos. Incluye
perfiles, amistades, grupos, juegos, noticias, comentarios, reacciones,
chats, mensajes y notificaciones.

El objetivo es poner en práctica el diseño de modelos, las relaciones
entre entidades, la generación de datos de prueba y las copias de
seguridad de una aplicación web.

## 2. Tecnologías utilizadas

-   **Python 3:** lenguaje de programación.
-   **Django:** framework para el desarrollo web.
-   **SQLite:** base de datos utilizada en la configuración del
    proyecto.
-   **Faker:** biblioteca para generar datos ficticios de prueba.
-   **Git y GitHub:** control de versiones y alojamiento del código.

## 3. Estructura del proyecto

``` text
Proyecto_2_DAW/
├── manage.py
├── requirements.txt
├── .gitignore
├── GameLoop/
│   ├── settings.py
│   ├── urls.py
│   └── ...
└── core/
    ├── models.py
    ├── admin.py
    ├── views.py
    ├── urls.py
    ├── fixtures/
    │   └── datos.json
    ├── templates/
    │   └── core/
    └── management/
        └── commands/
            └── seed.py
```

-   `manage.py`: permite ejecutar comandos de administración de Django.
-   `requirements.txt`: contiene las dependencias del proyecto.
-   `.gitignore`: excluye archivos locales que no deben incluirse en
    Git.
-   `GameLoop/settings.py`: contiene la configuración del proyecto.
-   `GameLoop/urls.py`: define las rutas principales.
-   `core/models.py`: contiene los modelos y sus relaciones.
-   `core/admin.py`: configura la administración de los modelos.
-   `core/views.py`: contiene las vistas de la aplicación.
-   `core/urls.py`: define las URLs de la aplicación.
-   `core/fixtures/datos.json`: contiene datos de prueba para cargar en
    la base de datos.
-   `core/templates/core/`: contiene las plantillas HTML.
-   `core/management/commands/seed.py`: contiene el comando
    personalizado para generar datos de prueba.

## 4. Modelos de la aplicación

El proyecto cuenta con 16 modelos declarados en `core/models.py`.

### 4.1. Usuario

Hereda de `AbstractUser`, que proporciona campos de autenticación y
gestión de cuentas, como `username`, `first_name`, `last_name`, `email`
y `password`.

  Campo              Tipo              Parámetros
  ------------------ ----------------- ---------------------
  `foto_perfil`      `URLField`        `blank=True`
  `biografia`        `TextField`       `blank=True`
  `fecha_registro`   `DateTimeField`   `auto_now_add=True`

Representa a los usuarios registrados en GameLoop.

### 4.2. PerfilUsuario

Almacena información adicional del perfil de cada usuario.

  -------------------------------------------------------------------------
  Campo                   Tipo                    Parámetros
  ----------------------- ----------------------- -------------------------
  `usuario`               `OneToOneField`         `on_delete=CASCADE`,
                                                  `related_name="perfil"`

  `nombre_visible`        `CharField`             `max_length=100`,
                                                  `blank=True`

  `biografia`             `TextField`             `blank=True`

  `fecha_nacimiento`      `DateField`             `null=True`, `blank=True`

  `web`                   `URLField`              `blank=True`
  -------------------------------------------------------------------------

### 4.3. ConfiguracionUsuario

Guarda las preferencias de cada usuario.

  -------------------------------------------------------------------------------------
  Campo                        Tipo                    Parámetros
  ---------------------------- ----------------------- --------------------------------
  `usuario`                    `OneToOneField`         `on_delete=CASCADE`,
                                                       `related_name="configuracion"`

  `tema_oscuro`                `BooleanField`          `default=False`

  `notificaciones_activadas`   `BooleanField`          `default=True`

  `idioma`                     `CharField`             `max_length=10`, `default="es"`
  -------------------------------------------------------------------------------------

### 4.4. EstadisticasUsuario

Almacena estadísticas relacionadas con la actividad del usuario.

  -------------------------------------------------------------------------------------
  Campo                   Tipo                          Parámetros
  ----------------------- ----------------------------- -------------------------------
  `usuario`               `OneToOneField`               `on_delete=CASCADE`,
                                                        `related_name="estadisticas"`

  `juegos_favoritos`      `PositiveIntegerField`        `default=0`

  `horas_totales`         `FloatField`                  `default=0`

  `nivel`                 `PositiveSmallIntegerField`   `default=1`

  `puntuacion_media`      `DecimalField`                `max_digits=4`,
                                                        `decimal_places=2`, `default=0`
  -------------------------------------------------------------------------------------

### 4.5. Amistad

Representa las solicitudes y relaciones de amistad entre usuarios.

  --------------------------------------------------------------------------------------
  Campo                   Tipo                    Parámetros
  ----------------------- ----------------------- --------------------------------------
  `usuario_origen`        `ForeignKey`            `on_delete=CASCADE`,
                                                  `related_name="amistades_enviadas"`

  `usuario_destino`       `ForeignKey`            `on_delete=CASCADE`,
                                                  `related_name="amistades_recibidas"`

  `estado`                `CharField`             `max_length=20`, `default="pendiente"`

  `fecha_solicitud`       `DateTimeField`         `auto_now_add=True`

  `fecha_aceptacion`      `DateTimeField`         `null=True`, `blank=True`
  --------------------------------------------------------------------------------------

### 4.6. Grupo

Representa comunidades de usuarios relacionadas con videojuegos.

  --------------------------------------------------------------------------
  Campo                   Tipo                    Parámetros
  ----------------------- ----------------------- --------------------------
  `nombre`                `CharField`             `max_length=100`

  `descripcion`           `TextField`             `blank=True`

  `imagen`                `URLField`              `blank=True`

  `fecha_creacion`        `DateTimeField`         `auto_now_add=True`

  `usuarios`              `ManyToManyField`       `through="Pertenencia"`,
                                                  `related_name="grupos"`

  `juegos`                `ManyToManyField`       `blank=True`,
                                                  `related_name="grupos"`
  --------------------------------------------------------------------------

La relación con los usuarios utiliza el modelo intermedio `Pertenencia`,
que almacena información adicional sobre la pertenencia. La relación con
los videojuegos utiliza una tabla intermedia generada automáticamente
por Django.

### 4.7. Pertenencia

Representa la pertenencia de un usuario a un grupo y almacena
información adicional de esa relación.

  Campo            Tipo              Parámetros
  ---------------- ----------------- --------------------------------------
  `usuario`        `ForeignKey`      `on_delete=CASCADE`
  `grupo`          `ForeignKey`      `on_delete=CASCADE`
  `rol`            `CharField`       `max_length=30`, `default="miembro"`
  `fecha_union`    `DateTimeField`   `auto_now_add=True`
  `fecha_salida`   `DateTimeField`   `null=True`, `blank=True`

Es el modelo intermedio de la relación muchos a muchos entre usuarios y
grupos.

### 4.8. Juego

Representa los videojuegos registrados en la plataforma.

  Campo                 Tipo          Parámetros
  --------------------- ------------- --------------------------------
  `nombre`              `CharField`   `max_length=100`
  `descripcion`         `TextField`   `blank=True`
  `genero`              `CharField`   `max_length=50`
  `imagen`              `URLField`    `blank=True`
  `fecha_lanzamiento`   `DateField`   `null=True`, `blank=True`
  `plataformas`         `CharField`   `max_length=200`, `blank=True`

### 4.9. Noticia

Almacena noticias sobre videojuegos y la comunidad.

  -----------------------------------------------------------------------
  Campo                   Tipo                    Parámetros
  ----------------------- ----------------------- -----------------------
  `titulo`                `CharField`             `max_length=200`

  `contenido`             `TextField`             Sin parámetros
                                                  adicionales declarados

  `fecha_publicacion`     `DateTimeField`         `auto_now_add=True`

  `autor`                 `ForeignKey`            `on_delete=CASCADE`

  `grupo`                 `ForeignKey`            `on_delete=CASCADE`,
                                                  `null=True`,
                                                  `blank=True`

  `juego`                 `ForeignKey`            `on_delete=CASCADE`
  -----------------------------------------------------------------------

El grupo asociado a una noticia es opcional. Cada noticia tiene un autor
y está relacionada con un videojuego.

### 4.10. Comentario

Representa comentarios publicados en noticias.

  ------------------------------------------------------------------------------
  Campo                   Tipo                    Parámetros
  ----------------------- ----------------------- ------------------------------
  `contenido`             `TextField`             Sin parámetros adicionales
                                                  declarados

  `fecha`                 `DateTimeField`         `auto_now_add=True`

  `usuario`               `ForeignKey`            `on_delete=CASCADE`

  `noticia`               `ForeignKey`            `on_delete=CASCADE`,
                                                  `related_name="comentarios"`
  ------------------------------------------------------------------------------

### 4.11. Reaccion

Representa la reacción de un usuario ante una noticia.

  Campo       Tipo              Parámetros
  ----------- ----------------- -----------------------------------------
  `tipo`      `CharField`       `max_length=20`, `choices=TIPO_CHOICES`
  `fecha`     `DateTimeField`   `auto_now_add=True`
  `usuario`   `ForeignKey`      `on_delete=CASCADE`
  `noticia`   `ForeignKey`      `on_delete=CASCADE`

Las opciones de `tipo` son:

-   `me_gusta`: Me gusta.
-   `no_me_gusta`: No me gusta.

### 4.12. UsuarioJuego

Almacena la asociación entre usuarios y videojuegos, junto con datos de
su actividad.

  Campo             Tipo             Parámetros
  ----------------- ---------------- ---------------------------
  `usuario`         `ForeignKey`     `on_delete=CASCADE`
  `juego`           `ForeignKey`     `on_delete=CASCADE`
  `horas_jugadas`   `FloatField`     `default=0`
  `favorito`        `BooleanField`   `default=False`
  `fecha_inicio`    `DateField`      `null=True`, `blank=True`

Este modelo dispone de dos claves foráneas y atributos adicionales. No
se declara como tabla intermedia de una relación `ManyToManyField`
mediante `through`.

### 4.13. Chat

Representa conversaciones privadas o grupales.

  -------------------------------------------------------------------------------
  Campo                   Tipo                    Parámetros
  ----------------------- ----------------------- -------------------------------
  `tipo`                  `CharField`             `max_length=10`,
                                                  `choices=TIPO_CHOICES`

  `fecha_creacion`        `DateTimeField`         `auto_now_add=True`

  `nombre`                `CharField`             `max_length=100`, `blank=True`

  `participantes`         `ManyToManyField`       `through="ParticipanteChat"`,
                                                  `related_name="chats"`
  -------------------------------------------------------------------------------

Las opciones de `tipo` son `privado` y `grupal`.

### 4.14. ParticipanteChat

Es el modelo intermedio que relaciona usuarios y chats.

  Campo           Tipo              Parámetros
  --------------- ----------------- --------------------------------------
  `usuario`       `ForeignKey`      `on_delete=CASCADE`
  `chat`          `ForeignKey`      `on_delete=CASCADE`
  `fecha_union`   `DateTimeField`   `auto_now_add=True`
  `rol`           `CharField`       `max_length=30`, `default="miembro"`

### 4.15. Mensaje

Almacena mensajes enviados dentro de los chats.

  Campo           Tipo              Parámetros
  --------------- ----------------- ---------------------------------------
  `contenido`     `TextField`       Sin parámetros adicionales declarados
  `fecha_envio`   `DateTimeField`   `auto_now_add=True`
  `autor`         `ForeignKey`      `on_delete=CASCADE`
  `chat`          `ForeignKey`      `on_delete=CASCADE`

### 4.16. Notificacion

Representa las notificaciones dirigidas a los usuarios.

  Campo       Tipo              Parámetros
  ----------- ----------------- -----------------------------------------
  `tipo`      `CharField`       `max_length=20`, `choices=TIPO_CHOICES`
  `mensaje`   `TextField`       Sin parámetros adicionales declarados
  `fecha`     `DateTimeField`   `auto_now_add=True`
  `usuario`   `ForeignKey`      `on_delete=CASCADE`
  `leida`     `BooleanField`    `default=False`

Las opciones de `tipo` son `amistad`, `comentario`, `mensaje` y `grupo`.

## 5. Relaciones entre modelos

### 5.1. Relaciones uno a uno (OneToOne)

Se utiliza `OneToOneField` para establecer una relación exclusiva entre
dos registros.

  Modelo principal   Modelo relacionado       Campo de relación
  ------------------ ------------------------ --------------------------------
  `Usuario`          `PerfilUsuario`          `PerfilUsuario.usuario`
  `Usuario`          `ConfiguracionUsuario`   `ConfiguracionUsuario.usuario`
  `Usuario`          `EstadisticasUsuario`    `EstadisticasUsuario.usuario`

Cada perfil, configuración y registro de estadísticas pertenece a un
único usuario. Un usuario puede tener como máximo un registro
relacionado de cada uno de estos modelos.

### 5.2. Relaciones uno a muchos (ForeignKey)

Se implementan mediante `ForeignKey`. Desde la perspectiva del modelo
que contiene la clave foránea, son relaciones muchos a uno.

  Modelo que contiene la clave foránea   Modelo relacionado   Campo
  -------------------------------------- -------------------- -------------------
  `Amistad`                              `Usuario`            `usuario_origen`
  `Amistad`                              `Usuario`            `usuario_destino`
  `Pertenencia`                          `Usuario`            `usuario`
  `Pertenencia`                          `Grupo`              `grupo`
  `Noticia`                              `Usuario`            `autor`
  `Noticia`                              `Grupo`              `grupo`
  `Noticia`                              `Juego`              `juego`
  `Comentario`                           `Usuario`            `usuario`
  `Comentario`                           `Noticia`            `noticia`
  `Reaccion`                             `Usuario`            `usuario`
  `Reaccion`                             `Noticia`            `noticia`
  `UsuarioJuego`                         `Usuario`            `usuario`
  `UsuarioJuego`                         `Juego`              `juego`
  `ParticipanteChat`                     `Usuario`            `usuario`
  `ParticipanteChat`                     `Chat`               `chat`
  `Mensaje`                              `Usuario`            `autor`
  `Mensaje`                              `Chat`               `chat`
  `Notificacion`                         `Usuario`            `usuario`

El campo `Noticia.grupo` permite valores nulos, por lo que una noticia
puede no estar asociada a ningún grupo.

### 5.3. Relaciones muchos a muchos (ManyToMany)

  --------------------------------------------------------------------------
  Modelo principal  Modelo            Implementación       Atributos
                    relacionado                            adicionales
  ----------------- ----------------- -------------------- -----------------
  `Grupo`           `Usuario`         `ManyToManyField`    `rol`,
                                      mediante             `fecha_union`,
                                      `Pertenencia`        `fecha_salida`

  `Chat`            `Usuario`         `ManyToManyField`    `fecha_union`,
                                      mediante             `rol`
                                      `ParticipanteChat`   

  `Grupo`           `Juego`           `ManyToManyField`    No declarados
                                      con tabla intermedia 
                                      automática           
  --------------------------------------------------------------------------

Los modelos `Pertenencia` y `ParticipanteChat` permiten almacenar datos
adicionales de las relaciones.

**Nota sobre UsuarioJuego:** en el código del proyecto, `UsuarioJuego`
tiene dos `ForeignKey`, pero no consta un `ManyToManyField` que lo
utilice mediante `through`. Por ello, no se contabiliza como una
relación muchos a muchos declarada formalmente.

## 6. Tipos de campos utilizados

Los modelos emplean los siguientes tipos de campos de Django:

  Tipo de campo                 Descripción
  ----------------------------- ----------------------------------------
  `CharField`                   Texto de longitud limitada.
  `TextField`                   Texto largo.
  `BooleanField`                Valor verdadero o falso.
  `PositiveIntegerField`        Entero no negativo.
  `PositiveSmallIntegerField`   Entero pequeño no negativo.
  `FloatField`                  Número de coma flotante.
  `DecimalField`                Número decimal con precisión definida.
  `DateField`                   Fecha.
  `DateTimeField`               Fecha y hora.
  `URLField`                    Dirección URL.
  `OneToOneField`               Relación uno a uno.
  `ForeignKey`                  Relación muchos a uno.
  `ManyToManyField`             Relación muchos a muchos.

Los tres últimos son campos relacionales; los diez primeros son tipos de
campos no relacionales.

## 7. Parámetros de los campos

  ------------------------------------------------------------------------------
  Parámetro               Descripción             Ejemplo en el proyecto
  ----------------------- ----------------------- ------------------------------
  `max_length`            Longitud máxima de un   `max_length=100`
                          campo de texto.         

  `blank`                 Permite dejar vacío un  `blank=True`
                          campo durante la        
                          validación.             

  `null`                  Permite almacenar       `null=True`
                          `NULL` en la base de    
                          datos.                  

  `default`               Establece un valor      `default=False`
                          predeterminado.         

  `auto_now_add`          Establece               `auto_now_add=True`
                          automáticamente la      
                          fecha y hora al crear   
                          el registro.            

  `on_delete`             Define el               `on_delete=CASCADE`
                          comportamiento al       
                          eliminar el objeto      
                          relacionado.            

  `related_name`          Define el nombre de     `related_name="comentarios"`
                          acceso inverso a la     
                          relación.               

  `max_digits`            Número máximo de        `max_digits=4`
                          dígitos de un           
                          `DecimalField`.         

  `decimal_places`        Número de cifras        `decimal_places=2`
                          decimales de un         
                          `DecimalField`.         

  `choices`               Define las opciones     `choices=TIPO_CHOICES`
                          disponibles para un     
                          campo.                  

  `through`               Especifica el modelo    `through="Pertenencia"`
                          intermedio de una       
                          relación muchos a       
                          muchos.                 
  ------------------------------------------------------------------------------

**Diferencia entre `blank` y `null`:** `blank` afecta a la validación
del campo; `null` afecta al almacenamiento en la base de datos.

## 8. Diagrama entidad-relación

`<img width="1085" height="789" alt="modelo entidad relacion" src="https://github.com/user-attachments/assets/b4fe0312-9f53-4b35-85ca-c85609affbd4" />`{=html}

`<img width="1536" height="1024" alt="modelo relacional" src="https://github.com/user-attachments/assets/e3abb246-dce2-4e7c-b1a7-fe00ea999493" />`{=html}

## 9. Generación de datos de prueba

El proyecto dispone de un comando personalizado ubicado en:

`core/management/commands/seed.py`

Para ejecutarlo:

``` bash
python manage.py seed
```

El comando permite generar datos de prueba para comprobar los modelos y
sus relaciones.

Si el requisito de la práctica es crear diez registros aleatorios por
cada modelo, debe verificarse que la implementación de `seed.py` genere
diez registros de cada modelo y respete las dependencias entre
entidades.

## 10. Instalación y ejecución inicial

Los siguientes comandos se ejecutan desde la carpeta raíz del proyecto.

### 10.1. Crear y activar el entorno virtual

En Windows PowerShell:

``` powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 10.2. Instalar dependencias

``` bash
python -m pip install -r requirements.txt
```

### 10.3. Crear y aplicar migraciones

Si todavía no existen migraciones para los modelos:

``` bash
python manage.py makemigrations
python manage.py migrate
```

Si las migraciones ya existen en el repositorio:

``` bash
python manage.py migrate
```

### 10.4. Crear un superusuario

``` bash
python manage.py createsuperuser
```

### 10.5. Iniciar el servidor

``` bash
python manage.py runserver
```

Por defecto, el servidor de desarrollo estará disponible en:

`http://127.0.0.1:8000/`

## 11. Copias de seguridad

Django permite exportar e importar datos mediante fixtures.

### 11.1. Exportar los datos

Para generar una copia de seguridad en `backup.json`:

``` bash
python manage.py dumpdata --natural-foreign --natural-primary --exclude=contenttypes --exclude=auth.permission --exclude=sessions --indent 2 -o backup.json
```

### 11.2. Importar los datos

Para cargar los datos del archivo:

``` bash
python manage.py loaddata backup.json
```

Antes de restaurar una copia, deben estar aplicadas las migraciones
correspondientes. Es recomendable comprobar que el fixture puede
importarse correctamente en una base de datos compatible.

## 12. Control de versiones

Git permite registrar los cambios del proyecto y mantener diferentes
ramas de trabajo.

Las ramas utilizadas durante esta parte son:

-   `Configuracion_inicial`: configuración inicial del proyecto.
-   `Modelos`: desarrollo de los modelos y sus relaciones.
-   `Backups`: trabajo relacionado con las copias de seguridad.
-   `main`: rama principal del proyecto.

El archivo `.gitignore` debe excluir el entorno virtual (`.venv/` o
`venv/`), `__pycache__/`, los archivos compilados de Python y las
configuraciones locales sensibles.

Deben mantenerse en el repositorio los archivos necesarios para ejecutar
y evaluar el proyecto, como `requirements.txt`, las migraciones y los
fixtures cuando corresponda.

## 13. Conclusión

GameLoop aplica conceptos de desarrollo web con Django y Python mediante
modelos, relaciones entre entidades, datos de prueba y copias de
seguridad.

------------------------------------------------------------------------

# Creación Aplicación Web Parte II

## 14. Objetivo

En esta segunda parte de GameLoop se amplía la aplicación mediante diez
funcionalidades, utilizando URLs, vistas, plantillas HTML y consultas
QuerySet de Django.

Se trabaja con las relaciones OneToOne, ManyToOne y ManyToMany, así como
con filtros, agregaciones y optimización de consultas.

## 15. URLs y vistas implementadas

Se han creado diez funcionalidades principales y una ruta adicional
mediante `re_path()`.

  -------------------------------------------------------------------------------------
  URL                                   Vista                   Funcionalidad
  ------------------------------------- ----------------------- -----------------------
  `/`                                   `index`                 Índice principal.

  `/usuarios/`                          `lista_usuarios`        Listado de usuarios.

  `/usuarios/<int:usuario_id>/`         `detalle_usuario`       Detalle de usuario y
                                                                relaciones.

  `/juegos/`                            `lista_juegos`          Listado de videojuegos.

  `/grupos/`                            `lista_grupos`          Listado de grupos.

  `/grupos/<int:grupo_id>/<str:rol>/`   `detalle_grupo`         Detalle de grupo
                                                                filtrado por rol.

  `/noticias/`                          `lista_noticias`        Listado de noticias.

  `/noticias/<int:noticia_id>/`         `detalle_noticia`       Detalle de noticia.

  `/estadisticas/`                      `estadisticas`          Estadísticas generales.

  `/buscar/<str:termino>/`              `buscar_juego`          Búsqueda de
                                                                videojuegos.

  `/buscar-regex/<termino>/`            `buscar_juego`          Búsqueda utilizando
                                                                `re_path()`.
  -------------------------------------------------------------------------------------

Las rutas están definidas en `core/urls.py` y cada una está asociada a
su correspondiente vista en `core/views.py`.

## 16. Relaciones entre modelos

Las vistas recuperan información relacionada mediante los diferentes
tipos de relaciones:

-   **OneToOne:** perfil, configuración y estadísticas de los usuarios.
-   **ManyToMany:** usuarios y grupos, juegos y grupos, participantes de
    chats.
-   **ManyToOne:** noticias, autores, comentarios, reacciones, amistades
    y mensajes.

Para obtener esta información se utilizan `select_related()` y
`prefetch_related()`, que permiten optimizar la recuperación de datos
relacionados.

## 17. Consultas QuerySet

En las vistas se utilizan diferentes métodos del ORM de Django:

  -----------------------------------------------------------------------
  Método o función                    Utilización
  ----------------------------------- -----------------------------------
  `all()`                             Recupera todos los registros de una
                                      consulta.

  `filter()`                          Filtra registros según determinadas
                                      condiciones.

  `exclude()`                         Excluye registros que cumplen
                                      determinadas condiciones.

  `order_by()`                        Ordena los resultados.

  `select_related()`                  Recupera relaciones ForeignKey y
                                      OneToOne mediante JOIN.

  `prefetch_related()`                Recupera relaciones ManyToMany y
                                      relaciones inversas mediante
                                      consultas adicionales.

  `annotate()`                        Añade cálculos a los resultados de
                                      una consulta.

  `aggregate()`                       Calcula valores generales sobre un
                                      conjunto de registros.

  `exists()`                          Comprueba si una consulta devuelve
                                      resultados.

  `Q()`                               Permite combinar condiciones de
                                      búsqueda.
  -----------------------------------------------------------------------

También se utilizan `Count()`, `Avg()` y `Sum()` para realizar
operaciones de agregación.

### 17.1. Combinación de filtros

Se utilizan condiciones AND y OR mediante filtros y objetos `Q()` para
combinar diferentes criterios de búsqueda.

### 17.2. Agregaciones

Se utilizan `annotate()` y `aggregate()` para obtener información
calculada a partir de los registros, como recuentos y medias.

### 17.3. Relaciones inversas

Las consultas también acceden a los datos relacionados desde el modelo
contrario, utilizando los nombres de relación inversa definidos en los
modelos.

### 17.4. Optimización de consultas

Se utilizan:

-   `select_related()` para relaciones OneToOne y ForeignKey.
-   `prefetch_related()` para relaciones ManyToMany y relaciones
    inversas.

Estas funciones permiten reducir las consultas innecesarias a la base de
datos.

### 17.5. Ordenación y limitación

Se utiliza `order_by()` para ordenar los resultados y cortes de QuerySet
para limitar el número de registros devueltos.

### 17.6. Filtrado de valores nulos

En el modelo intermedio `Pertenencia` se utiliza un campo nullable para
filtrar las pertenencias que todavía no tienen fecha de salida:

``` python
.filter(fecha_salida__isnull=True)
```

### 17.7. Consultas SQL

Se incluyen comentarios en las vistas con la consulta SQL aproximada
correspondiente a cada QuerySet.

## 18. Obtención de datos entre tablas relacionadas

Las vistas utilizan las relaciones definidas en los modelos para
recuperar información de distintas tablas.

**OneToOne:**

-   Se recupera el perfil de cada usuario.
-   Se consultan sus preferencias de configuración.
-   Se obtienen sus estadísticas personales.

**ManyToMany:**

-   Se obtienen los usuarios pertenecientes a cada grupo.
-   Se recuperan los juegos asociados a los grupos.
-   Se consultan los participantes de los chats.

**ManyToOne:**

-   Se recuperan las noticias junto con sus autores y juegos.
-   Se consultan los comentarios y las reacciones de cada noticia.
-   Se obtienen las amistades enviadas y recibidas por cada usuario.
-   Se recuperan los mensajes y las notificaciones de los usuarios.

## 19. Plantillas HTML

Las plantillas se encuentran en:

`core/templates/core/`

Se utiliza `base.html` para mantener una estructura común en las
diferentes páginas.

Entre las plantillas principales se encuentran:

  -----------------------------------------------------------------------
  Plantilla                           Funcionalidad
  ----------------------------------- -----------------------------------
  `index.html`                        Índice principal con acceso a las
                                      funcionalidades.

  `usuarios.html`                     Muestra el listado de usuarios.

  `usuario_detalle.html`              Muestra los datos y relaciones de
                                      un usuario.

  `juegos.html`                       Muestra los videojuegos.

  `grupos.html`                       Muestra los grupos, usuarios y
                                      juegos relacionados.

  `grupo_detalle.html`                Muestra los miembros de un grupo y
                                      sus roles.

  `noticias.html`                     Muestra las noticias publicadas.

  `noticia_detalle.html`              Muestra una noticia, sus
                                      comentarios y reacciones.

  `estadisticas.html`                 Muestra estadísticas de los
                                      usuarios.

  `buscar_juego.html`                 Muestra los resultados de búsqueda.
  -----------------------------------------------------------------------

El índice principal permite acceder a las funcionalidades implementadas.

## 20. Errores personalizados

Se han creado páginas de error personalizadas para los siguientes
códigos:

  Código   Descripción                   Plantilla
  -------- ----------------------------- ------------
  400      Petición incorrecta.          `400.html`
  403      Acceso prohibido.             `403.html`
  404      Página no encontrada.         `404.html`
  500      Error interno del servidor.   `500.html`

Las plantillas se encuentran en la carpeta de errores dentro de
`core/templates/core/`.

Los manejadores se encuentran en `core/views.py` y están registrados en
`GameLoop/urls.py`.

## 21. Fixture y datos de prueba

El proyecto incluye un fixture llamado `datos.json`, ubicado en:

`core/fixtures/datos.json`

Este archivo contiene 40 objetos de prueba relacionados entre los
distintos modelos de la aplicación.

Entre los datos incluidos se encuentran:

-   Usuarios y sus perfiles.
-   Configuraciones y estadísticas.
-   Videojuegos.
-   Grupos y pertenencias.
-   Amistades.
-   Noticias, comentarios y reacciones.
-   Chats, participantes y mensajes.
-   Notificaciones.

### 21.1. Cargar los datos de prueba

Para cargar los datos del fixture se utiliza:

``` bash
python manage.py loaddata core/fixtures/datos.json
```

### 21.2. Generar nuevamente el fixture

Para exportar los datos de la aplicación:

``` bash
python manage.py dumpdata core --indent 4 --output core/fixtures/datos.json
```

Se ha comprobado la carga correcta del archivo mediante Django,
obteniendo el resultado de 40 objetos instalados.

## 22. Configuración en modo Producción

Se ha configurado el proyecto para trabajar con los ajustes de
producción de Django.

Entre los cambios realizados se encuentran:

-   `DEBUG = False` para desactivar el modo de depuración.
-   Configuración de `ALLOWED_HOSTS` para establecer los hosts
    permitidos.
-   Uso de una variable de entorno `DJANGO_SECRET_KEY` para la clave
    secreta.
-   Configuración de `STATIC_URL` y `STATIC_ROOT` para gestionar los
    archivos estáticos.

### 22.1. Comprobación de seguridad

Para comprobar la configuración de seguridad se utiliza:

``` bash
python manage.py check --deploy
```

Esta comprobación permite detectar advertencias relacionadas con la
seguridad del proyecto.

En el entorno local quedan pendientes algunas medidas relacionadas con
HTTPS, que deben configurarse cuando se despliegue la aplicación en un
servidor con certificado SSL.

### 22.2. Recopilación de archivos estáticos

Para recopilar los archivos estáticos se utiliza:

``` bash
python manage.py collectstatic --noinput
```

## 23. Instalación y ejecución de la Parte II

Los siguientes comandos se ejecutan desde la carpeta raíz del proyecto.

### 23.1. Crear el entorno virtual

``` powershell
python -m venv .venv
```

### 23.2. Activar el entorno virtual

En Windows PowerShell:

``` powershell
.venv\Scripts\Activate.ps1
```

### 23.3. Instalar las dependencias

``` bash
python -m pip install -r requirements.txt
```

### 23.4. Configurar la clave secreta

La variable de entorno `DJANGO_SECRET_KEY` debe estar configurada antes
de iniciar el proyecto.

En PowerShell:

``` powershell
$env:DJANGO_SECRET_KEY="TU_CLAVE_SECRETA"
```

Debe utilizarse una clave secreta propia y no compartirla públicamente.

### 23.5. Aplicar las migraciones

``` bash
python manage.py migrate
```

### 23.6. Cargar el fixture

``` bash
python manage.py loaddata core/fixtures/datos.json
```

### 23.7. Recopilar archivos estáticos

``` bash
python manage.py collectstatic --noinput
```

### 23.8. Iniciar el servidor

``` bash
python manage.py runserver
```

La aplicación estará disponible en:

`http://127.0.0.1:8000/`

## 24. Control de versiones y ramas

Se utiliza Git y GitHub para gestionar los cambios del proyecto.

Durante la segunda parte se ha trabajado en la rama:

`Aplicación-Web-Parte-2`

Cada funcionalidad se ha desarrollado mediante una rama independiente y
posteriormente se ha fusionado con la rama de la tarea.

Finalmente, los cambios se han integrado en la rama principal `main` y
se han sincronizado con el repositorio remoto.

El archivo `.gitignore` excluye los entornos virtuales, archivos
temporales, caché de Python y configuraciones locales sensibles.

Se mantienen en el repositorio los archivos necesarios para ejecutar y
evaluar el proyecto, incluyendo las migraciones, `requirements.txt` y el
fixture `datos.json`.

## 25. Conclusión

En esta segunda parte se han implementado diez funcionalidades mediante
URLs, vistas, plantillas y consultas QuerySet.

También se han trabajado las relaciones entre modelos, la optimización
de consultas, las agregaciones, las páginas de error personalizadas, la
creación de datos de prueba mediante fixtures y la configuración de
Django en modo Producción.

Con estas mejoras se amplía GameLoop y se ponen en práctica los
conocimientos de URLs, Views, plantillas y acceso a bases de datos
mediante el ORM de Django.

------------------------------------------------------------------------

# Creación Aplicación Web Parte III: Templates y filtros de Django

## 26. Objetivo

En esta parte del proyecto GameLoop se trabaja la organización y
reutilización de las plantillas de Django. Se utilizan plantillas base,
herencia, bloques, plantillas parciales, etiquetas de plantilla,
operadores en condiciones, formato de fechas y filtros para mejorar la
presentación de la información.

### 27. Estructura de las plantillas

Las plantillas HTML se encuentran en `core/templates/core/`.

| Archivo | Función |
|---|---|
| `base.html` | Plantilla principal. Carga CSS y JavaScript, incluye cabecera y pie, y define los bloques `title`, `cabecera` y `content`. |
| `cabecera.html` | Contiene el logotipo y el menú de navegación superior. |
| `pie.html` | Contiene el pie de página de GameLoop. |
| `parciales/` | Contiene fragmentos reutilizables para mostrar elementos de listas y relaciones. |
| `errores/` | Contiene las páginas personalizadas para los errores HTTP 400, 403, 404 y 500. |

La plantilla `base.html` incluye las dos plantillas comunes:

```django
{% include "core/cabecera.html" %}
...
{% include "core/pie.html" %}
```

Además, define dos bloques de contenido solicitados:
- `cabecera`: permite añadir contenido específico en la zona de cabecera.
- `content`: contiene el contenido principal de cada página hija.

También define `title` para que cada página pueda personalizar el título de la pestaña del navegador.

## 28. Herencia de plantillas

Todas las páginas completas heredan de `core/base.html` mediante:

```django
{% extends "core/base.html" %}
```

Las páginas principales que utilizan esta herencia son:

- `buscar_juego.html`
- `estadisticas.html`
- `grupo_detalle.html`
- `grupos.html`
- `index.html`
- `juegos.html`
- `noticia_detalle.html`
- `noticias.html`
- `usuario_detalle.html`
- `usuarios.html`

También heredan de `base.html` las cuatro páginas de error:

- `errores/400.html`
- `errores/403.html`
- `errores/404.html`
- `errores/500.html`

Las plantillas parciales de `parciales/` no heredan de `base.html`, porque no son páginas independientes: se insertan dentro de otras plantillas mediante `{% include %}`.

## 29. Bloques de plantilla

`base.html` define los siguientes bloques:

- `title`: título de la pestaña del navegador.
- `cabecera`: contenido adicional específico de la zona de cabecera.
- `content`: contenido principal de cada página.

Ejemplo de uso en una plantilla hija:

```django
{% extends "core/base.html" %}

{% block title %}Título de la página | GameLoop{% endblock %}

{% block content %}
    <h2>Contenido de la página</h2>
{% endblock %}
```

## 30. CSS, JavaScript e imagen del logotipo

Los recursos estáticos se encuentran en `static/core/`:

| Recurso | Ruta |
|---|---|
| CSS | `static/core/css/estilos.css` |
| JavaScript | `static/core/js/script.js` |
| Logotipo | `static/core/img/logotipo.png` |

`base.html` carga CSS y JavaScript mediante la etiqueta `static`:

```django
{% load static %}
<link rel="stylesheet" href="{% static 'core/css/estilos.css' %}">
<script src="{% static 'core/js/script.js' %}" defer></script>
```

El logotipo se carga desde `cabecera.html` con la ruta real del archivo PNG:

```django
{% load static %}
<img src="{% static 'core/img/logotipo.png' %}" alt="Logotipo de GameLoop">
```

## 31. Plantillas parciales y reutilización de los bucles

Para evitar repetir código HTML dentro de los bucles, se utilizan plantillas parciales guardadas en `core/templates/core/parciales/`.

En las plantillas de listas se utiliza el patrón `for` + `include` + `empty`. Por ejemplo:

```django
{% for juego in juegos %}
    {% include "core/parciales/juego.html" %}
{% empty %}
    <p>No hay juegos registrados.</p>
{% endfor %}
```

Algunas plantillas parciales utilizadas son:

| Plantilla parcial | Contenido |
|---|---|
| `usuario.html` | Información de un usuario. |
| `juego.html` | Información de un videojuego. |
| `grupo.html` | Información de un grupo. |
| `noticia.html` | Información de una noticia. |
| `pertenencia.html` | Relación de un usuario con un grupo. |
| `comentario.html` | Comentario de una noticia. |
| `reaccion.html` | Reacción de un usuario. |
| `amistad_enviada.html` | Solicitud de amistad enviada. |
| `amistad_recibida.html` | Solicitud de amistad recibida. |
| `grupo_enlace.html` | Enlace a un grupo. |
| `usuario_grupo.html` | Usuario relacionado con un grupo. |
| `juego_grupo.html` | Juego relacionado con un grupo. |
| `usuario_juego.html` | Relación entre usuario y videojuego. |
| `noticia_relacionada.html` | Noticia relacionada. |
| `usuario_estadistica.html` | Datos estadísticos de un usuario. |
| `participante_chat.html` | Participante de un chat. |
| `chat.html` | Información de un chat. |
| `mensaje.html` | Mensaje de un chat. |
| `notificacion.html` | Notificación de un usuario. |
| `usuario_juego_detalle.html` | Detalle de la relación de un usuario con un juego. |
| `usuario_grupo_detalle.html` | Elemento de la lista de grupos de un usuario, incluyendo el enlace y su descripción. |

En `noticia_detalle.html`, tanto las reacciones como los comentarios utilizan sus parciales correspondientes:

```django
{% for reaccion in noticia.reaccion_set.all %}
    {% include "core/parciales/reaccion.html" %}
{% empty %}
    <li>Esta noticia todavía no tiene reacciones.</li>
{% endfor %}
```

```django
{% for comentario in noticia.comentarios.all %}
    {% include "core/parciales/comentario.html" %}
{% empty %}
    <li>Esta noticia todavía no tiene comentarios.</li>
{% endfor %}
```

En `usuario_detalle.html`, los grupos del usuario también se muestran mediante una plantilla parcial. De esta forma, todo el HTML de cada elemento del bucle queda separado:

```django
{% for grupo in usuario.grupos.all %}
    {% include "core/parciales/usuario_grupo_detalle.html" %}
{% empty %}
    <li>No pertenece a grupos.</li>
{% endfor %}
```

El archivo `parciales/usuario_grupo_detalle.html` contiene:

```django
<li>
    {% include "core/parciales/grupo_enlace.html" %}
    — {{ grupo.descripcion|truncatewords:20 }}
</li>
```

Así se reutiliza `grupo_enlace.html` y se mantiene la descripción dentro de la plantilla parcial del elemento.

## 32. Template tags utilizados

En el proyecto se utilizan, entre otras, las siguientes etiquetas de plantilla de Django:

| Template tag | Ubicación | Función |
|---|---|---|
| `extends` | Plantillas de páginas, por ejemplo `usuarios.html` y `noticia_detalle.html` | Heredar de `base.html`. |
| `block` | `base.html` y plantillas hijas | Definir y rellenar bloques. |
| `include` | `base.html`, listados y detalles | Incluir plantillas parciales. |
| `if` | `usuario_detalle.html`, `grupo_detalle.html` y parciales | Evaluar condiciones. |
| `else` | `usuario_detalle.html` y otras plantillas | Mostrar una alternativa. |
| `for` | `usuarios.html`, `juegos.html`, `noticias.html` y otras | Recorrer listas de objetos. |
| `empty` | Bucles de listados y detalles | Mostrar contenido cuando el bucle no tiene elementos. |
| `url` | `base.html` y distintas plantillas | Generar enlaces a rutas de Django. |
| `load` | `base.html` y `cabecera.html` | Cargar bibliotecas de etiquetas. |
| `static` | `base.html` y `cabecera.html` | Obtener rutas de archivos estáticos. |

Se supera el mínimo de cinco template tags diferentes. Además, se utilizan expresamente las estructuras `if/else` y `for/empty`.

## 33. Operadores utilizados en las condiciones `if`

En las condiciones de las plantillas se utilizan estos operadores:

| Operador | Ubicación | Finalidad |
|---|---|---|
| `==` | `usuario_detalle.html` | Comprobar si el idioma configurado es igual a `"es"`. |
| `>` | `usuario_detalle.html` | Comprobar si las horas totales son mayores que cero. |
| `>=` | `usuario_detalle.html` | Comprobar si el nivel es igual o superior a diez. |
| `<` | `usuario_detalle.html` | Comprobar si la puntuación media es inferior a cinco. |
| `!=` | `usuario_detalle.html` | Comprobar que los juegos favoritos no sean cero y que el correo no esté vacío. |
| `not` | `parciales/grupo_enlace.html` | Comprobar que el elemento actual no sea el último mediante `not forloop.last`. |

Se utilizan seis operadores diferentes, por lo que se supera el mínimo de cinco solicitado.

## 34. Formato de fechas

Se utiliza el filtro `date` de Django para mostrar las fechas en un formato legible.

Los formatos utilizados son:

- `d/m/Y`: día, mes y año.
- `d/m/Y H:i`: día, mes, año, hora y minutos.

Ejemplos:

```django
{{ juego.fecha_lanzamiento|date:'d/m/Y' }}
{{ noticia.fecha_publicacion|date:'d/m/Y H:i' }}
```

El formato se aplica en las plantillas de detalles y en las plantillas parciales que muestran fechas, como `grupo_detalle.html`, `noticia_detalle.html`, `usuario_detalle.html`, `parciales/juego.html`, `parciales/grupo.html`, `parciales/comentario.html` y `parciales/reaccion.html`, entre otras.

La configuración regional del proyecto se establece en `settings.py`:

```python
LANGUAGE_CODE = 'es-es'
TIME_ZONE = 'Europe/Madrid'
USE_I18N = True
USE_TZ = True
```

## 35. Template filters utilizados

Se utilizan trece filtros diferentes de Django:

| Filtro | Ubicación de ejemplo | Función |
|---|---|---|
| `default` | `estadisticas.html`, `grupo_detalle.html` y parciales | Mostrar un valor alternativo si el valor está vacío. |
| `date` | `noticia_detalle.html`, `grupo_detalle.html` y parciales | Dar formato a fechas y horas. |
| `floatformat` | `estadisticas.html`, `usuario_detalle.html` y parciales de usuario | Mostrar números decimales con una precisión determinada. |
| `upper` | `usuario_detalle.html`, `parciales/usuario.html` | Convertir texto a mayúsculas. |
| `lower` | `usuario_detalle.html`, `parciales/usuario.html` | Convertir texto a minúsculas. |
| `title` | `grupo_detalle.html`, `noticia_detalle.html` y parciales | Poner en mayúscula la primera letra de cada palabra. |
| `capfirst` | `usuario_detalle.html` y parciales | Poner en mayúscula la primera letra del texto. |
| `truncatechars` | `usuario_detalle.html`, `parciales/usuario.html`, `parciales/noticia.html` | Limitar el texto a un número de caracteres. |
| `truncatewords` | `parciales/juego.html`, `parciales/grupo.html` y otros | Limitar el texto a un número de palabras. |
| `length` | `usuario_detalle.html`, `parciales/usuario.html` | Obtener la longitud de una cadena o colección. |
| `yesno` | `usuario_detalle.html` y parciales | Mostrar valores booleanos como textos afirmativos o negativos. |
| `linebreaksbr` | `grupo_detalle.html`, `noticia_detalle.html` | Convertir saltos de línea en etiquetas HTML `<br>`. |
| `wordcount` | `parciales/juego.html` | Contar las palabras de una descripción. |

Con estos trece filtros diferentes se supera el mínimo de diez solicitado.

## 36. Comprobaciones de la estructura final

Se han aplicado las siguientes correcciones a la estructura de plantillas:

1. `base.html` incluye `cabecera.html` y `pie.html`, evitando duplicar el menú de navegación.
2. `cabecera.html` utiliza la ruta correcta del logotipo existente: `core/img/logotipo.png`.
3. Las páginas de error `400.html`, `403.html`, `404.html` y `500.html` heredan de `core/base.html`.
4. En `noticia_detalle.html`, los bucles de reacciones y comentarios incluyen `parciales/reaccion.html` y `parciales/comentario.html`, respectivamente.
5. En `usuario_detalle.html`, el bucle de grupos incluye `parciales/usuario_grupo_detalle.html`, que contiene el HTML de cada elemento y reutiliza `grupo_enlace.html`.
6. Se mantienen los bloques `cabecera` y `content` en la plantilla base para que las páginas hijas puedan incorporar su contenido.

Las plantillas parciales no heredan de `base.html` porque son fragmentos que se insertan en otras plantillas mediante `include`.

## 37. Conclusión de la Parte III

En esta parte se ha organizado la presentación de GameLoop mediante una plantilla base común, plantillas de cabecera y pie de página, herencia, bloques y plantillas parciales.

También se han incorporado condiciones `if/else`, bucles `for/empty`, seis operadores diferentes en condiciones, formato de fechas mediante el filtro `date` y trece filtros de plantilla.

La documentación identifica las etiquetas, operadores, fechas y filtros utilizados, así como ejemplos y ubicaciones de los archivos correspondientes.

---

# Creación Aplicación Web Parte IV: CRUD, formularios y validaciones

## 38. Objetivo

En esta cuarta parte del proyecto GameLoop se han implementado seis operaciones CRUD mediante Django. Cada CRUD permite crear, consultar, buscar, modificar y eliminar registros de los modelos principales de la aplicación.

Los modelos sobre los que se han desarrollado estas funcionalidades son:

- Juego.
- Grupo.
- Noticia.
- Comentario.
- Amistad.
- Notificacion.

Para implementar estas operaciones se han utilizado formularios de Django (`forms.py`), vistas (`views.py`), rutas (`urls.py`) y plantillas HTML.

Además, se han incorporado validaciones de datos, búsquedas avanzadas mediante varios campos y diferentes tipos de widgets para mejorar la interacción con los formularios.

## 39. Estructura de los CRUD

Los archivos relacionados con los CRUD se organizan de la siguiente manera:

```text
core/
├── forms.py
├── views.py
├── urls.py
└── templates/
    └── core/
        ├── crud_juegos/
        │   ├── lista.html
        │   ├── formulario.html
        │   └── eliminar.html
        ├── crud_grupos/
        │   ├── lista.html
        │   ├── formulario.html
        │   └── eliminar.html
        ├── crud_noticias/
        │   ├── lista.html
        │   ├── formulario.html
        │   └── eliminar.html
        ├── crud_comentarios/
        │   ├── lista.html
        │   ├── formulario.html
        │   └── eliminar.html
        ├── crud_amistades/
        │   ├── lista.html
        │   ├── formulario.html
        │   └── eliminar.html
        └── crud_notificaciones/
            ├── lista.html
            ├── formulario.html
            └── eliminar.html
```

### 39.1. Formularios

Los formularios se encuentran centralizados en `core/forms.py`.

Se utilizan principalmente formularios basados en `forms.ModelForm`, que permiten generar automáticamente campos a partir de los modelos de Django.

Para las búsquedas se utilizan formularios `forms.Form`, ya que permiten definir criterios de filtrado sin crear ni modificar registros.

Los formularios implementan widgets personalizados para controlar la presentación de los campos, así como métodos `clean_<campo>()` y validaciones generales para comprobar los datos introducidos.

### 39.2. Vistas

Las vistas se encuentran en `core/views.py`.

Cada CRUD dispone de cuatro vistas:

- **Listado y búsqueda:** recupera los registros y permite filtrarlos.
- **Creación:** muestra un formulario y guarda el nuevo registro si los datos son válidos.
- **Edición:** recupera un registro existente y permite modificarlo.
- **Eliminación:** muestra una confirmación y elimina el registro cuando se confirma mediante una petición POST.

Para implementar estas operaciones se utilizan funciones como:

- `render()`: muestra una plantilla HTML.
- `get_object_or_404()`: recupera un objeto o devuelve un error 404.
- `redirect()`: redirige al usuario después de una operación.
- `filter()`: aplica los criterios de búsqueda.
- `order_by()`: ordena los resultados.

### 39.3. Plantillas

Cada CRUD dispone de tres plantillas HTML:

| Plantilla | Función |
|---|---|
| `lista.html` | Muestra los registros y el formulario de búsqueda. |
| `formulario.html` | Permite crear o modificar registros y muestra los errores de validación. |
| `eliminar.html` | Solicita confirmación antes de eliminar un registro. |

Las plantillas heredan de `core/base.html` y utilizan el bloque `content` para mostrar el contenido principal.

Los formularios incluyen el token `{% csrf_token %}` para proteger las peticiones POST frente a ataques CSRF.

## 40. CRUD de Juegos

El CRUD de Juegos permite gestionar los videojuegos registrados en GameLoop.

### 40.1. Operaciones implementadas

- Crear videojuegos.
- Consultar el listado de videojuegos.
- Buscar videojuegos mediante diferentes campos.
- Modificar los datos de un videojuego.
- Eliminar videojuegos previa confirmación.

### 40.2. Campos del formulario

Se utilizan los siguientes campos del modelo `Juego`:

- `nombre`
- `descripcion`
- `genero`
- `imagen`
- `fecha_lanzamiento`
- `plataformas`

### 40.3. Validaciones

Se han implementado las siguientes validaciones:

- El nombre debe tener al menos tres caracteres.
- El género debe corresponder a una opción válida del formulario.
- Los campos obligatorios deben completarse correctamente.
- Los campos de fecha y URL deben respetar el formato esperado por Django.

### 40.4. Búsqueda

El formulario de búsqueda permite localizar videojuegos mediante tres criterios:

- Nombre.
- Género.
- Plataforma.

Los filtros se aplican mediante consultas QuerySet.

### 40.5. Plantillas

Ubicación: `core/templates/core/crud_juegos/`

- `lista.html`
- `formulario.html`
- `eliminar.html`

## 41. CRUD de Grupos

El CRUD de Grupos permite administrar las comunidades de usuarios de GameLoop.

### 41.1. Operaciones implementadas

- Crear grupos.
- Consultar el listado de grupos.
- Buscar grupos.
- Modificar la información de un grupo.
- Eliminar grupos previa confirmación.

### 41.2. Campos del formulario

Se utilizan los campos:

- `nombre`
- `descripcion`
- `imagen`
- `juegos`

El campo `juegos` permite seleccionar los videojuegos asociados al grupo.

### 41.3. Validaciones

Se han incorporado las siguientes validaciones:

- El nombre del grupo debe tener al menos tres caracteres.
- El nombre es obligatorio.
- Los campos de URL deben respetar el formato correspondiente.
- La selección de juegos debe corresponder a registros existentes.

### 41.4. Búsqueda

El formulario permite buscar grupos mediante:

- Nombre.
- Descripción.
- Fecha de creación.

### 41.5. Plantillas

Ubicación: `core/templates/core/crud_grupos/`

- `lista.html`
- `formulario.html`
- `eliminar.html`

## 42. CRUD de Noticias

El CRUD de Noticias permite gestionar las publicaciones relacionadas con videojuegos y grupos.

### 42.1. Operaciones implementadas

- Crear noticias.
- Consultar las noticias existentes.
- Buscar noticias mediante diferentes criterios.
- Editar noticias.
- Eliminar noticias previa confirmación.

### 42.2. Campos del formulario

Se utilizan los campos:

- `titulo`
- `contenido`
- `autor`
- `grupo`
- `juego`

El formulario permite seleccionar el autor, el grupo asociado y el videojuego relacionado con la noticia.

El grupo es opcional, de acuerdo con la definición del modelo.

### 42.3. Validaciones

Se han implementado las siguientes validaciones:

- El título debe tener al menos cinco caracteres.
- El contenido debe tener al menos veinte caracteres.
- El título y el contenido son obligatorios.
- Las relaciones con los usuarios y videojuegos deben corresponder a registros existentes.

### 42.4. Búsqueda

El formulario permite buscar noticias mediante:

- Título.
- Autor.
- Videojuego asociado.

### 42.5. Plantillas

Ubicación: `core/templates/core/crud_noticias/`

- `lista.html`
- `formulario.html`
- `eliminar.html`

## 43. CRUD de Comentarios

El CRUD de Comentarios permite administrar los comentarios publicados por los usuarios en las noticias.

### 43.1. Operaciones implementadas

- Crear comentarios.
- Consultar los comentarios registrados.
- Buscar comentarios.
- Modificar comentarios.
- Eliminar comentarios previa confirmación.

### 43.2. Campos del formulario

Se utilizan los campos:

- `contenido`
- `usuario`
- `noticia`

De esta forma, cada comentario queda relacionado con un usuario y con una noticia.

### 43.3. Validaciones

Se han implementado las siguientes validaciones:

- El comentario debe tener al menos tres caracteres.
- El comentario no puede superar los mil caracteres.
- El contenido es obligatorio.
- El usuario y la noticia deben corresponder a registros existentes.

### 43.4. Búsqueda

El formulario permite buscar comentarios mediante:

- Contenido.
- Usuario.
- Noticia relacionada.

### 43.5. Plantillas

Ubicación: `core/templates/core/crud_comentarios/`

- `lista.html`
- `formulario.html`
- `eliminar.html`

## 44. CRUD de Amistades

El CRUD de Amistades permite gestionar las solicitudes y relaciones de amistad entre los usuarios.

### 44.1. Operaciones implementadas

- Crear solicitudes de amistad.
- Consultar las amistades existentes.
- Buscar amistades.
- Modificar el estado de una amistad.
- Eliminar amistades previa confirmación.

### 44.2. Campos del formulario

Se utilizan los campos:

- `usuario_origen`
- `usuario_destino`
- `estado`

Los dos primeros permiten seleccionar los usuarios que participan en la relación.

El estado permite representar la situación de la solicitud.

### 44.3. Validaciones

Se han incorporado las siguientes comprobaciones:

- El usuario de origen y el usuario de destino deben ser diferentes.
- El estado debe corresponder a una de las opciones disponibles en el formulario.
- Los usuarios seleccionados deben existir en la base de datos.

Las opciones de estado utilizadas en el formulario son:

- `pendiente`
- `aceptada`
- `rechazada`

Estas opciones se definen en el formulario, ya que el campo `estado` del modelo `Amistad` está declarado como un `CharField` con valor predeterminado, sin un atributo `choices` en la definición del modelo.

### 44.4. Búsqueda

El formulario permite localizar amistades mediante:

- Usuario de origen.
- Usuario de destino.
- Estado de la solicitud.

### 44.5. Plantillas

Ubicación: `core/templates/core/crud_amistades/`

- `lista.html`
- `formulario.html`
- `eliminar.html`

## 45. CRUD de Notificaciones

El CRUD de Notificaciones permite gestionar los avisos asociados a los usuarios de GameLoop.

### 45.1. Operaciones implementadas

- Crear notificaciones.
- Consultar las notificaciones registradas.
- Buscar notificaciones.
- Modificar notificaciones.
- Eliminar notificaciones previa confirmación.

### 45.2. Campos del formulario

Se utilizan los campos:

- `tipo`
- `mensaje`
- `usuario`
- `leida`

El campo `tipo` utiliza las opciones definidas en el modelo `Notificacion`:

- `amistad`
- `comentario`
- `mensaje`
- `grupo`

El campo `leida` se representa mediante una casilla de verificación para indicar si la notificación ha sido leída.

### 45.3. Validaciones

Se han implementado las siguientes validaciones:

- El mensaje debe tener al menos cinco caracteres.
- El mensaje no puede superar los quinientos caracteres.
- El tipo debe corresponder a una de las opciones definidas en el modelo.
- El usuario debe existir y es obligatorio.

### 45.4. Búsqueda

El formulario permite buscar notificaciones mediante:

- Tipo.
- Contenido del mensaje.
- Usuario destinatario.

### 45.5. Plantillas

Ubicación: `core/templates/core/crud_notificaciones/`

- `lista.html`
- `formulario.html`
- `eliminar.html`

## 46. Widgets utilizados en los formularios

Se han personalizado los widgets de los formularios para adaptar la entrada de datos al tipo de campo.

Los widgets utilizados incluyen:

| Widget de Django | Tipo de control | Uso |
|---|---|---|
| `TextInput` | Campo de texto | Introducir nombres, títulos y criterios de búsqueda. |
| `Textarea` | Área de texto | Introducir descripciones, noticias, comentarios y mensajes. |
| `Select` | Lista desplegable | Seleccionar géneros, usuarios, juegos, noticias, estados y tipos. |
| `URLInput` | Campo URL | Introducir direcciones de imágenes o páginas web. |
| `DateInput` | Selector de fecha | Introducir fechas de lanzamiento. |
| `CheckboxSelectMultiple` | Casillas de selección múltiple | Seleccionar varios juegos asociados a un grupo. |
| `CheckboxInput` | Casilla de verificación | Indicar si una notificación está leída. |

Se han utilizado más de seis tipos de widgets diferentes, superando el mínimo establecido en el ejercicio.

Los widgets se personalizan mediante el atributo `widgets` de la clase `Meta` de cada `ModelForm` o mediante la definición directa de campos en los formularios de búsqueda.

También se utilizan clases CSS de Bootstrap, como `form-control`, `form-select` y `form-check-input`, para mantener una presentación uniforme.

## 47. Validación de formularios

La validación se realiza en el servidor mediante los mecanismos de formularios de Django.

Se utilizan dos tipos principales de validación:

### 47.1. Validación de campos individuales

Se implementa mediante métodos con el formato `clean_<nombre_campo>()`.

Por ejemplo:

```python
def clean_mensaje(self):
    mensaje = self.cleaned_data.get("mensaje", "").strip()

    if len(mensaje) < 5:
        raise forms.ValidationError(
            "El mensaje debe tener al menos 5 caracteres."
        )

    return mensaje
```

Este mecanismo permite comprobar el contenido de un campo antes de guardar el formulario.

### 47.2. Validación general del formulario

Se utiliza el método `clean()` cuando es necesario comparar varios campos.

Por ejemplo, en el formulario de amistades se comprueba que el usuario de origen no sea el mismo que el usuario de destino.

### 47.3. Visualización de errores

Las plantillas de los formularios muestran los errores generados por Django junto a los campos correspondientes.

También se muestran los errores generales del formulario mediante `form.non_field_errors`.

Los registros solamente se guardan cuando `form.is_valid()` devuelve `True`.

La eliminación se realiza mediante una petición POST después de mostrar una página de confirmación.

## 48. URLs de los CRUD

Las rutas de los seis CRUD se encuentran definidas en `core/urls.py`.

| CRUD | Listado | Creación | Edición | Eliminación |
|---|---|---|---|---|
| Juegos | `/crud/juegos/` | `/crud/juegos/crear/` | `/crud/juegos/editar/<id>/` | `/crud/juegos/eliminar/<id>/` |
| Grupos | `/crud/grupos/` | `/crud/grupos/crear/` | `/crud/grupos/editar/<id>/` | `/crud/grupos/eliminar/<id>/` |
| Noticias | `/crud/noticias/` | `/crud/noticias/crear/` | `/crud/noticias/editar/<id>/` | `/crud/noticias/eliminar/<id>/` |
| Comentarios | `/crud/comentarios/` | `/crud/comentarios/crear/` | `/crud/comentarios/editar/<id>/` | `/crud/comentarios/eliminar/<id>/` |
| Amistades | `/crud/amistades/` | `/crud/amistades/crear/` | `/crud/amistades/editar/<id>/` | `/crud/amistades/eliminar/<id>/` |
| Notificaciones | `/crud/notificaciones/` | `/crud/notificaciones/crear/` | `/crud/notificaciones/editar/<id>/` | `/crud/notificaciones/eliminar/<id>/` |

El parámetro `<id>` representa el identificador del registro que se quiere modificar o eliminar. En el código se utiliza el conversor `<int:...>` de Django con el nombre específico de cada vista.

## 49. Vistas y nombres de las operaciones

Las vistas implementadas en `core/views.py` siguen una estructura común.

| CRUD | Listado | Creación | Edición | Eliminación |
|---|---|---|---|---|
| Juegos | `crud_juegos` | `crear_juego` | `editar_juego` | `eliminar_juego` |
| Grupos | `crud_grupos` | `crear_grupo` | `editar_grupo` | `eliminar_grupo` |
| Noticias | `crud_noticias` | `crear_noticia` | `editar_noticia` | `eliminar_noticia` |
| Comentarios | `crud_comentarios` | `crear_comentario` | `editar_comentario` | `eliminar_comentario` |
| Amistades | `crud_amistades` | `crear_amistad` | `editar_amistad` | `eliminar_amistad` |
| Notificaciones | `crud_notificaciones` | `crear_notificacion` | `editar_notificacion` | `eliminar_notificacion` |

Las vistas de listado reciben los criterios de búsqueda mediante `request.GET`. Las vistas de creación y edición procesan los datos enviados mediante `request.POST`.

Después de guardar o eliminar un registro correctamente, se utiliza `redirect()` para regresar al listado correspondiente.

## 50. Comprobación de los CRUD

Para verificar el funcionamiento de las funcionalidades se deben realizar pruebas de las cuatro operaciones de cada modelo.

| Operación | Comprobación |
|---|---|
| Create | Crear un registro y comprobar que aparece en el listado. |
| Read | Consultar los registros existentes y utilizar los filtros de búsqueda. |
| Update | Modificar un registro y comprobar que los cambios se guardan. |
| Delete | Confirmar la eliminación y comprobar que el registro desaparece. |

También se deben probar los formularios con datos incorrectos para comprobar que las validaciones muestran los errores correspondientes y evitan guardar registros no válidos.

Para realizar las pruebas de las relaciones es necesario disponer de registros relacionados, como usuarios, juegos, noticias y grupos.

### 50.1. Capturas de las pruebas

Se recopilan capturas de pantalla para demostrar el funcionamiento de los formularios, las búsquedas, las modificaciones, las eliminaciones y las validaciones.

Las capturas se organizan por funcionalidad y permiten comprobar visualmente las operaciones implementadas.

## 51. Organización del trabajo mediante ramas Git

Para mantener separado el desarrollo de cada CRUD se utilizan ramas independientes:

- `crud-juegos`
- `crud-grupos`
- `crud-noticias`
- `crud-comentarios`
- `crud-amistades`
- `crud-notificaciones`

Cada rama contiene los cambios relacionados con el CRUD correspondiente.

Los cambios se registran mediante commits y se sincronizan con el repositorio remoto mediante `git push`.

Esta organización permite separar el desarrollo de cada funcionalidad y facilita su revisión.

## 52. Conclusión de la Parte IV

En esta parte se han incorporado seis CRUD completos a GameLoop, utilizando formularios, vistas, rutas y plantillas de Django.

Se han implementado operaciones de creación, consulta, búsqueda, modificación y eliminación para los modelos Juego, Grupo, Noticia, Comentario, Amistad y Notificacion.

También se han añadido validaciones de campos, mensajes de error, búsquedas mediante varios criterios y diferentes widgets personalizados.

Con estas funcionalidades, GameLoop amplía su capacidad de gestión de datos y permite administrar desde la interfaz web las principales entidades de la aplicación.
