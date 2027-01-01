# CLAUDE.md — La Villa 1001 Launcher

Fork de Prism Launcher 12 para la red de Minecraft La Villa 1001. **Este repositorio es público.**

## Al empezar una sesión

1. Leer `lavilla/docs/ROADMAP.md`: la primera etapa sin terminar es la que sigue.
2. Leer `lavilla/docs/ESPECIFICACION.md` y, si se toca código, `ARQUITECTURA.md`. Para la identificación ante el staff, `SELLO.md`.
3. Al terminar, marcar lo hecho en el ROADMAP y anotar las decisiones nuevas en `DECISIONES.md`.

## Reglas

- **Nada privado acá**: ni contraseñas, claves, IPs internas, datos de jugadores, rutas del host ni el protocolo del staff. Eso vive en el repo privado `LaVilla1001` (`D:\Archivos\LaVilla1001`).
- El `client ID` de Microsoft puede ser público; un `client secret`, nunca.
- No usar las claves de API de Prism: van vacías o propias (ver ARQUITECTURA).
- Lo propio va en `lavilla/` y en `launcher/ui/lavilla/` y `launcher/lavilla/`. En los archivos de Prism, el cambio mínimo, para poder traer sus actualizaciones sin pelearse.
- El perfil «LaVilla1001-1.2.0-mc26.3» de Modrinth es la base que anda: no tocarlo.
- Mods nuevos: nada que dé ventaja. Lo permitido por el Staff va en el bundle «Permitidos», apagado.
- Carga no es funciona: cada versión se prueba en el juego antes de darla por buena.
- No publicar releases ni avisar a jugadores sin que Tamara lo pida.

## Entorno

- Windows. Node, Python, Java 25, git y `gh` ya están. **No** hay CMake, Qt ni Visual Studio: se compila en GitHub Actions. La PC se colgó con tareas pesadas y queda poco disco; preguntar antes de instalar el entorno de C++.
- Commits chicos, en español, un tema por commit. El repo usa el correo `noreply` de GitHub.
- Idioma: español rioplatense, tono directo. El código de Prism está en inglés: los nombres en el código siguen en inglés y los textos para el jugador, en español.

## Comprobar el catálogo

`python -X utf8 lavilla/herramientas/verificar_catalogo.py`
