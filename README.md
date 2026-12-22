# Simulación del comedor universitario - UNH

Curso: Herramientas Tecnológicas para Ingeniería (2026-2).
Carpeta de trabajo: `Proyecto_Comedor/`.

## Problema
En hora punta se forma una fila de 50 o más personas para sacar el cupo en la máquina (afuera).
Una segunda fila (adentro, máximo 10 personas) espera el servido del plato. La máquina no deja
pasar a más personas hasta que avance la segunda fila, por lo que el mostrador frena a todo el sistema.

## Objetivo
Identificar el cuello de botella con una simulación y proponer una mejora que reduzca la espera.

## Herramientas
- Python (pandas, matplotlib): análisis de datos.
- AutoCAD: plano actual y propuesto del comedor.
- AnyLogic PLE: simulación de eventos discretos.
- GitHub: control de versiones y tablero de tareas (Projects).

## Contenido de `Proyecto_Comedor/`
- `datos/`: mediciones (`maquina.csv`, `mostrador.csv`, `comida.csv`).
- `comedor.py`: análisis de datos y gráficos.
- `informe/`: gráficos y `resumen.txt`.
- `plano/`: planos de AutoCAD (.dwg).
- `modelo/`: modelo de AnyLogic (pendiente).

## Cómo reproducir el análisis
```
pip install pandas matplotlib
cd Proyecto_Comedor
python comedor.py
```

## Notas sobre los datos
- 33 personas en la máquina, 33 en el mostrador y 14 en comida (una sola sesión de observación, 21/12/2026).
- Se descartó un dato de comida con valor 0 (error de anotación).
- Algunos parámetros del modelo son estimados y calibrados, no medidos directamente.
