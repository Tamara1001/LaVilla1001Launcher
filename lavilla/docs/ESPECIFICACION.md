# Especificación

Qué hace el launcher, visto desde quien lo usa. El cómo está en [ARQUITECTURA](ARQUITECTURA.md).

## Para quién

Jugadores de La Villa 1001, la mayoría sin experiencia con mods. Alguien que nunca instaló uno tiene que poder entrar al servidor sin ayuda.

**Primera versión:** Windows 10 y 11 de 64 bits, en español, Minecraft Java 26.3 con Fabric.

## Pantallas

### Primera vez

1. **Cuenta.** Dos botones: «Cuenta Microsoft» y «Nombre de usuario» (no premium). En la beta el primero aparece como «Próximamente».
2. **Versión.** Las cinco tarjetas, con **Social** marcada «Recomendada para la mayoría».
3. **Aviso del Sello.** Qué le informa el launcher al servidor (ver [SELLO](SELLO.md)), en pocas líneas y con un enlace al detalle.

No pregunta por Java, memoria ni carpetas: se resuelven solos.

### Inicio

- Fondo y logo de La Villa.
- La versión elegida, con un botón para cambiarla.
- Los bundles como interruptores, con nombre, una línea de explicación y su peso.
- **JUGAR**, grande. Conecta directo a La Villa. Una flecha al lado ofrece «Abrir solo Minecraft».
- Arriba a la derecha: la cuenta. Abajo: Ajustes, Carpeta del juego y **Avanzado**.

Mientras descarga, el botón se convierte en barra de progreso y dice qué está haciendo.

### Ajustes

Memoria (con un valor sugerido según la PC), carpeta, «Restaurar configuración recomendada», «Reparar instalación» y el detalle del Sello.

### Avanzado

Abre la ventana de Prism de siempre, para quien quiera otras instancias o ver los registros.

## Versiones

Una versión es una selección inicial de bundles. Después cada quien prende y apaga.

| Bundle | Liviana | Social ★ | Animada | Survival | Tami |
|---|:-:|:-:|:-:|:-:|:-:|
| Base (fijo) | ● | ● | ● | ● | ● |
| Voz | ● | ● | ● | ● | ● |
| Emotes | | ● | ● | | ● |
| Comodidades | | ● | ● | ● | ● |
| Survival | | | | ● | ● |
| Recetas (JEI) | | | | ● | ● |
| Animaciones del jugador | | | ● | | ● |
| Criaturas animadas | | | ● | | ● |
| Partículas y ambiente | | | ● | | ● |
| Mundo más lindo | | | ● | | ● |
| Shaders (instalados, apagados) | | | ● | | ● |
| Ver más lejos (Bobby) | | | | | ● |
| Reportar errores (F8) | beta | beta | beta | beta | beta |
| Permitidos | | | | | |

★ Recomendada para la mayoría de los jugadores. «beta»: prendido solo mientras dure la beta.

**Tami** es la versión completa. Los mods que se sumen más adelante y que Tamara no usa (Litematica, gamma y otras mejoras permitidas) quedan en «Permitidos», apagado también ahí.

Qué mod va en cada bundle: [`bundles.json`](../catalogo/bundles.json).

### Reglas de los bundles

- Base no se puede apagar.
- Prender un bundle prende lo que necesita, y lo avisa. Apagar uno que otro necesita pide confirmación.
- Las librerías se instalan solas y no se muestran.
- Cambiar de versión con cambios hechos a mano pregunta antes de pisarlos.
- **Permitidos** muestra antes de prenderse: «Estos mods los autoriza el Staff. Preguntá antes de usarlos en el servidor». El launcher no controla la autorización.

### Lo que queda afuera

- Sound Physics Remastered, AmbientSounds y Presence Footsteps: con los tres puestos la imagen se trababa al correr y saltar. Pueden volver de a uno si se prueba cuál era.
- El pack «FA+Player Expressions»: rompe el pestañeo de las skins.
- Mods de cámara, interfaz «smooth», Freecam y Replay Mod.

## Cuentas

- **No premium:** nombre de 3 a 16 letras, números o guion bajo. La contraseña la pide el servidor, no el launcher. Hay que avisar que conviene usar siempre el mismo nombre, con las mismas mayúsculas.
- **Premium:** el inicio de sesión oficial de Microsoft. El launcher nunca ve la contraseña. Llega cuando Microsoft apruebe la aplicación.
- Se pueden guardar varias cuentas.

## Actualizaciones

- **Mods:** al tocar Jugar se compara con el catálogo y se actualiza lo que cambió, sin preguntar.
- **Se conserva siempre:** bundles elegidos, teclas, opciones, mapas y puntos del minimapa, capturas y mundos.
- **Sin internet o con el catálogo caído:** se juega con lo que ya está instalado.
- **Si una descarga falla:** no se cambia nada. O queda la versión nueva completa, o la anterior.
- **El launcher mismo:** avisa que hay versión nueva y se actualiza con un clic.

## Mods agregados por el jugador

Se respetan: el launcher nunca borra archivos que no instaló. La pantalla de inicio avisa «Tenés mods agregados por tu cuenta» y el Sello deja de figurar como original.

## Descarga

Un instalador `.exe` (sin permisos de administrador, con acceso directo) y un `.zip` portable. Al no estar firmado, Windows muestra «editor desconocido»: la página de descarga lo explica y publica el SHA-256 de cada archivo.

## Estilo

Arte aprobado de La Villa: logo, maderas y banners; botones grandes, como los menús del servidor. Nada de grillas de casilleros. El texto siempre legible sobre el fondo, y todo usable con teclado.

## Fuera de la primera versión

Linux y Mac, otros idiomas, noticias dentro del launcher, prender y apagar mods sueltos (para eso está Avanzado), amigos, skins y Bedrock.
