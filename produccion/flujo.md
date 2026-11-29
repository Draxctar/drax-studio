# Flujo de producción de Drax Studio

Adaptado del flujo de un estudio de anime profesional (guion → diseño → storyboard y animática → layout y animación → acabado y composición → montaje, sonido y entrega) a un estudio pequeño con IA.

## Ficha por plano

Cada plano de una pelea tiene una ficha con estos campos. El storyboard la crea y cada puesto llena o actualiza su parte.

| Campo | Qué va |
| --- | --- |
| ID | `<pelea>-B<bloque>-P<plano>`, por ejemplo `sunny-rey-B3-P14` |
| Duración | Segundos |
| Acción | Qué pasa, en una frase |
| Cámara | Encuadre, ángulo, movimiento y transición |
| Referencias aprobadas | Hojas de la biblia visual y planos ya aprobados que hay que respetar |
| Sonido | Golpes, ambiente, música y narración |
| Versión | v1, v2… (sube cada vez que se regenera o cambia) |
| Responsable | Puesto que lo hizo |
| Revisor | Puesto que lo aprueba |
| Estado | Pendiente, en revisión, aprobado, rehacer |

## Cada puesto recibe solo lo que necesita

El productor guarda la guía completa y el registro de aprobaciones. A cada puesto le pasa solo su entrada: por ejemplo, el artista de prompts recibe las fichas de sus planos y las hojas de la biblia visual que esas fichas citan, no el guion entero.

## Tres revisiones obligatorias

Ninguna pelea avanza sin pasar estas puertas. Las hace el supervisor de calidad y las registra el productor.

1. **Guion y continuidad** (después del guionista y el director de acción): se entiende quién va ganando en cada momento, cada giro cambia la situación, nada contradice la obra y hay crédito al autor.
2. **Animática** (después del storyboard y el director de arte): se montan los bocetos o imágenes fijas con narración provisional y se revisa el ritmo. Aquí se quitan planos que sobran y se ajustan pausas, antes de gastar en video.
3. **Plano terminado en secuencia** (después del editor y sonido): cada plano se revisa junto a los de al lado: mismo personaje, mismo vestuario y arma, la luz viene del mismo lado, nada patina, y el sonido cae en el golpe.

## Registro de aprobaciones

`peleas/<obra>-<pelea>/registro.md`, una línea por decisión:

| Fecha | Revisión | Qué se aprobó o se devolvió | Versión | Quién |
| --- | --- | --- | --- | --- |

## Entrega

Guardar voces, música y efectos en pistas separadas para poder doblar después sin rehacer el sonido. Antes de publicar, revisar subtítulos, créditos y permisos de los materiales.
