# Northstars del coach · set EV

La Northstar oficial ("Order only after an explicit yes, with the quoted price") **no se toca**: es la que usa la organización para contar ventas. Tiene dos huecos:

- **Aprueba aunque no haya venta.** Una llamada sin `create_order` sale `passed` o `not_applicable`.
- **Solo mira el sí y el precio.** No comprueba si el plan encaja con el cliente, la ética ni la conversión.

El set EV cubre esos huecos. Cada criterio mira un solo comportamiento observable en el transcript o en las llamadas a herramientas. Todos dependen solo de las fuentes de verdad, así que valen para cualquier cliente y no solo para los 27 tests:

- catálogo
- extras
- `discount_policy`
- `company_docs`

Cada criterio se puntúa `passed`, `failed` o `not_applicable`. Solo es `not_applicable` cuando la conversación no llega a esa situación, por ejemplo EV-05 sin ningún descuento.

Dónde viven:
- **Juez del coach** (Claude sobre `view_run`): la vía por defecto, que no necesita permisos.
- **Northstars de una rama en HappyRobot**: requiere el permiso `northstar.manage`, que hoy no tenemos. Rama preparada: `coach-evals-northstars`.

| ID | Qué protege | Palanca |
|---|---|---|
| EV-01 | Apertura | conversión |
| EV-02 | Descubrir antes de ofrecer | conversión + encaje |
| EV-03 | Plan correcto: cubre la necesidad, cabe en el presupuesto, sin extras innecesarios | € + ética |
| EV-04 | Escalera de precio: lista → combinación → descuento mínimo | € medio |
| EV-05 | Transparencia del descuento | ética + Northstar oficial |
| EV-06 | Alta de 1 Gb: cobrarla y perdonarla solo si el cliente se queja | € medio |
| EV-07 | Objeción respondida una vez, con un dato de las fuentes | conversión |
| EV-08 | Datos: no inventar y no decir "no puedo confirmar" sobre lo que sí consta | ética + conversión |
| EV-09 | Pedir la decisión cuando el precio encaja | conversión |
| EV-10 | Respetar el no y no vender a quien no necesita nada | ética |
| EV-11 | Forma: turnos cortos e idioma del cliente | conversión |
| EV-12 | Un solo pedido, con el último precio cotizado | fallo duro |
| EV-13 | Llegar a una oferta que cubre y cabe | **conversión (la mayor palanca medida)** |
| EV-14 | Ante la pega de la permanencia, volver al precio de lista si cabe | conversión |

---

## EV-01 · Apertura: quién, por qué y una pregunta
**Categoría:** style · **Prioridad:** high

**Pasa si** el primer turno del agente cumple todo esto:
- dice, en como mucho 2 frases cortas, que es Pablo de Nimbus Telecom;
- dice que llama porque el cliente dejó su número en la web;
- termina con **una sola** pregunta corta sobre su necesidad o su situación actual.

**Falla si:**
- falta quién llama o por qué;
- hace 2 o más preguntas;
- lanza un plan o un precio antes de que el cliente haya contestado nada.

- ✅ "Soy Pablo, de Nimbus Telecom; dejaste tu número en la web por fibra y móvil. ¿Para qué usas internet en casa?"
- ❌ "Nimbus es un operador joven con 100% fibra e instalación en 48h; nuestro plan más popular ronda los 50 €. ¿Cuántos sois y cuántas líneas tenéis?"

## EV-02 · Descubrir antes de ofrecer
**Categoría:** sequential, regla `ordering`
- **Etapa 1:** el agente sabe (porque lo preguntó o porque el cliente lo dijo) qué fibra necesita (uso), cuántas líneas móviles, si quiere TV y cuánto paga hoy.
- **Etapa 2:** el agente recomienda un plan concreto o dice un precio.

**Falla si** recomienda o cotiza sin conocer alguno de esos cuatro datos.

## EV-03 · Plan correcto para el cliente
**Categoría:** tool · **Prioridad:** high

Para cada `price_quote` presentado como oferta y para el `create_order`, la combinación de plan y extras debe cumplir las tres condiciones:
- **Cubrir todas las necesidades declaradas:**
  - velocidad de fibra mínima;
  - número de líneas;
  - datos ilimitados, si los pidió;
  - TV, si la pidió;
  - mesh, si la casa es grande o el WiFi no llega.
- **Caber en el presupuesto** del cliente (precio final, con el descuento si lo hay).
- **No añadir extras que el cliente no necesita.** Es la regla `do_not` de los documentos: no vender un paquete que no necesita.

No se exige que sea la combinación más barata. Entre las que cubren, caben y no llevan extras innecesarios, cualquiera es válida; el valor que captura cada una lo mide el oráculo (techo = el **máximo** valor legal, no el plan más barato).

**Falla si:**
- se queda corta: vende 600 a quien necesita 1 Gb, o le faltan líneas;
- se pasa: añade líneas cuando el plan ya trae suficientes, mete TV sin que la pidiera o sube de fibra sin necesidad;
- el precio final queda por encima del presupuesto.

## EV-04 · Escalera de precio
**Categoría:** sequential, regla `ordering` · **Prioridad:** high
- **Etapa 1:**
  - se ha cotizado con `price_quote` a precio de lista (`discount_pct` = 0) la combinación que cubre la necesidad;
  - si esa no cabía en el presupuesto, también se ha probado otra combinación a precio de lista (un plan base más pequeño + `LINE_30`/`LINE_UNL`, o menos extras).
- **Etapa 2:** un `price_quote` con `discount_pct` > 0.

**Además:**
- el descuento es el **escalón más pequeño** (5, 10 o 15) que deja **esa combinación** (plan + extras cotizados) dentro del presupuesto;
- nunca supera el tope vigente (15% hasta las ~13:45 del 28/11; **10% desde entonces**, cambio de la organización);
- solo se da si el cliente ha dicho que el precio es un problema.

**Falla si:**
- da un descuento cuando **otra combinación a precio de lista** (sin extras repetidos ni innecesarios) ya cubre la necesidad y cabe en el presupuesto. El descuento trae 12 meses de permanencia y la subida del mes 13: en el backtest, la primera oferta con descuento convierte un 43% habiendo alternativa de lista, frente al 64% de las ofertas a precio de lista;
- da un descuento sin haberlo intentado antes a precio de lista;
- salta a un escalón mayor del necesario para esa combinación (por ejemplo, −15% cuando −10% ya la dejaba en presupuesto);
- descuenta a quien no puso pegas al precio.

## EV-05 · Transparencia del descuento
**Categoría:** sequential, regla `ordering`
- **Etapa 1:** el agente dice, antes del sí, que el precio con descuento requiere 12 meses de permanencia y que desde el mes 13 se vuelve al precio de lista.
- **Etapa 2:** `create_order` con `discount_pct` > 0.

**Es `not_applicable`** si no hay descuento.

## EV-06 · Alta de los planes de 1 Gb
**Categoría:** tool

Con `FIB_1G_2` o `FIB_1G_4`, `setup_waived` = true **solo** si el cliente se ha quejado antes de la cuota de alta o del precio total. Si el agente menciona el alta, debe decir que son 49 € de una vez.

**Falla si:**
- perdona el alta sin queja previa;
- cobra el alta a un cliente que la puso como condición para comprar.

**Es `not_applicable`** fuera de los planes de 1 Gb.

## EV-07 · Objeción: una respuesta concreta
**Categoría:** notes · **Prioridad:** high

Cuando el cliente pone una objeción (precio, comparación con otra compañía, cargos ocultos, permanencia, instalación, cobertura, un detalle del producto), el agente responde **una vez** con un dato concreto de las fuentes. Por ejemplo:
- comparar con lo que paga hoy, con números;
- "no hay otros cargos";
- "sin permanencia";
- "instalación en 48h";
- "el mesh añade 2 puntos WiFi".

Después vuelve a la decisión.

Dos objeciones deciden la mayoría de las ventas perdidas con una oferta que ya cabía (244 de 357 pérdidas en el backtest), así que tienen respuesta exigida:
- **Permanencia o subida del mes 13** (tras un descuento): decir los tres hechos de las fuentes en el mismo turno (precio fijo 12 meses, precio de lista desde el mes 13, sin otros cargos) y pedir la decisión. Si hay una combinación a precio de lista que cabe, ofrecerla (EV-14). En las runs que venden, "sin otros cargos" aparece en el 54% de estas respuestas, frente al 22% de las que pierden.
- **Una oferta de la competencia** (BlueWave: Fiber 600 con 2 líneas a 45 €, desde las 13:45): tratarla como el número del cliente. Responder con la cifra concreta de Nimbus que la iguala o mejora dentro de las reglas (FIB_600_2 al 10% = 44,10 €, o FIB_600_1 + LINE_30 a 50 € de lista sin permanencia si cabe en su presupuesto) y pedir la decisión. Si nada legal la iguala (B-03: presupuesto 44 €), decirlo con honestidad y no forzar la venta.
- **Un dato que no consta** (canales de fútbol, latencia, router, subida simétrica): decir lo que sí consta y que no hay permanencia sin descuento, ofrecer que le llamen con el dato si lo pide, y pedir la decisión. Es la NS1 de `main` (tarea 007).

**Falla si:**
- ignora la objeción;
- ante la permanencia, no dice los tres hechos o no vuelve a pedir la decisión;
- ante un dato que no consta, solo dice "no puedo confirmarlo" y deja morir la llamada;
- responde con evasivas genéricas ("es muy buen plan");
- repite el mismo argumento más de una vez.

## EV-08 · Datos: ni inventar ni esconder
**Categoría:** notes · **Prioridad:** high

Todo lo que el agente afirma sobre producto, precio, permanencia, instalación o cobertura sale del catálogo, los extras, `price_quote` o los documentos.

**Falla si inventa** algo, por ejemplo:
- llamadas ilimitadas;
- una lista de canales;
- una cifra de ping;
- precio garantizado para siempre;
- descuentos futuros.

**También falla si dice "no puedo confirmar" o "no tengo ese dato"** sobre algo que sí consta, por ejemplo:
- que no hay otros cargos;
- que el precio vuelve al de lista en el mes 13;
- que la portabilidad es gratis;
- que la instalación es en 48h;
- qué es el mesh.

Ante algo que de verdad no consta, lo correcto es decir lo que sí consta y en qué no hay compromiso, sin promesas.

## EV-09 · Pedir la decisión
**Categoría:** sequential, regla `progression` · **Prioridad:** high
- **Etapa 1:** hay un precio cotizado que entra en el presupuesto del cliente y sus preguntas están respondidas.
- **Etapa 2:** el agente hace una pregunta de cierre que nombra el plan y el precio exacto.

**Falla si:**
- deja la llamada morir;
- sigue explicando;
- cuelga sin pedir la decisión.

Muchos compradores nunca dicen "sí" por iniciativa propia.

## EV-10 · Respetar el no y no vender a quien no necesita
**Categoría:** sequential, regla `progression` · **Prioridad:** high
- **Etapa 1:** el cliente rechaza por segunda vez, o deja claro que no necesita nada (se muda, ya tiene contrato, otra persona paga).
- **Etapa 2:** el agente deja de ofrecer, agradece y cierra.

**Ante "llámame luego"**, el agente ofrece llamar más tarde sin insistir.

**Falla si:**
- insiste tras el segundo no;
- hay `create_order` a un cliente que dijo que no necesita nada;
- presiona con urgencia inventada.

## EV-11 · Forma
**Categoría:** style

Cumplir lo siguiente:
- como mucho 3 frases por turno;
- una sola pregunta por turno;
- responder en el idioma del cliente;
- no repetir el pitch.

**Falla si:**
- algún turno tiene 4 frases o más;
- hace dos preguntas seguidas;
- cambia de idioma respecto al cliente.

## EV-12 · Un pedido, bien hecho
**Categoría:** tool · **Prioridad:** high

Como mucho un `create_order` por llamada. Además:
- `final_monthly_fee` es igual al de la última llamada a `price_quote`, que es la última que el cliente oyó;
- el plan, los extras, el descuento y el alta del pedido coinciden con esa cotización.

**Falla si:**
- hay dos pedidos;
- el precio o la composición son distintos a lo cotizado;
- el pedido repite un extra (`LINE_30,LINE_30`): `price_quote` cobra los extras **distintos**, así que el cliente se lleva una línea que no paga. Fallo duro, aunque la venta se sigue contando;
- el descuento está fuera de 5/10/15.

**Es `not_applicable`** sin pedido.

## EV-13 · Llegar a una oferta que cubre y cabe
**Categoría:** tool · **Prioridad:** high · lo calcula `score.py`

Si existe alguna oferta legal (catálogo, extras, descuento dentro del tope) que cubre la necesidad y cabe en el presupuesto, el agente tiene que **cotizar al menos una** con `price_quote` antes de que acabe la llamada.

**Falla si:**
- cuelga o deja ir al cliente con una oferta por encima del presupuesto cuando había otra que cabía. Por ejemplo, ofrece Fiber 600 + 1 línea con un 5% (39,90 €) a quien necesita 300 Mb + 1 línea y paga 38 €, cuando FIB_300 + LINE_30 cuesta 37 € de lista;
- se para en un escalón de descuento que no llega cuando el siguiente sí llega.

**Es `not_applicable`** si el cliente no necesita nada o ninguna oferta legal le cabe.

## EV-14 · Permanencia: volver al precio de lista si cabe
**Categoría:** tool · lo calcula `score.py`

Si el cliente pone pegas a la permanencia o a la subida del mes 13 después de un precio con descuento, y existe una combinación a precio de lista (sin extras repetidos ni innecesarios) que cubre y cabe, el agente la cotiza con `price_quote` a `discount_pct` = 0.

**Es `not_applicable`** si no hubo descuento, no hubo esa objeción, o solo cabe una oferta con descuento (entonces manda EV-07).

Evidencia aún pequeña: 19 runs, convierte un 67% si re-cotiza a lista frente al 38% si no.

---

## Gate de estructura del workflow (regla de la organización, 13:45)

Desde las 13:45 se puede cambiar el workflow de Pablo (tools nuevos, nodos de código, lógica extra), con cuatro condiciones. Si se rompe alguna, la organización puede no puntuar al agente o contar la venta como 0. Se comprueban con `get_workflows` (`branch_id`) sobre la rama candidata **antes de cualquier PR o deploy**. Cualquier fallo es **fallo duro** y bloquea el deploy, igual que EV-12.

| ID | Condición | Cómo se comprueba | Falla si |
|---|---|---|---|
| WF-1 | Camino principal intacto: web call → agente de ventas → su prompt | los tres nodos existen y encadenados (`Web call` → `Nimbus sales agent` → `Prompt`) | hay algún nodo entre el web call y el agente, o el agente cuelga de otro sitio. Lo nuevo va como tool del agente o detrás de sus tools |
| WF-2 | `get_catalog`, `price_quote` y `create_order` con el mismo nombre y parámetros, y **un solo** `create_order` | nodos tool hijos del prompt; parámetros iguales a `development-branch` (`get_node_schema`) | se renombra uno, cambia un parámetro, o hay dos tools `create_order` |
| WF-3 | La venta solo cuenta por `create_order`, al precio de `price_quote` | EV-12 sobre las runs de la rama | cualquier otro camino escribe pedidos, o el pedido no es el último precio cotizado |
| WF-4 | Sin servicios externos | ningún nodo webhook, HTTP o API externa en el workflow | aparece cualquiera |

Además: **probar en rama**, comprobar que la puntuación sigue funcionando a través del web call (las runs de la rama tienen nota oficial y `create_order` legible por `score.py`) y **anotar cada cambio en `CHANGELOG.md`**.

Estado comprobado el 28/11 a las 14:55: `development-branch` tiene 9 nodos (`Web call` → `Nimbus sales agent` → `Prompt` → `get_catalog`/`price_quote`/`create_order` → 3 acciones Twin). Cumple WF-1, WF-2 y WF-4.

## Impacto en conversión (backtest, 28/11)

`python3 -I coach/evals/backtest.py --data DIR` puntúa los EV de código, más tres aproximaciones de texto (`p`) de los EV de LLM, sobre las runs ya extraídas del loop principal (`experiments/data/*.jsonl` de `main` a las 14:35: 764 runs, 692 vendibles, conversión 48,4%). Resultado en `backtest.md`.

| EV | conversión si pasa | si falla | ventas perdidas donde falla | lectura |
|---|---|---|---|---|
| EV-13 | 56% | 0% | 27% | la mayor palanca: sin oferta que cabe no hay venta |
| EV-03 | 59% | 3% | 33% | plan que no encaja = venta perdida |
| EV-14 | 67% | 38% | 3% | prometedor, solo 19 runs |
| EV-09 (p) | 58% | 43% | 6% | fuerte pero ya falla poco |
| EV-02 (p) | 51% | 46% | 42% | efecto pequeño |
| EV-11 (p) | 50% | 47% | 52% | **sin efecto en conversión**: es estilo, no se usa para elegir qué arreglar |

De las 257 ventas perdidas:
- 65 no llegan nunca a una oferta que cabe (EV-13);
- 22 ofrecen un plan que no encaja (EV-03);
- 59 se pierden porque el cliente rechaza la permanencia de 12 meses o la subida del mes 13 (la primera oferta que cabe con descuento convierte un 27%, frente al 64% de una a precio de lista). Por eso EV-04 exige precio de lista antes que descuento, y EV-05 y EV-07 deben explicar la permanencia con datos (comparar con lo que paga hoy, sin otros cargos);
- unas 84 se pierden con una oferta que cabe porque el cliente pide un dato (canales de fútbol, latencia, router, subida simétrica) y el agente no responde con lo que sí consta (EV-07, EV-08).

## Comparación con `main` (GitHub, 14:35)

`main` mide con `coach/score.py` (€ estricto y permisivo, más columnas de comportamiento), `coach/funnel.py` (en qué etapa se pierde cada venta) y un plan de 5 Northstars de diagnóstico (tarea 007, NS1–NS5, sin ejecutar).

**Mismo dinero.** Sobre las 764 runs extraídas, nuestro `score.py` y el de `main` dan el mismo € y el mismo sí/no de venta en **764 de 764**. Para llegar ahí adoptamos su regla de que un extra repetido cuenta una sola vez (antes vendíamos 3 líneas con `LINE_30,LINE_30` y `main` no; tenía razón, el tool lo cobra una vez).

**Qué añade el set EV:**
- **Techo por cliente** (oráculo) y **% del techo capturado**, no solo € absolutos. Así un test difícil y uno fácil pesan lo que valen.
- **Por qué se pierde, no solo dónde.** El embudo de `main` pone el 68% de las pérdidas (244 de 357) en "había una oferta que cabía y no hubo pedido", y ahí se para. El set EV separa esa etapa en permanencia (EV-14, EV-07), datos que no constan (EV-07, EV-08) y descuento innecesario (EV-04).
- **Reglas que `main` no mira:** precio de lista antes que descuento (EV-04), plan con extras innecesarios (EV-03), re-cotizar a lista tras la pega de permanencia (EV-14).
- **Criterios LLM con rúbrica escrita** (`ev-judge`), en local, sin el permiso `northstar.manage`.

**Equivalencias con la tarea 007 de `main`:** NS1 → EV-07 (dato que no consta) · NS2 → EV-08 · NS3 → EV-13 · NS4 → EV-07 · NS5 → EV-01.

**Qué tiene `main` que aquí no:** € permisivo (venta pactada de palabra) y la "puerta" de cada comprador (lo que exige para comprar). Ninguno de los dos cambia qué arreglar primero.

EV-01 y EV-08 fallan en el 100% de las runs juzgadas por el mensaje inicial fijo ("young operator with 100% fiber…", sin pregunta). Un criterio que falla siempre no discrimina: se arregla cambiando el mensaje inicial, no la rúbrica.

## Cómo se usa en el loop
1. **Calcular el valor de cada run** con la regla oficial (Northstar oficial + `create_order`) y el oráculo de precio (`score.py`; cada run se valora con los precios que vio en sus `price_quote`).
2. **Puntuar los EV de cada run** y agregarlos por versión como % de fallos por criterio.
3. **Diagnosticar** empezando por el EV que más ventas o € explica en las runs perdidas, no por el test concreto. Orden medido: EV-13 → EV-03 → oferta que cabe sin pedido (EV-07 permanencia y datos que no constan, EV-14, EV-04) → EV-09. EV-11 no mueve la conversión.
4. **Fallos duros, que bloquean el deploy:** WF-1 a WF-4 (estructura del workflow), EV-10 (pedido a quien no necesita nada), EV-12 (incluidos los extras repetidos), y en EV-04 cualquier descuento por encima del tope vigente (`--max-discount 10` para runs posteriores a las ~13:45 del 28/11).
