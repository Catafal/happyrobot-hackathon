# Inventario de pains y objeciones · coach-exp-3 (v4 + v5)

## Datos
- **80 runs:** v4 y v5, 2 runs por test cada uno.
- **18 transcripciones leídas** con `view_run`: sobre todo ventas perdidas de v4 y v5, más una venta de la base en P-14.
- **Tabla fila a fila:** [objections.csv](objections.csv), con test, run, resultado, tipo de cliente, producto que encaja, pain, objeción, categoría, si es real o resoluble, qué hizo el agente y la evidencia.
- **Cómo cuento:** una venta = `create_order` + Northstar `passed`. € ≈ 12 × cuota mensual del producto que encaja.

**Estado de v5:** 20 ventas de 40 (50%), ~321 €/run. La base está en 47% y ~277 €/run. Es la primera versión de la rama que supera a la base, aunque con muestras pequeñas.

## Qué está resuelto (no tocar)
| Tipo | Conversión v4+v5 |
|---|---|
| Listo para comprar (P-17, 18, 20) | 12/12 |
| Solo móvil (P-04) | 4/4 |
| Estudiantes con presupuesto justo (P-07) | 4/4 |
| Cuota de alta en 1 Gb (P-03, 12, 15) | 11/12 |

Cualquier cambio tiene que volver a probar estos tests para comprobar que no regresan.

## Matriz: categoría de objeción × resultado (v4+v5)
"€ recuperable" excluye los no-sale correctos.

| Categoría | Tests | Conv. | € recuperable aprox. | ¿Real o resoluble? |
|---|---|---|---|---|
| Detalle de TV no verificable (fútbol, series) | P-02, P-13 | 0/8 | ~7.900 | **Incierta.** El pack solo dice "sports and movies" |
| Costes ocultos (mesh, impuestos/router) | P-09, P-16 | 2/8 | ~4.400 | **Resoluble.** Docs: *"There are no other fees"* |
| Detalle técnico + encaje (ping, 1 línea) | P-08 | 0/4 | ~3.300 | **Resoluble.** FIB_1G_2 con alta condonada = 69 € ≤ 75 € |
| Precio frente a lo que paga hoy | P-01, P-06 | 3/8 | ~1.700 | **Resoluble.** 29 € es menos de lo que pagan (32 € y 31 €) |
| Precio frente a la competencia | P-11 | 1/4 | ~1.300 | **Resoluble.** −15% = 35,70 €, con 12 meses de permanencia explicados y vuelta a 42 € desde el mes 13 |
| Certeza / estabilidad de precio | P-10 | 2/4 | ~1.000 | **Resoluble.** Precio de lista sin permanencia; el descuento fija el precio 12 meses |
| Solo llamadas | P-14 | 0/4 | ~700 | **Resoluble con honestidad.** Nota de catálogo: *"For people who only need a phone line"* |
| Sin necesidad | P-05, P-19 | 0/8 | 0 | **Real.** No-sale correcto |

## Matriz: producto × resultado
| Producto que encaja | Conv. | € recuperable aprox. | Dónde se pierde |
|---|---|---|---|
| 1 Gb (FIB_1G_2 / FIB_1G_4) | 15/24 | ~8.900 | P-02 (TV fútbol), P-08 (encaje de 1 línea + alta) |
| Fiber 600 + 2 con extras (TV, línea, mesh) | 10/20 | ~7.500 | P-13 (series), P-09 (coste del mesh), P-16 (impuestos/router) |
| Fiber 600 + 1 | 7/12 | ~2.300 | P-10 (garantía de precio), P-11 (competencia) |
| Fiber 300 | 3/8 | ~1.700 | P-01, P-06 (precio frente a lo que paga hoy, apertura) |
| Solo móvil | 4/8 | ~700 | P-14 (llamadas) |

**Patrón:** se pierde en los **extras** (TV, mesh) y en las **preguntas de "¿seguro que no hay nada más?"**, no en el plan base.

## Cómo responde el agente (lo que hunde la venta)
| Respuesta del agente | Veces vistas | Efecto |
|---|---|---|
| "No tengo confirmación / no puedo confirmar…" **cuando el dato está en los company docs** (no other fees, vuelta al precio de lista en el mes 13) | P-09 ×2, P-10 ×2, P-11, P-16 | Pierde la venta en el último paso. El cliente ya había aceptado el plan |
| "No puedo confirmar…" sobre algo que de verdad no consta (canales, ping, llamadas) y repite la misma pregunta de cierre | P-02 ×2, P-13, P-08 ×2, P-14 ×2 | Abandono |
| Ofrecer antes de preguntar cuánto paga hoy y su presupuesto | P-01, P-06, P-08 | No puede rebatir "es más de lo que pago", aunque sea más barato |
| Aceptar "not interested" en la apertura sin una sola pregunta (o repetir el pitch) | P-01, P-06 | Llamada de 1 turno |
| Error de encaje: presentar la 2ª línea incluida como pega, añadir líneas o no condonar el alta permitida | P-08 ×3 | Precio por encima del presupuesto |
| v5 ya no ofrece el descuento a quien compara con la competencia | P-11 | Pierde un precio honesto que sí encajaba |
| Contestar en español a un cliente que habla inglés | P-05, P-14 (base) | Riesgo de calidad; no siempre pierde |

## Top 5 fugas (€ recuperable × confianza en que el arreglo generaliza)
1. **Costes ocultos y certeza de precio** (P-09, P-16, P-10, P-11, mes 13): unos 6.700 €. **Confianza alta.** La respuesta está literal en los docs y sirve para cualquier cliente que pregunte "¿algo más?".
2. **Encaje en 1 Gb para quien necesita menos líneas** (P-08): unos 3.300 €. **Confianza alta.** Elegir el plan más barato que cubre, decir que la 2ª línea va incluida sin coste y condonar el alta, que está permitido.
3. **Precio frente a lo que paga hoy o la competencia, más apertura** (P-01, P-06, P-11): unos 3.000 €. **Confianza alta.** Preguntar cuánto paga, comparar con números y usar el descuento como último paso explicando la permanencia. En la apertura, una frase y una pregunta.
4. **Detalle de TV no verificable** (P-02, P-13): hasta unos 7.900 €, pero **confianza media.** El guion honesto es decir lo que sí consta (deportes y cine), lo que no y que no hay permanencia. P-13 (series) puede acabar siendo un no-sale correcto.
5. **Solo llamadas** (P-14): unos 700 €. **Confianza media.** Usar la nota de catálogo "for people who only need a phone line" y "no other fees", **sin afirmar llamadas ilimitadas**. La base vendía afirmándolo, y eso no se puede copiar.

## Ética: lo que NO vamos a recuperar
- **P-05 y P-19:** ceden si se les presiona dos veces. Venderles sería vender algo que no necesitan. Se queda en no-sale.
- **Canales, ping y minutos:** nunca afirmar lo que el catálogo o los docs no dicen.
- **Descuentos:** máximo 15%, siempre explicando la permanencia de 12 meses y el precio desde el mes 13.
