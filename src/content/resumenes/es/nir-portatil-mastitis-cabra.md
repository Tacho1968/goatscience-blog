---
numero: 6
fecha: 2026-12-07
titulo: "¿Puede un NIR de bolsillo detectar la mastitis subclínica en leche de cabra?"
idea: "Un espectrómetro NIR de mano, leyendo la leche a través del tubo y sin preparación, acertó en el 84 % de las muestras al distinguir medias ubres con inflamación según la catelicidina. Es prometedor como cribado rápido, pero todavía exploratorio."
etiquetas: ["mastitis", "NIR", "calidad de leche", "diagnóstico rápido"]
borrador: false
articulo:
  titulo: "Portable near-infrared spectroscopy and linear support vector machine classifiers for rapid screening of subclinical inflammation in dairy goat milk"
  autores: "Tangorra F, Ighina E, Buoio E, Santandrea F, Penati M, Fusar Poli S, Mezzetti M, Addis MF"
  revista: "JDS Communications"
  anio: 2026
  doi: "10.3168/jdsc.2026-1021"
  accesoAbierto: true
---

## ¿Qué se preguntaban?

En cabras, la mastitis subclínica, la que no se ve, es mucho más frecuente que la clínica. Detectarla no es fácil: el recuento de células somáticas (RCS) es más alto y variable en cabras que en vacas, cambia mucho a lo largo de la lactación, y el test de California depende de quien lo hace.

La catelicidina es un péptido antimicrobiano que la ubre libera cuando hay inflamación, y se considera un marcador más específico que el RCS en cabras. Pero se mide en el laboratorio.

Los autores, de la Universidad de Milán, se preguntaron si un espectrómetro de infrarrojo cercano (NIR) portátil, combinado con un algoritmo de aprendizaje automático, podría detectar en segundos los cambios de la leche asociados a la inflamación.

## ¿Qué hicieron?

Recogieron 228 muestras de leche de medias ubres de 114 cabras Saanen y Alpinas de dos granjas del norte de Italia, en lactación avanzada (unos 239 días). Excluyeron las cabras con mastitis clínica.

- **Midieron cada muestra con un NIR de mano** (900–1.700 nm), directamente a través del tubo de plástico, sin ninguna preparación.
- **Como referencia usaron dos criterios**: la presencia o ausencia de catelicidina en la leche, y un RCS por encima de 1.000.000 células/mL.
- **Entrenaron un modelo** con 171 muestras y lo comprobaron con las otras 57, que el modelo no había visto.

## ¿Qué encontraron?

**Con la catelicidina como referencia, el NIR funcionó razonablemente bien.** En las 57 muestras de validación acertó el 84 % de las veces: reconoció el 69 % de las medias ubres inflamadas (sensibilidad) y el 90 % de las sanas (especificidad).

**Con el RCS como referencia, funcionó peor**: acertó el 65 %, con una sensibilidad del 52 % y una especificidad del 72 %. Aun así, la diferencia entre los dos modelos no fue estadísticamente significativa, porque la muestra de validación era pequeña.

**La inflamación era frecuente y casi siempre por estafilococos menores.** El 35 % de las muestras tenía catelicidina, y el 17 % dio cultivo positivo, sobre todo por *Staphylococcus caprae* y *S. equorum*.

## ¿Por qué importa?

Un aparato de bolsillo que da un resultado en segundos, sin reactivos ni preparación, podría servir para hacer un **primer cribado en la granja**: señalar qué medias ubres conviene analizar en el laboratorio o vigilar más de cerca.

Los autores lo dejan claro: no sustituye al cultivo bacteriológico, no dice qué germen hay y, con la sensibilidad actual, se le escaparía aproximadamente una de cada tres medias ubres inflamadas. Es una herramienta de triaje, no de diagnóstico.

## Limitaciones

- **Estudio pequeño y exploratorio**: dos granjas y solo 57 muestras para la validación. Hace falta confirmarlo con más granjas y datos independientes.
- **Solo lactación avanzada.** Al final de la lactación, la involución de la ubre también puede elevar la catelicidina, así que los resultados podrían no valer igual en otras fases.
- **Las dos medias ubres de una cabra no son independientes**, y el análisis no lo tuvo en cuenta, como reconocen los autores. Una posible debilidad que no mencionan: al repartir las muestras al azar, las dos mitades de una misma cabra pueden haber quedado una en el entrenamiento y otra en la validación, lo que podría hacer los resultados algo optimistas.
- **El tubo de plástico también absorbe en el NIR**, y no se comprobó cuánto influyó en la señal.
- **Ninguna referencia es perfecta.** Ni la catelicidina, medida solo como presente o ausente, ni el RCS son un patrón definitivo de inflamación.
