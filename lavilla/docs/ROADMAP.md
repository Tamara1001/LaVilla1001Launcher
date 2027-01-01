# Roadmap

Cada etapa termina cuando se cumple su **Listo cuando**. No se pasa a la siguiente antes, salvo los trámites, que van en paralelo.

## Etapa 0 — Planificación ✅

- [x] Base elegida, especificación, arquitectura, catálogo borrador.

## Etapa 1 — Las cinco versiones, sin tocar código

Probar los bundles como `.mrpack` comunes. Si una combinación falla, mejor saberlo antes de programar. Ya sirven para los jugadores.

- [ ] Herramienta que genere un `.mrpack` por versión desde `bundles.json` y `mods.json`, sumando las librerías.
- [ ] Comprobar las dependencias de cada versión y de cada bundle solo sobre la Base.
- [ ] Probar en el juego Liviana, Social, Animada, Survival y Tami.
- [ ] Ver si el servidor se ve bien en Liviana, Social y Survival, que no llevan EMF, ETF ni Continuity. Si no, pasan a la Base.
- [ ] Probar los mods nuevos, primero 3D Skin Layers y Bobby (PREGUNTAS).
- [ ] Probar Liviana en una PC floja y anotar FPS y memoria.

**Listo cuando:** las cinco entran al servidor, se ve bien el pack y se escucha la voz.

## Etapa 2 — Prism propio compilando

- [ ] Importar Prism 12.0.0 (ARQUITECTURA, «Repositorio»).
- [ ] Dejar en GitHub Actions solo Windows-MSVC y lograr una compilación **sin cambios**.
- [ ] Nombre, íconos, claves vacías y direcciones propias.
- [ ] Comprobar que convive con un Prism instalado sin compartir datos.

**Listo cuando:** el `.zip` bajado de Actions abre con el nombre y el ícono de La Villa.

## Etapa 3 — Jugar

La primera que se puede mostrar. Todavía fea.

- [ ] Cuenta no premium desde el primer uso.
- [ ] Leer el catálogo y sincronizar los archivos, con sus pruebas.
- [ ] `VillaWindow`: versión, interruptores y Jugar. Botón Avanzado.
- [ ] Java 25 y memoria automáticos; entrada directa al servidor.
- [ ] Conservar opciones, teclas y mods del jugador al actualizar.

**Listo cuando:** en una PC sin Minecraft ni Java se pasa del `.zip` al lobby sin ayuda, y actualizar el catálogo no pierde nada.

## Etapa 4 — Sello

- [ ] Prueba mínima: un canal registrado por un mod y visto por Mod Detector a través de Velocity, todo en local.
- [ ] Mod Sello: revisión, versión, estado y lista de aviso, solo en La Villa.
- [ ] Aviso de privacidad y vista de lo que se informa.
- [ ] Ensayo de torneo con una instalación original, una modificada y una sin launcher.

**Listo cuando:** el staff distingue los tres casos y nadie es expulsado por error.

La prueba mínima se puede adelantar: no depende del launcher.

## Etapa 5 — Arte de La Villa

- [ ] Maqueta de Inicio y Primera vez, **aprobada por Tamara antes de programarla**.
- [ ] Fondos, botones, tipografía, estados de carga y error.
- [ ] Textos revisados, escalas de pantalla de 100 a 200 % y uso con teclado.

**Listo cuando:** Tamara la aprueba viéndola andar.

## Etapa 6 — Beta con amigos

- [ ] Instalador, portable y actualización del propio launcher.
- [ ] Subir Touch'n Motion a la release, con su licencia y el enlace a su código.
- [ ] Página de descarga, con el aviso de Windows explicado y los SHA-256.
- [ ] Entre cinco y diez personas, con PCs distintas; errores anotados como *issues*.

**Listo cuando:** pasa una semana sin errores que impidan jugar y al menos una actualización llegó bien a todos.

## Etapa 7 — Lanzamiento

- [ ] Login premium, si Microsoft ya aprobó.
- [ ] Bundle Permitidos: Litematica, MaLiLib y gamma-utils, que ya tienen versión 26.3.
- [ ] Guía para jugadores en la wiki y anuncio.

## En paralelo: aprobación de Microsoft

1. Tamara registra la aplicación en Microsoft Entra, con su cuenta.
2. Se intenta un inicio de sesión, que falla, y recién ahí se manda el [formulario](https://aka.ms/mce-reviewappid).
3. Conviene esperar a la Etapa 2, para tener nombre y página que mostrar.

Puede tardar o ser rechazado. Si pasa, los premium siguen usando los `.mrpack` en Modrinth o Prism.

## Después

Linux y Mac, noticias y eventos en el inicio, packs ajenos en el Sello, exigencia automática en torneos, otros idiomas.

## Riesgos

| Riesgo | Qué hacemos |
|---|---|
| Microsoft rechaza la aplicación por admitir cuentas no premium | Riesgo aceptado. Beta sin premium; `.mrpack` para los premium |
| Antivirus o Windows desconfían del `.exe` sin firmar | SHA-256 publicados, compilación a la vista; evaluar una firma si molesta |
| Prism cambia y cuesta traer sus mejoras | Cambios mínimos en sus archivos; seguir solo versiones publicadas |
| Un mod se rompe al pasar de versión de Minecraft | El catálogo fija versiones exactas; se cambia cuando el servidor cambia |
| Falsos culpables por el Sello | Nunca alcanza solo para sancionar |

## Primera sesión

1. Leer `CLAUDE.md`, este documento y `PREGUNTAS.md`.
2. Correr `python -X utf8 lavilla/herramientas/verificar_catalogo.py`.
3. Empezar la Etapa 1 por la herramienta que genera los `.mrpack`. El formato ya está resuelto en `scripts/modpack/armar.py` del repo privado `LaVilla1001`.
4. Dejar los cinco archivos para que Tamara los pruebe y, mientras tanto, seguir con la Etapa 2.
