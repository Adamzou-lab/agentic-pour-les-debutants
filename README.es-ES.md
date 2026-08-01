

![Dernière mise à jour](https://img.shields.io/badge/Derni%C3%A8re%20mise%20%C3%A0%20jour-12%2F06%2F2026-blue)

# Agentic para principiantes

¿Sabes escribir tres líneas de Python pero nunca te has acercado a la IA? Este repo es para ti. Sin jerga, sin matemáticas, sin requisitos previos ocultos: partimos de cero y construimos un verdadero agente de IA, paso a paso.

## La analogía del becario

Imagina un becario brillante, encerrado en una habitación sin teléfono ni computadora. Sabe muchísimas cosas, razona bien, pero no puede hacer otra cosa que responderte a través de la puerta. Eso es un LLM por sí solo (un LLM es un modelo de lenguaje grande, el "cerebro" detrás de ChatGPT o Claude).

Ahora, dale a ese mismo becario un teléfono, acceso a internet y una calculadora. Puede buscar información, verificar sus cálculos y actuar en el mundo real. Eso es un agente.

¿Y si contratas a todo un equipo de becarios con un jefe de proyecto que distribuye las tareas? Eso es un sistema multi-agente. Este repo te enseña a construir todo eso, en orden.

## Tabla de contenidos

| Capítulo | Tema |
|----------|-------|
| [00. ¿Qué es eso?](00_kesako/) | ¿Qué es un agente de IA? (cero código) |
| [01. Primera llamada a la API](01_premier_appel_api/) | Tu primer intercambio con Claude en Python |
| [02. Prompting de agente](02_agent_prompting/) | Transformar un LLM en un agente con un simple prompt |
| [03. Uso de herramientas](03_tool_use/) | Darle herramientas a tu agente |
| [04. Bucle ReAct](04_boucle_react/) | Programar el bucle de Reflexión / Acción tú mismo |
| [05. Frameworks](05_frameworks/) | El mismo agente con LangChain |
| [06. Proyecto final](06_projet_final/) | Un asistente personal completo |

## Requisitos previos

¿Sabes qué es una variable en Python? ¿Ya has ejecutado un script con `python mon_script.py`? Eso es suficiente. El resto se explica a medida que avanzamos.

En cuanto al equipo: una computadora, Python 3.9 o posterior, y conexión a internet. El capítulo 01 te explica cómo crear una cuenta de API (los ejemplos cuestan unos pocos centavos en total, no más).

## Cómo usar este repo

1. Clona el repo: `git clone https://github.com/Adamzou-lab/agentic-pour-les-debutants.git`
2. Lee el capítulo [00. ¿Qué es eso?](00_kesako/): sin código, solo conceptos.
3. Sigue el capítulo [01. Primera llamada a la API](01_premier_appel_api/) de la A a la Z: te guiará para crear tu cuenta, tu clave de API y tu primer script.
4. Sigue con los capítulos en orden: cada uno se basa en el anterior.
5. Ejecuta cada script tú mismo y compáralo con el archivo `exemple_output.txt` del capítulo.
6. Termina con el [proyecto final](06_projet_final/) que reúne todo.

El orden es realmente importante: el capítulo 05 (frameworks) solo tiene sentido si has entendido los capítulos 03 y 04. Comprender lo que sucede bajo el capó antes de usar un kit listo para usar es toda la filosofía de este repo.

## Hoja de ruta

Disponible:

- [x] 00. ¿Qué es un agente de IA?
- [x] 01. Primera llamada a la API
- [x] 02. Prompting de agente
- [x] 03. Uso de herramientas
- [x] 04. Bucle ReAct
- [x] 05. Frameworks (LangChain)
- [x] 06. Proyecto final

Próximamente:

- [ ] 07. Memoria a largo plazo (RAG explicado de forma simple)
- [ ] 08. Sistemas multi-agente
- [ ] 09. MCP, el protocolo que conecta a los agentes con el mundo
- [ ] 10. Desplegar tu agente en un servidor

¿Tienes una idea de capítulo? Abre una issue con la plantilla "Nuevo capítulo".

## Contribuir

Las contribuciones son bienvenidas: corrección de errores, nuevos capítulos, mejoras en las explicaciones. Todo está explicado en [CONTRIBUTING.md](CONTRIBUTING.md).

## Licencia

Este proyecto está bajo licencia MIT: puedes usarlo, copiarlo y modificarlo libremente. Consulta el archivo [LICENSE](LICENSE).
