# Proyecto: Ejemplo de Factory Method, SOLID e Inyección de Dependencias en Python

Este proyecto muestra un ejemplo sencillo donde se aplican estos tres conceptos:

- Patrón de diseño Factory Method
- Principios SOLID
- Inyección de Dependencias (Dependency Injection)

El ejemplo consiste en una fábrica que crea diferentes tipos de personajes. Cada personaje recibe un comportamiento o acción por medio de inyección de dependencias, lo que permite mantener el código flexible y fácil de extender.

## Contenido del proyecto

1. Clases de accion:
   - AccionGuerrero
   - AccionAgricultor

2. Clase personaje:
   - Recibe una acción por inyección de dependencias
   - Incluye los métodos:
     - hacer()
     - mostrar()

3. Clase Factory_method:
   - Implementa el patrón Factory Method
   - Crea instancias de personajes según el tipo solicitado

## Comando de ejecución
python main.py

