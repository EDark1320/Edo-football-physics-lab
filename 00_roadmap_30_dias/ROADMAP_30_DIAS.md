# Roadmap combinado de 30 días — Física, Ciencia de Datos y Football Analytics

**Para:** Luis (EDark1320) · **Entorno:** tablet Android + Termux · **Casa del código:** este repositorio, `EDark1320/Edo-football-physics-lab`
**Estado al crear este plan (2026-12-31):** Día 1 y Día 2 hechos y subidos a `00_roadmap_30_dias/`; Día 3 empezado, falta poco. No empiezas de cero: empiezas en el Día 3.

Este plan combina los dos roadmaps que trajiste y los completa entre sí:

- Del **Roadmap 1** tomo lo que sí funciona: un tema concreto por día, práctica futbolística diaria, recursos puntuales y portafolio al final.
- Del **Roadmap 2** tomo lo que lo hace científico: puertas de conocimiento (*learning gates*), la distinción entre datos agregados / eventos / tracking, validación temporal sin fuga de información, y tu diferenciador de físico (modelado espacial).
- Y corrijo lo que en tu entorno te haría perder el mes, ver la siguiente sección.

---

## 1. Decisiones de diseño (léelas, son el plan)

1. **Git desde el Día 1, no el 26 ni el 29.** Ambos roadmaps dejan GitHub para el final; eso es un error. Tu repo ya existe y ya subes código: el ritual diario es programar en Termux → probar → commit → push. Un día sin commit es un día que no existió para tu portafolio.
2. **Estadística antes de Machine Learning, no el Día 22.** La descriptiva entra en la Semana 2 (con Pandas) y la inferencia básica cierra la Semana 3. Sin eso, los modelos de la Semana 4 serían cajas negras.
3. **Un solo dataset columna vertebral.** Nada de dataset nuevo cada día. Semanas 2–4 trabajan sobre **una temporada de una liga de [football-data.co.uk](https://www.football-data.co.uk/)** (CSV de resultados y estadísticas agregadas por partido). Al final se suma **un puñado de partidos de StatsBomb Open Data** (eventos con coordenadas) para el mapa de tiros y el mini-modelo xG. Continuidad > variedad: cada semana le haces preguntas más difíciles a los mismos datos.
4. **Núcleo 100 % Termux nativo.** Python + biblioteca estándar (`csv`, `json`, `sqlite3`, `pathlib`) + NumPy + Pandas + Matplotlib. En Termux, `pip install numpy/pandas` suele intentar compilar código que no enlaza contra Bionic (el libc de Android) y falla o tarda horas; la vía correcta son los paquetes precompilados del repositorio de Termux (`pkg install python-numpy python-pandas`) y `tur-repo` para el resto. No pelees con tu tablet: el plan está diseñado para no necesitar esa pelea.
5. **Machine Learning desde cero con NumPy, scikit-learn solo como comparación.** Regresión lineal por mínimos cuadrados y regresión logística por descenso de gradiente, escritas por ti. Como físico, esto te conviene doblemente: entiendes el modelo (estimación de parámetros, como en tus laboratorios) y corre en cualquier tablet sin instalar nada pesado. Si el Día 25 tu entorno permite scikit-learn (p. ej. un Debian en `proot-distro` dentro del mismo Termux), comparas; si no, el plan no se detiene.
6. **Jupyter Notebook como informe, no como cuaderno de ejercicios.** Los ejercicios diarios son archivos `.py` que corren en Termux: se leen, se comparan (*diff*) y se versionan bien. El notebook aparece 4 veces (Días 7, 14, 21 y 30) como **informe semanal**: pregunta → datos → código → gráficas → conclusión → limitaciones. Cada notebook lleva su gemelo `.py` en el repo para que el historial de Git sea legible. Nada vive en Google Colab ni en Drive: si no está en Termux y en GitHub, no existe.
7. **Sin scraping de FBref.** Extraer FBref por scraping viola sus términos y te bloquean; además no lo necesitas. El Día 27 aprendes APIs/JSON con StatsBomb Open Data (descarga legítima) y la ética de extracción: `robots.txt`, términos del sitio y fuentes abiertas primero.
8. **xG solo con datos de tiros, nunca desde agregados.** Con totales de tiros y goles por partido no se puede reconstruir un xG fiable (esto lo dice bien el Roadmap 2). Por eso el mini-xG va el Día 28, con eventos de StatsBomb y geometría real: distancia y ángulo al arco. Esa es física aplicada, tu ventaja.
9. **Tu diferenciador entra en los 30 días, no en el mes 4.** El Día 26 construyes control espacial tipo Voronoi con una rejilla de NumPy (cada punto de la cancha pertenece al jugador más cercano) sobre posiciones sintéticas. Documentado como simulación, no como tracking real. Ningún analista genérico de tu nivel tendrá eso en su portafolio.
10. **Honestidad de alcance:** 30 días no dominan Python, SQL, estadística, ML y Football Analytics. Sí construyen una base funcional, un portafolio con 4 proyectos y el hábito de trabajo científico. La especialización de 6 meses viene después, sobre esta base.

## 2. Cómo se trabaja cada día

**Núcleo (obligatorio, 2.5–3.5 h):** 30 min de teoría/documentación oficial → 90–120 min programando → 30 min de reto futbolístico → 15 min de bitácora y commit. Aproximadamente 80 % práctica, 20 % teoría.

**Modo servicio social (6–8 h, cuando tengas el día completo):** no adelantes temas. Profundiza el mismo día: segundo dataset o segunda liga, reescribe el ejercicio sin mirar tu solución, agrega pruebas con `assert`, lee la documentación oficial del tema y anota 3 cosas en la bitácora. Avanzar por dominio, no por calendario: si el *gate* del día no pasa, el día se repite y el calendario se mueve. El roadmap es de 30 días de trabajo, no de 30 fechas.

**Ritual diario Termux → GitHub:**

```bash
cd ~/Edo-football-physics-lab
git pull
# ... programas y pruebas: python 00_roadmap_30_dias/diaXX_tema.py
git status
git add 00_roadmap_30_dias/diaXX_tema.py 00_roadmap_30_dias/BITACORA.md
git commit -m "diaXX: tema y qué construí"
git push
```

**Bitácora:** una entrada de 5 líneas por día en `BITACORA.md` (plantilla ya creada): qué aprendí, qué error cometí y cómo lo resolví, qué significa el resultado en fútbol, qué me falta. Esto es tu cuaderno de laboratorio.

**Reglas innegociables:** escribe el código tú mismo (no copiar-pegar); formula la pregunta antes de graficar; separa entrenamiento y evaluación; distingue correlación de causalidad; documenta limitaciones; si no puedes explicar tu código en voz alta, no está terminado.

## 3. Entorno en Termux (una sola vez, Día 1 de este plan = tu próximo día de trabajo)

```bash
pkg update && pkg upgrade
pkg install python git sqlite tur-repo
pkg install python-numpy python-pandas
pkg search matplotlib   # instala el paquete precompilado que aparezca, p. ej. python-matplotlib
python -c "import numpy, pandas, matplotlib, sqlite3; print('entorno listo')"
```

- Si un paquete científico no aparece precompilado, **no** lo fuerces con `pip`: anótalo en la bitácora y sigue; el plan tiene ruta sin él (decisiones 4 y 5).
- Jupyter: si `pkg search jupyter` ofrece paquete precompilado, instálalo y úsalo local en la tablet para los 4 informes. Si no, los informes se escriben como `.py` con celdas `# %%` y se convierten a `.ipynb` cuando el entorno lo permita; el contenido y el aprendizaje son los mismos.
- Estructura que se suma a tu repo sin romper la actual (no renombres carpetas existentes: romperías los enlaces del README):

```text
00_roadmap_30_dias/   ROADMAP_30_DIAS.md · BITACORA.md · diaXX_*.py · semanaX_informe.ipynb · sql/diaXX_*.sql
datos/                raw/ (descargas, no se suben) · processed/ (limpios, sí se suben) · README.md (fuente y licencia)
figuras/              gráficas PNG de los informes
05_proyectos/         proyecto_final_30_dias/ (Día 30)
```

## 4. El plan, día por día

Cada día: **tema núcleo → práctica → entregable en el repo → gate** (criterio para avanzar: resolver algo nuevo sin copiar y explicar por qué funciona).

### Semana 1 — Python como laboratorio (Días 1–7)

Objetivo: procesar estadísticas de partidos sin hoja de cálculo. Analogía: un programa es un modelo matemático ejecutable; las variables son tus parámetros físicos.

| Día | Tema | Práctica fútbol/física | Entregable | Gate |
|---|---|---|---|---|
| 1 ✅ hecho | Variables, tipos, operadores, `print/input` | IMC y energía cinética (ya en tu repo) | `dia01_imc.py` | Reescribirlo sin mirar apuntes (30 min de validación) |
| 2 ✅ hecho | Condicionales `if/elif/else`, operadores lógicos | Elegibilidad de jugador; % de tiros a puerta | `dia02_*.py` | Clasificar victoria/empate/derrota sin ejemplo |
| 3 ▶ en curso | Bucles `for/while`, `range()`, acumuladores | Goles totales y promedio de una temporada ficticia; Fibonacci solo 15 min de calentamiento | `dia03_bucles.py` | Promedio goleador de un delantero con datos que no viste |
| 4 | Listas, tuplas, sets, diccionarios | Diccionario de jugadores con sus estadísticas; recorrer `.items()` | `dia04_colecciones.py` | Contar goleadores únicos y el máximo sin `max()` |
| 5 | Funciones, parámetros, `return`, docstrings, `assert` | `puntos()`, `goles_por_partido()`, `conversion_tiros()` como funciones puras con pruebas | `dia05_funciones.py` | Una función nueva, probada con 3 `assert`, sin ayuda |
| 6 | Archivos CSV/JSON con biblioteca estándar, `pathlib`, excepciones | Leer `partidos.csv` creado por ti; manejar filas corruptas sin que truene | `dia06_archivos.py` + CSV de ejemplo | Leer un CSV nuevo y reportar errores de formato |
| 7 | **Proyecto 1: Football Match Analyzer** (CLI) + primer notebook-informe | Informe de jornada: G/E/P, GF, GC, diferencia, puntos, % victorias | `semana1_informe.ipynb` + su `.py` | Funciona con otro equipo/datos sin tocar el código |

Recursos Semana 1: tutorial oficial de Python en español; *Automate the Boring Stuff* (gratis) como consulta, no como curso a terminar.

### Semana 2 — NumPy, Pandas, visualización y estadística descriptiva (Días 8–14)

Objetivo: descubrir patrones en una temporada real. Analogía: NumPy es tu álgebra lineal ejecutable; un DataFrame es tu matriz de mediciones con etiquetas.

| Día | Tema | Práctica | Entregable | Gate |
|---|---|---|---|---|
| 8 | NumPy: arrays, `shape`, `dtype`, índices | Estadísticas de 20 partidos como matriz | `dia08_numpy.py` | Explicar array vs lista y cuándo usar cada uno |
| 9 | Vectorización, broadcasting, normas | Distancias entre jugadores y velocidad media sin bucles (física pura) | `dia09_vectorizado.py` | Mismo cálculo con bucle y vectorizado; comparar |
| 10 | Pandas: Series, DataFrame, `read_csv`, exploración | Cargar la temporada de football-data.co.uk; diccionario de datos | `dia10_pandas.py` + `datos/README.md` | Describir cada columna: qué es, unidades, faltantes |
| 11 | Filtrado, `loc/iloc`, ordenamiento, columnas nuevas | Rankings: tiros por gol, rendimiento local vs visitante | `dia11_filtrado.py` | Top 5 en una métrica que tú definas y justifiques |
| 12 | `groupby`, `merge`, `pivot_table` | Tabla por equipo y por localía; unir nombres completos | `dia12_agrupar.py` | Reproducir la tabla de posiciones desde los partidos |
| 13 | Matplotlib: histograma, dispersión, barras; correlación de Pearson (a mano y con Pandas) | Posesión/tiros vs goles, gráficas etiquetadas guardadas en `figuras/` | `dia13_graficas.py` | Explicar una correlación y por qué no implica causalidad |
| 14 | **Proyecto 2: EDA de una liga** (notebook-informe) | Pregunta propia → limpieza mínima → 4 gráficas → conclusiones con limitaciones | `semana2_informe.ipynb` + `.py` | Defender cada conclusión señalando su gráfica |

Recursos Semana 2: documentación oficial de NumPy, Pandas y Matplotlib (sección *Getting started* de cada una); nada más.

### Semana 3 — SQL, limpieza e inferencia básica (Días 15–21)

Objetivo: consultar como analista y concluir como científico. Analogía: SQL selecciona el subconjunto de observaciones de tu experimento; no manipulas todo a mano.

| Día | Tema | Práctica | Entregable | Gate |
|---|---|---|---|---|
| 15 | Modelo relacional, claves, SQLite desde Python (`sqlite3`) | Diseñar y crear tablas `equipos` y `partidos` | `dia15_crear_bd.py` | Explicar clave primaria/foránea con tu esquema |
| 16 | `SELECT, WHERE, ORDER BY, LIMIT` | Partidos con más goles; consultas versionadas en `.sql` | `sql/dia16_consultas.sql` | 5 consultas nuevas sin ver ejemplos |
| 17 | `GROUP BY, HAVING, COUNT/SUM/AVG/MIN/MAX` | Promedios por equipo y localía, en SQL (comparar con Pandas Día 12) | `sql/dia17_agregados.sql` | Mismo resultado por SQL y por Pandas |
| 18 | `JOIN` y subconsultas | Relacionar partidos-equipos; equipos sobre el promedio de goles | `sql/dia18_joins.sql` | Un `JOIN` + subconsulta escritos desde cero |
| 19 | CTE, `CASE WHEN`, funciones ventana (`RANK`, `ROW_NUMBER`) | Ranking por jornada y forma últimos 5 partidos | `sql/dia19_ventanas.sql` | Explicar qué hace la ventana fila por fila |
| 20 | Limpieza: nulos, duplicados, tipos, outliers; validación con `assert` | Limpiar una copia defectuosa de tu dataset y registrar cada decisión | `dia20_limpieza.py` + datos en `processed/` | Tu script detecta un defecto nuevo inyectado a propósito |
| 21 | **Proyecto 3: Football Database + estadística** (notebook-informe) | Distribución de goles vs Poisson (¿media ≈ varianza?); ventaja local con intervalo por *bootstrap* en NumPy (Monte Carlo, tu terreno) | `semana3_informe.ipynb` + `.py` | Distinguir significancia estadística de relevancia práctica |

Recursos Semana 3: SQLBolt y SQLZoo para practicar; documentación de SQLite; OpenIntro Statistics solo como consulta puntual.

### Semana 4 — Modelos honestos, eventos y física espacial (Días 22–30)

Objetivo: pasar de describir a predecir con evaluación válida, y cerrar con tu sello de físico. Analogía: ML es estimación de parámetros que debe generalizar a datos no vistos, como validar un modelo físico contra un experimento nuevo.

| Día | Tema | Práctica | Entregable | Gate |
|---|---|---|---|---|
| 22 | Plantear ML: X/y, *data leakage*, partición **temporal**, baseline | Predecir victoria local: baseline «siempre local»; features de forma previa (rolling sin futuro) | `dia22_planteamiento.py` | Señalar dónde habría fuga en un ejemplo tramposo |
| 23 | Regresión lineal desde cero (mínimos cuadrados con NumPy) | Predecir goles del local; MAE/RMSE vs baseline; interpretar coeficientes | `dia23_regresion.py` | Explicar qué significa cada coeficiente en fútbol |
| 24 | Regresión logística desde cero (sigmoide + descenso de gradiente) | Probabilidad de victoria local; estandarizar variables | `dia24_logistica.py` | Dibujar y explicar la sigmoide sin apuntes |
| 25 | Evaluación: matriz de confusión, precision/recall/F1, log loss, Brier, calibración; overfitting | Comparar baseline vs logística en el tramo temporal de prueba; árbol/Random Forest solo si tu entorno permite scikit-learn | `dia25_evaluacion.py` | Decir si tu modelo le gana al baseline y con qué métrica |
| 26 | **Física espacial:** control territorial tipo Voronoi con rejilla NumPy | Área controlada por jugador con 22 posiciones sintéticas; figura de cancha en `figuras/` | `dia26_control_espacial.py` | Explicar por qué es simulación y qué dato real lo convertiría en medición (tracking) |
| 27 | APIs, HTTP, JSON con `requests`; ética de extracción | Descargar eventos de unos partidos de StatsBomb Open Data; mapa de tiros con coordenadas; por qué no scraping de FBref | `dia27_statsbomb.py` | Explicar la estructura de un evento y su sistema de coordenadas |
| 28 | **Mini-modelo xG:** geometría del tiro (distancia y ángulo al arco) + tu logística del Día 24 | xG por tiro, calibración por bins, mapa de tiros coloreado por xG (Matplotlib; mplsoccer solo si instala fácil) | `dia28_xg.py` | Explicar por qué este xG es honesto y uno desde agregados no |
| 29 | Integración y reproducibilidad: README profesional, `.gitignore`, requisitos, script de descarga de datos | Clonar tu repo en una carpeta limpia de Termux y reproducir un informe desde cero; tu dashboard Streamlit existente se enlaza, no se rehace | README actualizado | Otra persona (o tú en 3 meses) reproduce sin preguntarte |
| 30 | **Proyecto final y defensa** (notebook-informe completo) | Pregunta → datos → EDA/SQL → baseline vs modelo → xG o control espacial → limitaciones → siguientes 60 días | `05_proyectos/proyecto_final_30_dias/` | Presentarlo en 10 min y responder: ¿qué harías con datos de tracking? |

Recursos Semana 4: documentación de StatsBomb Open Data y de scikit-learn (solo la guía de inicio, si aplica); *Soccermatics* de David Sumpter como lectura de fondo, no tarea.

## 5. Puertas de conocimiento (autoevaluación honesta)

Una competencia está dominada solo cuando resuelves un problema **distinto** al de práctica y explicas por qué tu solución funciona. Marca en la bitácora, sin autoengaño:

- [ ] **Python:** programa funcional con funciones y estructuras, sin copiar tutorial.
- [ ] **NumPy/Pandas:** transformar y analizar un dataset real nuevo.
- [ ] **Visualización:** elegir la gráfica correcta para una pregunta y defenderla.
- [ ] **SQL:** `JOIN` + CTE + ventana sin depender de ejemplos.
- [ ] **Estadística:** justificar una conclusión con incertidumbre, no solo con promedios.
- [ ] **ML:** entrenar, validar temporalmente y evaluar sin fuga, contra un baseline.
- [ ] **Git/GitHub:** repo reproducible que otra persona puede clonar y correr.
- [ ] **Física aplicada:** un modelo espacial o de tiro con supuestos y limitaciones escritos.

## 6. Qué tendrás al Día 30 (portafolio)

1. Football Match Analyzer (CLI, Semana 1).
2. EDA de una liga con conclusiones defendidas (Semana 2).
3. Base de datos futbolística en SQLite con consultas versionadas (Semana 3).
4. Modelo de predicción evaluado honestamente contra baseline (Semana 4).
5. Control espacial tipo Voronoi + mini-xG geométrico: tu diferenciador de físico.
6. Cuatro notebooks-informe y una bitácora de laboratorio de 30 días, todo en este repo.

Eso es exactamente el perfil que buscan los puestos junior de datos y lo que tu servicio social necesita como base: no 20 ejercicios sueltos, sino un sistema — datos → ingeniería → estadística/física → modelo → informe — que luego crece durante 6 meses hacia eventos, redes de pases, xT y tracking cuando exista.

## 7. Errores que este plan evita a propósito

- Aprender 10 librerías a la vez: una herramienta nueva por semana, cuando el problema la pide.
- Copiar código sin entenderlo: cada gate exige resolver algo nuevo.
- Dejar Git para el final: commit diario desde hoy.
- Modelos sin baseline ni validación temporal: métricas bonitas y científicamente inválidas.
- Afirmar métricas que tus datos no sostienen (xG desde agregados, «dinámica» sin tracking).
- Pelear con instalaciones imposibles en Termux en vez de aprender ciencia de datos.
- No documentar: un README y una bitácora claros valen tanto como el código.
