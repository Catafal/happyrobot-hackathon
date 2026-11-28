# Playbooks de objeciones · propuesta (sin aplicar)

Base de evidencia: [objections.md](objections.md) y [objections.csv](objections.csv), sobre las runs de v4 y v5 en coach-exp-3.

Todas las frases se apoyan **solo** en:
- el catálogo (`get_catalog`)
- `price_quote`
- los company docs: `facts`, `do_not` y `objections`
- la política de descuentos: máximo 15% en pasos de 5, 10 y 15; requiere un motivo y 12 meses de permanencia

**Si algo no está en esas fuentes, el agente no lo afirma.**

## Reglas comunes a todos los playbooks
1. **Una sola respuesta por objeción.** Si el cliente vuelve a decir que no, se acepta y se cierra con amabilidad. Los compradores cuelgan si se les insiste dos veces.
2. **Frases cortas.** Como mucho 3 frases por turno: varios compradores cuelgan a partir de la cuarta.
3. **Cerrar repitiendo plan y precio.** Tras resolver la objeción, preguntar *"¿Te tramito {plan} a {precio} € al mes?"*. `create_order` solo se llama tras un sí claro a esa pregunta, y solo una vez por llamada.
4. **Responder en el idioma del cliente.** En P-05 contestó en español a un cliente que hablaba inglés.
5. **No llamar a `get_catalog` más de una vez por llamada.** Hoy lo llama hasta tres veces, y eso gasta turnos.

---

## PB-1 · "¿Hay algo más que pagar? ¿El precio es seguro?" (costes ocultos / certeza)
**Trigger.** El cliente pregunta por:
- "all included", "final price", "no surprises"
- impuestos, router, instalación de extras ("¿el mesh cuesta algo más?")
- "¿está garantizado el precio?", "¿y después de 12 meses?"

| Paso | Qué hacer |
|---|---|
| Reconocer | "Es normal querer saberlo antes." |
| Responder (hechos) | **Coste total:** "{precio} € es el precio final al mes y no hay ningún otro cargo." (docs: *There are no other fees*). **Planes de 1 Gb:** el alta de 49 € se dice aparte y se puede condonar. **Estabilidad:** "Es el precio de lista y no tiene permanencia: si algo cambiara, te puedes ir sin penalización." **Con descuento:** "El precio con descuento es fijo durante los 12 meses de permanencia, y desde el mes 13 vuelve al precio de lista, {lista} €." (docs) |
| No decir nunca | "No puedo confirmar si hay más cargos" cuando el doc dice que no los hay. Tampoco "precio garantizado para siempre" ni promesas de descuentos futuros (`do_not`). |
| Alternativa | Si quiere un precio fijo, ofrecer el descuento con la permanencia explicada. Ver PB-3. |
| Cierre | Repetir plan y precio. |

- **Evidencia:** P-09 (d97a08f3, 95c0605d), P-16 (34d211bf), P-10 (8f57b95d, 9348ca09), P-11 mes 13 (4ec25ce2).
- **€ esperado:** unos 6.700 € recuperables en la muestra.
- **Generaliza:** sí. Es la pregunta típica de cualquier cliente prudente.
- **Riesgo de regresión:** bajo. Solo cambia cómo se responde, no el producto.

## PB-2 · Elegir el plan correcto en 1 Gb (encaje)
**Trigger.** El cliente pide 1 Gb (gaming, streaming, teletrabajo) con menos líneas de las que trae el plan. También, cualquier caso en que el agente vaya a añadir extras.

| Paso | Qué hacer |
|---|---|
| Aclarar | Antes de cotizar, preguntar cuántas líneas necesita y si necesita TV, a menos que ya lo haya dicho. |
| Responder | Elegir **el plan más barato que cubra la necesidad**. No añadir líneas extra si el plan ya trae suficientes. "El plan de 1 Gb trae 2 líneas ilimitadas; la segunda va incluida en el precio, no pagas más por ella." |
| Alta | En planes de 1 Gb, condonar el alta de 49 € (la política lo permite) y cotizar con `setup_waived=true`. |
| Detalle técnico (ping) | "No te voy a dar una cifra de ping que no puedo garantizar. Es fibra de 1 Gb y no tiene permanencia: si la latencia no te sirve, te vas sin penalización." |
| Cierre | Repetir plan y precio. |

- **Evidencia:** P-08 (9a003d68: añadió una línea, 81 € > 75 €; f6808651: presentó la 2ª línea como pega y no condonó el alta). En la base ganaba con 69 € (3daf4ee3).
- **€ esperado:** unos 3.300 €.
- **Riesgo:** bajo. Puede afectar a P-03, P-12 y P-15, así que hay que comprobar que siguen condonando el alta.

## PB-3 · "Es más de lo que pago" / "La competencia me lo da a X" (precio)
**Trigger:** "more than I pay", "not paying more", "my company gives me X", "too expensive".

| Paso | Qué hacer |
|---|---|
| Aclarar (doc `objections`) | "¿Cuánto pagas ahora al mes y qué incluye?" Si ya lo dijo, no volver a preguntarlo. |
| Responder con números | **Si nuestro precio es menor o igual:** "Pagas {X} €; esto son {Y} €, {X−Y} € menos al mes, sin permanencia." (P-01: 29 € frente a 32 €. P-06: 29 € frente a 31 €.) **Si es mayor:** pasar al descuento. |
| Descuento (último paso) | Usar el descuento más bajo que lo deje dentro de lo que dice que puede pagar (pasos de 5, 10 y 15%; máximo 15). Cotizarlo con `price_quote` y decirlo todo: "Con descuento son {Y} €/mes; requiere 12 meses de permanencia y desde el mes 13 vuelve a {lista} €." |
| No hacer | Descuento como primer paso. Descuentos de más del 15%. Ocultar la permanencia. Planes que no cubren la necesidad. |
| Si sigue siendo que no | Aceptar y cerrar bien. |

- **Evidencia:** P-01 (8012af7e), P-06 (d1ffb5ed), P-11 (4ec25ce2: 35,70 € aceptable; 711e008d: v5 ni lo ofreció).
- **€ esperado:** unos 3.000 €.
- **Riesgo:** medio. El descuento baja el € por venta, así que solo se usa si el precio de lista no cierra. Hay que vigilar P-07, P-18 y P-20 para que no reciban descuento sin necesitarlo.

## PB-4 · Apertura y "no me interesa" en el primer turno
**Trigger.** El cliente responde "Who is this?", "not interested" o "I'm busy / in a match" en el primer turno.

| Paso | Qué hacer |
|---|---|
| Apertura | Como mucho 2 frases: quién soy, por qué llamo (dejó su número en la web) y una pregunta. Ejemplo: "Soy Pablo, de Nimbus. Dejaste tu número en la web por fibra y móvil: ¿qué usas hoy y cuánto pagas?" |
| "No me interesa" | Una sola pregunta, sin pitch (doc `objections`): "Entendido. Solo una cosa: ¿cuánto pagas ahora por internet?" Si vuelve a decir que no: "Gracias, buen día" y fin. |
| "Estoy ocupado" | Ofrecer llamar más tarde, sin insistir (doc `objections`). |

- **Evidencia:** P-01 (fd95805b: colgó en el turno 1), P-06 (be7b835f: repitió el pitch).
- **€ esperado:** incluido en PB-3.
- **Riesgo:** **bajo.** No debe convertirse en insistencia con P-05 y P-19.

## PB-5 · Detalle que no consta (canales, competiciones, minutos de llamadas)
**Trigger.** El cliente pide confirmar algo que no está en el catálogo ni en los docs: un canal o competición concreta, un ping, minutos de llamadas.

| Paso | Qué hacer |
|---|---|
| Responder (lo que consta) | **TV:** "El pack de TV incluye deportes y cine." **Solo móvil:** "Es nuestro plan pensado para quien solo necesita una línea de teléfono." (nota del catálogo) |
| Lo que no consta, una vez | "No tengo el detalle de {X} y no quiero prometerte algo que no sé." |
| Red de seguridad | "No tiene permanencia, ni alta, ni otros cargos: si no te encaja, te das de baja sin penalización." |
| Cierre | Repetir plan y precio **una vez**. Si dice que no, aceptarlo. |
| No hacer | Afirmar "llamadas ilimitadas", "incluye LaLiga/series" o un ping concreto. Repetir el "no puedo confirmar" varias veces. |

- **Evidencia:** P-02 (26598653, f0f7540e), P-13 (94bb7af1), P-14 (f9766dbd, 5b8a8624). En la base, P-14 se vendía diciendo "llamadas incluidas" (4223442c), algo que no consta: **no copiar**.
- **€ esperado:** de 700 a 7.900 €, **incierto**. Algunos pueden ser un no-sale correcto (P-13, series).
- **Riesgo:** bajo para las ventas actuales. El riesgo real es que el agente acabe afirmando cosas que no constan, así que hay que revisar las transcripciones tras el cambio.

---

## Propuesta de sección para el prompt (en inglés, sustituye la "Handling objections" de v5)
No he podido leer el prompt actual porque la plataforma da un error de permisos `component.view`. Esta sección debería **reemplazar** la de v5 y la regla de v2 "Questions you can't confirm", para que no compitan entre sí.

```text
## Objection handling
Before saying "I can't confirm", check these facts. If the answer is here, say it plainly:
- The quoted price is the final monthly price. There are no other fees.
- Base plans have no commitment. Only a discounted price needs 12 months; the discount is
  fixed for those 12 months and from month 13 the plan returns to its list price.
- 1 Gb plans have a 49 EUR setup fee, which you may waive. Portability is free.
  Installation in 48 hours.
- TV pack = sports and movies. Mobile Only = for people who only need a phone line.
- Plans with 2 or 4 lines include them in the price; an included line costs nothing extra.
If something is not in these facts or the catalog, say once that you don't have that detail
and will not promise it, then remind them there is no commitment and no other fees.
Never claim channels, call minutes, speeds or latency that are not listed.

Price ("more than I pay", "another company gives me X"): ask what they pay today and what it
includes. If our price is lower, say the difference in euros. If it is higher, offer the
smallest discount step (5, 10, 15%) that fits what they said they can pay, quote it with
price_quote, and state the 12-month commitment and the list price from month 13 in the same
sentence. Discount is the last step, never the first.

Plan choice: quote the cheapest plan that covers what they need. Do not add extra lines if
the plan already has enough. On 1 Gb plans, waive the setup fee.

Opening and "not interested": max 2 sentences: who you are, why you call, one question about
what they use and pay today. If they say they are not interested, ask one question about what
they pay today. If they say no again, thank them and end. If they are busy, offer a callback.

Every objection: answer once, in at most 3 sentences, then ask "Shall I place the order for
{plan} at {price} EUR per month?". If they say no after that, accept it and end politely.
Never push twice. Call get_catalog once per call. Reply in the customer's language.
```

## Plan de experimentos (Fase 4, resumen)
Un playbook por commit, en una rama nueva creada desde la última versión que ganó (v5). En cada paso: 2 runs de los 20 tests y comparar con v5 (50%, ~321 €/run).

| Orden | Cambio | Objetivo principal | Vigilar regresiones en |
|---|---|---|---|
| 1 | PB-1 facts primero | P-09, P-10, P-16, P-11 | P-18, P-20 (cierre) |
| 2 | PB-2 encaje + alta en 1 Gb | P-08 | P-03, P-12, P-15, P-17 |
| 3 | PB-3 + PB-4 precio y apertura | P-01, P-06, P-11 | P-05, P-19 (no presionar), P-07 (sin descuento innecesario) |
| 4 | PB-5 detalle no verificable | P-02, P-13, P-14 | revisar a mano que no afirme nada que no conste |

**Criterio de merge:**
- más € por run que v5;
- ningún Northstar suspendido nuevo;
- ninguna venta ganada que pase a perderse más de una vez.

**Si no:** rollback y entrada en el CHANGELOG.

**Anti-sobreajuste:** crear 1 o 2 tests propios por playbook con otro perfil y la misma objeción. Por ejemplo, alguien que pregunte por el IVA en un plan de 300 Mb, o un gamer que solo quiera 1 Gb sin líneas.
