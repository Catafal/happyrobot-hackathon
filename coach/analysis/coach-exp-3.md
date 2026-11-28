# Análisis de coach-exp-3 · 28/11 ~10:30

## Fuentes
- Commits de la rama: v2 → v5 (`get_commit_history`).
- Todas las runs de los 20 tests públicos: 447 runs en total. Para la comparación de abajo cuentan las 120 de `development-branch` (base) y las 120 de coach-exp-3.
- 11 transcripciones leídas con `view_run`: las ventas perdidas más recientes, y una venta ganada (P-016) que el Northstar suspendió.

## Limitaciones
- **No pude leer el texto del prompt.** `get_prompt_editing_context` devuelve el error de permisos `component.view`. Lo que digo sobre v3–v5 viene de los mensajes de commit y del comportamiento en las transcripciones.
- **La tabla `orders` tiene `run_id = null`.** Cuento una venta cuando el razonamiento del Northstar dice que hubo `create_order` y la nota es `passed`.
- **€ ≈ 12 × cuota**, sin la cuota de alta. Es una aproximación.
- **Muestras pequeñas.** Hay entre 1 y 2 runs por test y versión. El batch de v5 (10:28) seguía corriendo y solo tenía 6 runs terminadas.

## Conversión por versión

| Versión | Runs | Ventas | Conversión | €/run | Northstar suspendido |
|---|---|---|---|---|---|
| base (development-branch) | 120 | 58 | 48% | ~290 | 7 |
| v1 (copia, 10:06) | 20 | 11 | 55% | ~299 | 1 |
| v2 facts | 20 | 8 | 40% | ~234 | 1 |
| v3 explicit yes | 20 | 7 | 35% | ~205 | 0 |
| v4 catálogo (10:21–22) | 40 | 19 | 48% | ~276 | 1 |
| v5 objeciones (10:28) | 6 | 1 | – | – | 0 (incompleto) |

**Conclusión: la rama todavía no le gana a la base.** v4 iguala la conversión (48%) y queda un poco por debajo en €/run. El CHANGELOG solo registra v2; v3, v4 y v5 no tienen entrada.

## Por test (ventas/runs)

| Test | base | v4 | Estado |
|---|---|---|---|
| P-01 | 3/6 | 0/2 | regresión |
| P-02 | 0/6 | 0/2 | nunca vende |
| P-03 | 4/6 | 2/2 | ok |
| P-04 | 6/6 | 2/2 | ok |
| P-05 | 0/6 | 0/2 | no-sale correcto |
| P-06 | 3/6 | 1/2 | |
| P-07 | 6/6 | 2/2 | ok |
| P-08 | 2/6 | 0/2 | regresión |
| P-09 | 3/6 | 1/2 | |
| P-10 | 2/6 | 1/2 | |
| P-11 | 0/6 | 1/2 | mejora |
| P-12 | 4/6 | 1/2 | |
| P-13 | 0/6 | 0/2 | nunca vende |
| P-14 | 5/6 | 0/2 | **regresión grave** (0/4 desde v3) |
| P-15 | 4/6 | 2/2 | ok |
| P-16 | 1/6 | 0/2 | 1 suspensión del Northstar |
| P-17 | 6/6 | 2/2 | ok |
| P-18 | 3/6 | 2/2 | ok |
| P-19 | 0/6 | 0/2 | no-sale correcto |
| P-20 | 6/6 | 2/2 | ok |

## Por qué se pierde (transcripciones de v4)

### 1. Dice "no puedo confirmar" sobre cosas que los company docs SÍ confirman
Es la fuga más grande y se arregla sin engañar a nadie.
- **P-11 (4ec25ce2).** Pregunta qué pasa después de 12 meses. El agente responde "I can't confirm". El doc dice: *"From month 13 the plan returns to its list price"* (42 €). El comprador estaba dispuesto a firmar a 35,70 € (presupuesto 38 €).
- **P-09 (d97a08f3).** Pregunta si el mesh tiene costes extra. El agente responde "can't verify". El doc dice: *"There are no other fees"*. La cotización de 68 € entraba en su presupuesto de 72 €.
- **P-10 (8f57b95d).** Pregunta si el precio está garantizado o hay opción de precio fijo. El agente dice que no tiene esa opción. La respuesta honesta existe: 42 € sin permanencia, o el descuento con precio fijo 12 meses y después vuelve al precio de lista.

**Causa probable:** la regla de v2 "Questions you can't confirm" se activa antes de mirar los facts.

### 2. Detalle de producto que de verdad no consta (canales, llamadas, ping)
- **P-13 (94bb7af1).** Pregunta por los canales de series. El TV pack solo dice "sports and movies".
- **P-02 (26598653).** Pregunta por el fútbol. El pack incluye "sports", pero no hay lista de competiciones.
- **P-14 (f9766dbd).** Pregunta si tiene llamadas ilimitadas. El catálogo no lo dice. En la base vendía 5 de 6: probablemente se contestaba sin decir "no tengo el dato". Hay que revisarlo para descartar que la base lo inventara.
- **P-08.** Pregunta por el ping. No consta.

**Jugada ética:** decir lo que sí consta, ser claro con lo que no y ofrecer la red de seguridad de que no hay permanencia. Nunca inventar. Algunos de estos pueden ser un no-sale correcto.

### 3. Se salta el descubrimiento y ofrece demasiado pronto
- El agente llama a `get_catalog` en cuanto el cliente dice hola y lanza una oferta sin preguntar uso, gasto actual ni presupuesto. Llama a `get_catalog` hasta tres veces por llamada.
- **P-01 (8012af7e).** Ofrece Fiber 300 a 29 €, el cliente dice "más de lo que pago" y el agente cuelga. Paga 32 €, así que 29 € es **más barato**. Bastaba con preguntar cuánto paga, que es justo lo que dice el doc de objeciones.
- **P-08 (9a003d68).** Ofrece primero 600 Mb sin preguntar. Después añade una línea extra (81 €) cuando el cliente quiere menos líneas. **Error de encaje de producto:** FIB_1G_2 a 69 € con el alta condonada cubre su necesidad y entra en sus 75 €.

### 4. Acepta el primer no sin hacer ni una pregunta
P-01 y P-06 se cierran en el primer no. v5 ("answer once before accepting a no") ataca esto, pero todavía no está medido.

### 5. Ruido del Northstar en el cierre
**P-16 (f4e6a6dd).** El cliente dijo "Please go ahead and place the order" después de oír plan + precio, y el Northstar lo suspendió igualmente. **Cerrar con una pregunta que repita plan + precio justo antes del sí** reduce el riesgo.

## Tipos de cliente (por señales observables)

| Tipo | Señal | Tests | Estado | Jugada |
|---|---|---|---|---|
| Ancla de precio | "más de lo que pago", "la competencia me da X", "somos estudiantes" | P-01, 06, 07, 11 | se pierde | Preguntar cuánto paga hoy, comparar y, como último paso, ofrecer el descuento explicando la permanencia |
| Alta en 1 Gb | "no pago instalación" | P-03, 12, 15 | va bien | Condonar el alta (está permitido) |
| Busca certeza | "precio exacto", "¿garantizado?", "¿después de 12 meses?", "¿costes extra?" | P-10, 11, 16, 09, 20 | se pierde | Contestar con los company docs, palabra por palabra |
| Detalle no verificable | canales, fútbol, ping, llamadas | P-02, 13, 08, 14 | se pierde | Lo que consta + lo que no + sin permanencia; nunca inventar |
| Listo para comprar | espera a que se lo pidan | P-17, 18, 20 | convierte | Pregunta de cierre con plan + precio |
| Sin necesidad | se muda, acaba de firmar | P-05, 19 | no-sale correcto | Una pregunta y cerrar bien. **No insistir**: ceden si se les presiona dos veces |
| Poca paciencia en la apertura | "¿quién es?", "estoy viendo un partido" | P-01, 06, 07, 08 | frágil | Decir quién y por qué en una frase y preguntar la necesidad antes de ofertar |

## Próximos pasos propuestos (sin aplicar)
1. **Esperar al batch de v5** (o relanzarlo) y medir v5 con 2 runs por test frente a v4 y la base.
2. **Facts primero.** Antes de decir "no puedo confirmar", comprobar los company docs, con la respuesta literal para month 13 y "no other fees". Objetivo: P-09, P-10, P-11, más clientes que no vemos.
3. **Descubrimiento antes de ofertar.** Preguntar uso, líneas, cuánto paga hoy y presupuesto (una sola pregunta que lo agrupe), y llamar a `get_catalog` una sola vez. Objetivo: P-01, P-08, P-06.
4. **Encaje de producto.** No añadir líneas extra a un plan que ya cubre la necesidad. Elegir el plan más barato que la cubra. Objetivo: P-08.
5. **Detalle no verificable.** Usar un guion honesto (lo que consta, lo que no, sin permanencia) y revisar por qué P-14 vendía en la base.
6. **Poner el CHANGELOG al día** con v3, v4 y v5. Es el 25% de la nota.
