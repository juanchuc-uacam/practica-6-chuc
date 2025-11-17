# Práctica 5: Diseño de Columnas Simples en Hidráulica

## OBJETIVO
Al finalizar esta práctica, los estudiantes deberán:
- Comprender el proceso de modelado de un problema real en el contexto de la ingeniería hidráulica, desde el análisis hasta la validación de resultados.
- Aplicar estructuras de datos (listas y matrices) para representar parámetros hidráulicos.
- Implementar funciones modulares en Python que realicen:
1. Análisis: obtención y validación de datos hidráulicos.
2. Diseño: creación de funciones que resuelvan el problema paso a paso.
3. Pruebas: verificación de resultados con datos controlados.
- Calcular, a partir de datos hidráulicos (carga, pérdidas y caudales), el diámetro y parámetros de una columna simple.
- Integrar y ejecutar un programa que muestre los resultados de forma clara y verificable.
- Diseñar una interfaz gráfica que permita al usuario introducir datos y visualizar los resultados.


---

## MARCO TEÓRICO

### 1. Modelado de problemas en Ingeniería Hidráulica  
El modelado en hidráulica consiste en traducir fenómenos físicos (flujo, presión, pérdidas de energía) a ecuaciones que permitan diseñar infraestructuras eficientes. El proceso implica tres fases:
  
**Análisis**
- Identificación del sistema: tubería o columna simple.
- Determinación de entradas: caudal Q, rugosidad 𝑘, longitud L, carga disponible 𝐻.

**Diseño**
- Se definen ecuaciones para obtener el diámetro que satisface el caudal y la carga disponible.
- Se utilizan ecuaciones como Hazen–Williams o Darcy–Weisbach.
- Se construyen funciones para automatizar el cálculo.

**Pruebas**
- Se verifican casos simples con parámetros conocidos.
- Se comprueba que el programa responda correctamente a entradas no válidas.

## 2. Columnas simples en hidráulica
Una columna simple es una tubería vertical usada para elevar agua desde un nivel inferior a uno superior. Se utiliza en pozos, sistemas de bombeo y estaciones de transferencia.

**Parámetros de diseño principales**
- Caudal (Q) en L/s o m³/s.
- Altura manométrica (H).
- Pérdidas por fricción en la columna.
-Diámetro interior (D) requeridos para mantener una velocidad adecuada.

**Ecuaciones básicas**
Para el diseño se emplean ecuaciones como:

**Darcy–Weisbach**

​<img width="188" height="88" alt="image" src="https://github.com/user-attachments/assets/62f4729a-9e21-47f6-8ee1-dfe1f84071f0" />

Donde:
- ℎ𝑓: pérdida por fricción.
- 𝑓: factor de fricción.
- 𝑉: velocidad del flujo.

**Continuidad**
- Q=VA

**Área de una tubería**

<img width="150" height="73" alt="image" src="https://github.com/user-attachments/assets/a91ba033-92dd-4f47-af9c-650ec4f0a80f" />

Con estas relaciones se puede resolver el diámetro requerido para cumplir la carga disponible.

## 3. Representación de datos mediante matrices
Para automatizar cálculos, se usa Python con listas y matrices. Ejemplo de representación:

<img width="564" height="154" alt="image" src="https://github.com/user-attachments/assets/f56e729d-558b-46b3-8f86-9d7266be60f4" />

Cada fila corresponde a una columna distinta.

## Cálculo del diámetro y pérdidas
Para cada columna:
1. Suponer un diámetro inicial.
2. Calcular velocidad.
3. Calcular pérdidas.
4. Ajustar diámetro hasta cumplir la carga disponible.

En Python, este proceso se realiza mediante iteraciones y funciones modulares.


---
