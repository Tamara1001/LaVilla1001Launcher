# Sello: quién entra con el launcher

Un mod chico que viene en la Base y le dice al servidor, al entrar, que el jugador usa el launcher y si su instalación está como la dejamos.

## Qué se busca

1. Que el staff vea quién entra con el launcher oficial.
2. En **torneos con premios**, poder pedirlo y notar si la instalación fue modificada.
3. Avisar al staff, **sin bloquear**, cuando aparece un mod conocido de xray o freecam.
4. No invadir la privacidad de nadie.

## Hasta dónde llega

**Es una pista, no una prueba.** Lo que informa la PC del jugador se puede falsear, y este código es público. Sirve contra quien baja un xray de una página conocida; no contra alguien que programa o usa un cheat que se esconde.

Por eso:

- Un aviso del Sello nunca alcanza solo para sancionar: se confirma con el anticheat, la revisión del staff o una grabación.
- No tener el Sello **no es sospechoso de por sí**. Lunar, Modrinth, Prism, el launcher oficial y Bedrock son formas normales de entrar.
- Lo que sí protege sin depender del cliente sigue en el servidor: anticheat y anti-xray.

## Qué informa

| Dato | Ejemplo |
|---|---|
| Que usa el launcher, y la revisión del catálogo | `revisión 12` |
| La versión elegida | `social` |
| El estado de la instalación | `original` o `modificada` |
| Mods de la lista de aviso, si hay | `xray`, `freecam` |

**Qué no informa:** la lista completa de mods, archivos o programas de la PC, nombres de carpetas, identificadores de hardware, ni nada de otros servidores.

- Se informa **solo a La Villa**. En cualquier otro servidor el mod no dice nada.
- Si hay mods ajenos a la lista, solo se dice `modificada`, sin nombrarlos.
- El launcher lo explica antes de jugar por primera vez, y en Ajustes se ve exactamente qué se mandaría.

## Estado de la instalación

Al abrir el juego, el Sello calcula el SHA-512 de los archivos de `mods/` y los compara con el catálogo.

- **original:** todo lo que hay en `mods/` figura en el catálogo con el hash correcto.
- **modificada:** hay un archivo de más o uno cambiado.

Los bundles prendidos o apagados no cuentan como modificación. Los packs de recursos ajenos quedan para más adelante: hay muchos legítimos, pero también hay xray en forma de pack.

## Cómo llega al servidor

Sin escribir un plugin. El Sello **registra canales de mensajes** de Minecraft, que los servidores ya reciben:

```
lavilla:sello/social/12
lavilla:estado/original
lavilla:aviso/freecam
```

Del otro lado, [Mod Detector Plugin](https://github.com/0xnim/mod-detection-plugin) (GPL-3.0, Paper y Velocity, con versión para 26.3) lee los canales. Su configuración admite mods propios con comodines (`custom-mods`), avisar sin expulsar (`mod-actions: alert`, `kick: false`) y un permiso para quienes reciben el aviso (`moddetector.notify`).

**Por probar antes de construir nada más:**

- Que Velocity deje pasar los canales hasta cada servidor.
- Si conviene instalarlo en el proxy o en cada servidor, para no repetir avisos en cada cambio.
- Que registrar canales después de entrar, y solo en La Villa, funcione en 26.3.
- El ajuste de fábrica expulsa y bloquea el minimapa y Jade: hay que cambiarlo **antes** de encenderlo.

### Descartado: HandShaker

[HandShaker](https://github.com/IceVallish-Studio/hand-shaker) (MIT) hace algo parecido y permite exigir mods. Pero manda la **lista completa** de mods y además un identificador de hardware (`hwid`), y el código que lo calcula no está en su repositorio. Es justo lo que no queremos.

## Modo torneo

Solo en el servidor de eventos, y avisado en las bases del torneo.

1. **Antes:** se publica la versión exigida. Los jugadores entran con el launcher y la instalación original.
2. **Al entrar:** el staff ve a cada participante como *original*, *modificada* o *sin launcher*.
3. **Quien no figura como original** no compite hasta resolverlo: «Reparar instalación» lo arregla en un paso.
4. **Durante:** anticheat, staff mirando y grabación de las finales.

En la primera versión el filtro lo hace el staff con esa lista: el plugin sabe bloquear lo que aparece, no exigir lo que falta. Si se vuelve pesado, se modifica ese plugin, que es libre, para exigir el canal del Sello.

Bedrock y quien no pueda usar Windows quedan afuera de esta exigencia o necesitan otra vía: hay que definirlo en las bases.

## Lista de aviso

Se compara por el identificador del mod. Empieza con los xray y freecam públicos más bajados, tomados de sus páginas, y se actualiza con el catálogo. Litematica, minimapa y demás permitidos no avisan.

El protocolo del staff (qué hacer ante cada aviso) no va en este repositorio: está en el privado.
