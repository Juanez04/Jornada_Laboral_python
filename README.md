# Evaluación Final POA - Fase 5: Cálculo y Clasificación de Jornada Laboral

**Universidad Nacional Abierta y a Distancia (UNAD)**  
**Escuela de Ciencias Básicas, Tecnología e Ingeniería (ECBTI)**  
**Programa:** Ingeniería de Telecomunicaciones  
**Curso:** Fundamentos de Programación  
**Autor:** Juan Esteban Zapata Acosta  

---

## Descripción del Problema (Problema 5)

Se requiere desarrollar una solución en Python que procese una matriz con el registro de horas trabajadas durante la semana laboral (lunes a viernes) por un equipo de 4 recursos, con el siguiente formato:

```text
[Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
```

El sistema debe calcular el total de horas semanales por cada persona y clasificar su jornada laboral según la regla de negocio establecida.

---

## Requisitos y Lógica de Negocio

* **Matriz de entrada:** Estructura de 4 filas (recursos) y 6 columnas (nombre del recurso y horas trabajadas cada día hábil).
* **Modularidad:** Implementación de funciones dedicadas para el cálculo/clasificación (`calcular_y_clasificar_jornada`) y la presentación de resultados (`mostrar_reporte`).
* **Regla de clasificación:**
  * **Sobretiempo:** Si el total de horas semanales es **mayor a 40**.
  * **Horario estándar:** Si el total de horas semanales es **menor o igual a 40**.
* **Salida esperada:** Visualización en consola del nombre de cada recurso, el total de horas trabajadas en la semana y la clasificación correspondiente.

---

## Estructura del Repositorio

```text
programa-python/
├── Jornada_Laboral.py    # Código fuente con la solución en Python
└── README.md             # Documentación del proyecto
```

---

## Ejecución del Programa

### Requisitos previos
* Tener instalado **Python 3.10** o superior.

### Pasos para ejecutar
1. Clonar o descargar el repositorio:
   ```bash
   git clone https://github.com/TU_USUARIO/programa-python.git
   cd programa-python
   ```
2. Ejecutar el script principal desde la terminal:
   ```bash
   python Jornada_Laboral.py
   ```

---

## Ejemplo de Salida en Consola

```text
=== REPORTE SEMANAL DE JORNADA LABORAL ===
Recurso: Ana          | Total horas:    40 | Jornada: Horario estándar
Recurso: Luis         | Total horas:  42.5 | Jornada: Sobretiempo
Recurso: Marta        | Total horas:  37.5 | Jornada: Horario estándar
Recurso: Carlos       | Total horas:  40.5 | Jornada: Sobretiempo
```
