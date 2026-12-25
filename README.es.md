# Decisión que Sobrevive: registra la decisión y su porqué antes de que alguien la revierta

[![Decisión que Sobrevive](guia/assets/banner-es.jpg)](https://inematds.github.io/decisao-que-sobrevive/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## 📖 Guía de uso

Guía completa (página de presentación + instrucciones paso a paso): **https://inematds.github.io/decisao-que-sobrevive/guia/es/**

## Qué es

Deja de pensar que escribir código es lo difícil. Escribir código con IA cuesta cada vez menos (esto es un argumento, no una cifra medida); lo que sigue siendo costoso es decidir bien y hacer que la decisión perdure. Eso empieza por registrar la decisión y su porqué. El kit crea registros de decisiones de arquitectura (conocidos como ADR, por «architecture decision record»), comprueba que estén completos y genera un índice. Sirve a quienes deciden o ayudan a decidir cómo se construye un sistema en un equipo que trabaja con IA. Se ejecuta en tu computadora, sin IA y sin internet. Requiere Python 3.9 o posterior (probado con la versión 3.12).

**Los registros de ejemplo son ficticios.** El kit comprueba la estructura del registro, no si la decisión es buena.

## Empieza por pedírselo a tu IA

```
Descarga https://github.com/inematds/decisao-que-sobrevive, ejecuta las pruebas y la comprobación de ejemplo, y muéstrame el resultado. Antes de instalar nada, dime qué vas a instalar y espera mi aprobación. Después, ayúdame a registrar mi primera decisión real de arquitectura, con su contexto, la decisión, las alternativas y las consecuencias.
```

## Las reglas

| situación | problema | alerta |
|---|---|---|
| falta un campo o una sección del registro | `campo_faltando` | sí |
| no se ha registrado ninguna alternativa | `sem_alternativa` | sí |
| estado distinto de proposta, aceita, rejeitada, substituida, obsoleta | `status_invalido` | sí |
| dice "Substitui: NNNN" y el NNNN no existe | `substituicao_sem_origem` | sí |
| dice "Substitui: NNNN" y el NNNN no se ha marcado como sustituido | `substituicao_sem_marca` | sí |
| decisión aceptada hace más de N días y todavía sin revisar | `sem_revisao` | sí |
| el mismo número aparece en dos archivos | `numero_duplicado` | sí |

## Cuánto cuesta

La guía y el kit son gratis, y el programa funciona en tu computadora sin IA y sin cobro por uso. Si prefieres pedirle a tu IA que lo instale y te ayude a escribir, ella gasta el límite de la suscripción que ya tienes. Consulta el precio del plan en el sitio oficial.

- **🧠 IA:** Opcional: descarga el kit, ejecuta el ejemplo y te ayuda a escribir tu decisión. Gasta el límite de tu plan.
- **⚙️ Programa, sin IA:** Crea los registros, comprueba que estén completos y al día y arma el índice. Funciona en Python, sin gastar IA.

## Qué incluye el kit

Este kit te ayuda a registrar cada decisión importante de tu sistema y explicar por qué la tomaste. Cada vez que revisas los registros, te avisa si alguno está incompleto o lleva demasiado tiempo sin revisarse. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Creación de registros](adr.py)**: crea una página numerada, con fecha y espacio para el contexto, la decisión, las alternativas y las consecuencias.
- **[Sustitución de una decisión anterior](adr.py)**: marca la decisión anterior como sustituida y vincula los dos registros por su número cuando registras la nueva decisión.
- **[Verificación de los registros](adr.py)**: detecta campos vacíos, decisiones sin alternativas, estados inválidos, números repetidos, reemplazos mal indicados y decisiones que llevan demasiado tiempo sin revisarse.
- **[Aviso automático](adr.py)**: ejecuta un comando que tú eliges por cada problema que detecta la verificación, por ejemplo, para anotarlo en una lista.
- **[Índice de las decisiones](adr.py)**: genera una tabla con el número, el título, el estado y la fecha de todas las decisiones de la carpeta.
- **[Plazo de revisión](config.json)**: fija en 180 días el plazo para revisar una decisión aceptada y te permite cambiarlo.

**Qué más incluye el kit**

- **[Ejemplo listo para usar](exemplo/decisoes)**: muestra seis registros inventados, uno completo y cinco con errores intencionales para que veas cómo funciona la verificación.
- **[Guía de implementación (en portugués)](PLAYBOOK.md)**: te muestra cómo construir el kit desde cero, paso a paso, con instrucciones listas para darle a tu IA y una verificación en cada etapa.
- **[Reglas por escrito (en portugués)](SPEC.md)**: describe cada problema que señala la verificación y te da una base para cambiar las reglas o crear otras.
- **[Pruebas](tests/test_adr.py)**: comprueba con 17 pruebas automáticas que las reglas y los comandos del programa funcionan como se describe.

## El proceso, de principio a fin

1. ⚙️ Descargar: `git clone https://github.com/inematds/decisao-que-sobrevive && cd decisao-que-sobrevive`
2. ⚙️ Comprobar que funciona: `python3 -m unittest discover -s tests` (17 pruebas)
3. ⚙️ Ejecutar el ejemplo: `python3 adr.py conferir exemplo/decisoes --config config.json --hoje 2027-06-01` (6 problemas en 6 registros; `--hoje` fija la fecha para que el resultado no cambie)
4. 🧠 Registrar tu primera decisión: `python3 adr.py novo "Título da decisão" --pasta decisoes --responsavel "Seu nome"` y completar el archivo creado
5. 🧠 ¿Cambió una decisión anterior? `python3 adr.py novo "Novo título" --pasta decisoes --substitui 0001` (el 0001 pasa a `substituida`)
6. ⚙️ Comprobar: `python3 adr.py conferir decisoes --config config.json` (código de salida 1 si hay algún problema)
7. ⚙️ Recibir el aviso: `... --ao-avisar 'echo "$CLASSE $ARQUIVO" >> avisos.txt'` (sustituye `echo` por un aviso por correo electrónico o chat)
8. ⚙️ Generar el índice: `python3 adr.py indice decisoes` (crea `decisoes/indice.md`)
9. ⚙️ Varios equipos: coloca la carpeta `decisoes` en el repositorio compartido y ejecuta el paso 6 en la integración continua. Si devuelve el código 1, el cambio no se incorpora.
10. 🧠 Revisar cada alerta: el kit señala los problemas de formato y tú tomas la decisión

## Límites

- Se probó únicamente con los registros de ejemplo y casos escritos a mano (17 pruebas). No se ha probado con un equipo real.
- Comprueba la estructura del registro (campos, alternativas, sustitución, fecha de revisión), no si la decisión es buena.
- No lee tu código ni sabe si se siguió la decisión.
- No sustituye la conversación ni la gobernanza: ayuda a recordar el porqué.

Construir desde cero: [PLAYBOOK.md](PLAYBOOK.md). Enfoque y fuentes: [FOCO.md](FOCO.md). Reglas: [SPEC.md](SPEC.md).