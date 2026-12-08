# Report template

The report is read by the owner of the audited site. It is self-contained, in plain text with short tables. Times in the auditor's local timezone, labelled. Language: the owner's language (the labels below are canonical Spanish).

Placeholders are in `{{double braces}}`. Delete optional sections that don't apply rather than leaving them empty.

---

```markdown
# Auditoría AEO · {{domain}} · {{YYYY-MM-DD}}{{ · re-auditoría si aplica}}

**AEO Score: {{total}} · {{banda}} · provisorio ±{{margen}} · citada sin nombre: {{n}} casos{{ → {{total_si_contaran}} si contaran}}**
{{Si hay pilares no medidos:}} **AEO Score: {{piso}}–{{techo}} · {{banda_piso}}–{{banda_techo}} · no medido: {{pilares}}**

![AEO Score {{domain}}](score.png)

Tipo de sitio: {{producto/SaaS | e-commerce | servicio local | medio | portfolio}}

## Veredicto
Una o dos oraciones con el número más importante y honesto.

## Asunciones
Marca, qué vende, compradores, mercado, idiomas, método (proxy de búsqueda / segunda fuente navegador / respuestas pegadas), fecha, set de preguntas (versión).

## Scoreboard
| | Proxy de búsqueda | {{Motor 2 (navegador)}} | {{Motor 3 (navegador)}} |
|---|---|---|---|
| Recomendada | {{n}} de {{m}} | | |
| Mencionada | {{n}} de {{m}} | | |
| Dominio propio | {{n}} de {{m}} | | |
| Primer lugar | {{n}} | | |
| Share of voice | {{marca}} {{%}} · {{competidor}} {{%}} | | |

Acuerdo entre fuentes: {{…}}. Split por tipo, idioma y categoría vs. comprador; el gap dicho en claro.
Palabras de categoría: {{n}} de {{m}} · palabras del comprador: {{n}} de {{m}}.

## AEO Score por pilar
| Pilar | Puntos | Qué muestra |
|---|---|---|
| A. Visibilidad | {{x}} /40 | A1 {{…}} · A2 {{…}} · A3 {{…}} |
| B. Terceros | {{x}} /15 | {{n}} de {{m}} legibles nombran la marca · {{k}} no verificados |
| C. Precisión | {{x}} /15 | propios {{n}} · terceros {{n}} |
| D. Técnico | {{x}} /20 | bots IA · HTML servidor · indexación · idioma/meta · schema/llms.txt |
| E. Agent-ready | {{x}} /10 | is-agentic {{score}}/100 (escaneo del {{fecha}}) |

El fix que más puntos suma: {{…}}.

## Qué cambió (solo en re-auditorías)
| | Corrida anterior {{fecha}} | Esta corrida {{fecha}} |
|---|---|---|
| Total | | |
| A / B / C / D / E | | |
| Citada sin nombre | | |

Movimiento por pregunta (mismo set, mismo método): {{pNN}}: de {{antes}} a {{ahora}}.
Cambios atados a lo que se publicó (shipped): {{…}}. Lo que puede ser ruido: {{…}}.

## Por qué se perdió
Conteo por etiqueta (open_ground, not_in_the_running, cited_not_picked, named_not_picked, wrong_facts) con un prompt de ejemplo.

## A quién recomiendan en tu lugar
Marcas adelante en 2+ preguntas, más competidores no trackeados.

## Terreno libre
Preguntas sin vendor.

## Datos incorrectos (W#)
| W# | Afirmación | Verdad (URL) | Fuente del error | Propio / tercero |
|---|---|---|---|---|

## Choque de nombre
Otras empresas/productos con el mismo nombre, dónde aparecen, cómo desambiguar.

## Deriva geográfica
Países de origen de los resultados cuando los prompts no tenían país.

## Por qué ganan los competidores
Páginas, listas, threads y videos; una línea por prompt perdido: quién gana y por qué.

## Sitio e is-agentic
Lo peor primero, con evidencia (URL, código HTTP, chequeo).

## Hallazgos
- F01 — {{hallazgo}} ({{prompt id}}, {{URL}})
- F02 — …

## Propuestas
1. **Qué:** {{…}}
   **Evidencia:** {{Fxx, prompt, URL}}
   **Impacto:** alto | medio | bajo
   **Esfuerzo:** alto | medio | bajo
   **Dónde se arregla:** {{URL, archivo o tipo de página}}

## Medición
Qué conviene trackear y si hay baseline.

## Decisiones del dueño
Solo decisiones de negocio (contactar terceros, exponerse, cambiar precios, etc.). Sin notas de método.

## Cómo se midió
Proxy de búsqueda (no es la respuesta de un motor de IA). Segunda fuente: navegador sin sesión en {{motores}}; motores no medidos (captcha, bloqueo). Pilares no medidos y por qué. Un sample por pregunta, provisorio ±{{margen}} (±5 hasta tener dos baselines). Límites: motores que usan los compradores y esta corrida no midió. Injection: sí/no (URL y cita si es del sitio auditado) · texto oculto para agentes de IA en N sitio(s) de terceros (dominio), no seguido.

## Crédito
Método adaptado de OpenAEO by Jam (MIT).
```
