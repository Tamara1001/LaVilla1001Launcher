# Arquitectura

Revisado contra Prism Launcher **12.0.0** (commit `9e44e92`) el 1/1/2027. Los números de línea son de esa versión.

## Piezas

| Pieza | Qué es | Dónde |
|---|---|---|
| Launcher | Fork de Prism (C++23, Qt 6) con pantalla de inicio propia | raíz del repo |
| Catálogo | JSON con versiones, bundles y archivos con su hash | `lavilla/catalogo/` |
| Herramientas | Scripts que arman y verifican el catálogo | `lavilla/herramientas/` |
| Sello | Mod de Fabric que informa al servidor (ver [SELLO](SELLO.md)) | `lavilla/sello/` |

## Repositorio

La raíz es el árbol de Prism, para traer sus cambios con `git merge`. Lo propio vive aparte:

```
README.md, CLAUDE.md     nuestros (el README de Prism pasa a README.prism.md)
launcher/ui/lavilla/     pantallas propias
launcher/lavilla/        catálogo, sincronización, estado
lavilla/                 docs, catálogo, herramientas, sello, arte
(resto)                  Prism, con cambios mínimos
```

Importar Prism, una sola vez:

```bash
git remote add upstream https://github.com/PrismLauncher/PrismLauncher.git
git fetch upstream tag 12.0.0
git merge --allow-unrelated-histories 12.0.0
```

Van a chocar `README.md`, donde queda el nuestro, y `.gitignore`, donde se juntan los dos. Después, `git submodule update --init --recursive`.

Se siguen las versiones publicadas de Prism, no su rama de desarrollo.

## Qué se cambia de Prism

### Identidad

- `program_info/CMakeLists.txt`: `Launcher_CommonName` (`LaVilla1001Launcher`), `Launcher_DisplayName` (`La Villa 1001 Launcher`), `Launcher_AppID`, `Launcher_Domain`, `Launcher_Git`. Conservar los créditos de Prism, PolyMC y MultiMC en `Launcher_Copyright`.
- `Launcher_APP_BINARY_NAME` en `CMakeLists.txt`. Varios archivos de `program_info/` llevan ese nombre o el `AppID` (`.ico`, `.rc.in`, `.qrc.in`, `.manifest.in`, `.svg`): hay que renombrarlos a la vez.
- Con nombre propio, los datos van a otra carpeta y no se mezclan con un Prism instalado. **Comprobarlo.**

### Claves y direcciones (`CMakeLists.txt`)

| Variable | Valor |
|---|---|
| `Launcher_MSA_CLIENT_ID` | vacío en la beta; después, el propio |
| `Launcher_CURSEFORGE_API_KEY` | vacío: no usamos CurseForge |
| `Launcher_IMGUR_CLIENT_ID` | vacío |
| `Launcher_UPDATER_GITHUB_REPO` | este repositorio |
| `Launcher_BUILD_ARTIFACT` | nombre propio; sin él no se compila el actualizador |
| `Launcher_META_URL` | el de Prism por ahora (Minecraft, Fabric y Java) |
| Noticias, ayuda, Discord, errores | los de La Villa |

### Cuentas

Sin `client ID`, Prism desactiva solo la capacidad `SupportsMSA`. Hoy exige una cuenta Microsoft antes de permitir una sin conexión, en tres lugares:

- `launcher/ui/pages/global/AccountListPage.cpp:143`
- `launcher/LaunchController.cpp:96`
- `launcher/Application.cpp:1266` (asistente inicial)

Ya existe `MinecraftAccount::createOffline(nombre)`; la pantalla propia lo usa directamente. Como referencia está [FreesmLauncher](https://github.com/FreesmTeam/FreesmLauncher), fork GPL-3.0 activo que resolvió lo mismo (3.1.0, diciembre de 2026).

### Inicio

`Application::showMainWindow()` (`launcher/Application.cpp:1695`) abre la ventana de Prism. Se agrega `VillaWindow` y se abre esa; el botón Avanzado llama a la original. Se hace con Qt Widgets, como el resto, sin sumar otro motor de interfaz.

### Lo que Prism ya resuelve

- Instalar Minecraft y Fabric, y bajar Java (`AutomaticJavaDownload`, `launch/AutoInstallJava`). Falta confirmar que elige **Java 25** para 26.3.
- Entrar directo al servidor: ajustes de instancia `JoinServerOnLaunch` y `JoinServerOnLaunchAddress`.
- Descargas en paralelo con verificación: `net/NetJob`, `net/ChecksumValidator`.
- Instalador por usuario, sin administrador: `program_info/win_install.nsi.in`.
- Línea de comandos para pruebas: `--launch`, `--server`, `--offline`, `--import`, `--dir`.

## Catálogo

### Fuente

- `bundles.json`: versiones, bundles y qué mods lleva cada uno. Se edita a mano.
- `mods.json`: versión exacta, enlace de Modrinth, tamaño y SHA-512 de cada archivo. Es una copia de la lista del modpack 1.3.0; después la actualiza una herramienta.

### Publicado

Una herramienta junta los dos en un `catalogo.json` que se sube como archivo de una release. El launcher lee ese:

```json
{
  "formato": 1,
  "revision": 12,
  "minecraft": "26.3",
  "fabric": "0.20.1",
  "launcherMinimo": "1.0.0",
  "servidor": "lavilla1001.holy.gg",
  "versiones": [{ "id": "social", "nombre": "Social", "recomendada": true, "bundles": ["voz", "emotes", "comodidades"] }],
  "bundles": [{ "id": "voz", "nombre": "Voz", "descripcion": "…", "requiere": [], "archivos": ["mods/…jar"] }],
  "archivos": [{ "ruta": "mods/…jar", "sha512": "…", "tamano": 123, "url": "https://cdn.modrinth.com/…" }],
  "packs": { "orden": ["…"], "deOtraVersion": ["…"] },
  "config": [{ "ruta": "config/…", "sha512": "…", "url": "…" }]
}
```

- Solo se aceptan descargas `https` de `cdn.modrinth.com` y de las releases de este repositorio.
- Toda `ruta` es relativa y queda dentro de la instancia; se rechazan `..`, unidades y rutas absolutas.
- Los mods se bajan de Modrinth; no se vuelven a subir. Lo propio («marcas», Sello) y Touch'n Motion van en las releases.

### Sincronizar, al tocar Jugar

1. Bajar `catalogo.json`. Si no se puede, usar el último guardado.
2. Calcular los archivos: bundles prendidos, más lo que requieren y sus librerías.
3. Comparar con `.lavilla/estado.json`, donde se anota cada archivo instalado por el launcher y su hash.
4. Bajar lo que falta a `.lavilla/descargas/` y verificar tamaño y SHA-512.
5. Con todo verificado, mover los nuevos y apartar los viejos en `.lavilla/anterior/`. Si algo falla, volver atrás.
6. Aplicar configuración y packs, guardar el estado y abrir el juego.

No se toca ningún archivo que no figure en el estado.

### Configuración

- Un archivo de `config/` se escribe si no existe, o si sigue igual a como lo dejó el launcher. Si el jugador lo cambió, no se pisa.
- En `options.txt` solo se administran `resourcePacks` e `incompatibleResourcePacks`, conservando los packs del jugador y el resto de las líneas.
- **Cuidado comprobado:** en `incompatibleResourcePacks` van solo los packs hechos para otra versión. Un pack compatible anotado ahí queda desactivado al abrir el juego.
- Orden de packs: Fresh Animations abajo de sus complementos; FA+Player arriba.
- Sodium lleva apagado «Use Entity Culling»: prendido, esconde los modelos 3D del servidor.
- JEI lleva `recipeSyncWarningEnabled = false` (`config/jei/client/default/jei-client.ini`): si no, avisa en el chat en cada entrada que el servidor no le manda recetas. El aviso es cierto: JEI muestra las del juego, no las propias del servidor.
- ModernFix no lleva `dynamic_resources`: fue la causa probable de un crash al dibujar ítems en exhibición.

### Memoria

4096 MB por defecto. Con menos de 8 GB de RAM, menos: el valor exacto sale de las pruebas con PCs flojas.

## Compilar

En GitHub Actions. En un repositorio público, los equipos estándar de GitHub son gratis.

- Prism trae `.github/workflows/build.yml` con seis sistemas. Dejar solo **Windows-MSVC** (`windows-2022`, Qt 6.11.2).
- `release.yml` arma el instalador y el portable al subir una etiqueta, con nombres de archivo de Prism: cambiarlos.
- La firma se saltea sola si no hay credenciales de Azure; la cuenta configurada es la de Prism, no sirve para nosotros.
- Borrar o desactivar los flujos que no usamos (Nix, Mac, backport, etiquetas).

## Pruebas

- **Automáticas:** unidad para el catálogo, dependencias, rutas peligrosas, sincronización interrumpida, y fusión de `options.txt`. Prism ya usa `ctest`.
- **A mano, por versión:** instalar en un usuario de Windows limpio, entrar al servidor, hablar por voz, cambiar bundles, actualizar y volver a entrar.

## Licencias

- Launcher: GPL-3.0. Cada binario publicado tiene que tener su código a la vista: la etiqueta de la release.
- **Touch'n Motion** es GPLv3 y no está en Modrinth. Se puede repartir sin cambios, junto con la licencia y el enlace a [su código](https://github.com/victorkozhokin/emf-compat/tree/main/extensions/touch_n_motion). Usamos la 1.0.4, que no tiene etiqueta propia ahí: antes de publicar, anotar el commit que le corresponde o pasar a la 1.0.5 (etiqueta `v2.4.0`).
- «Full Brightness Toggle» tiene todos los derechos reservados; para gamma conviene `gamma-utils` (LGPL-3.0).
