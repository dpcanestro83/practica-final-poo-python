```mermaid
graph TD
    A[Inicio: Instanciar GestorCocina] --> B{Mostrar Menú Principal}
    B -->|Opción 1| C[Ingresar Datos Receta]
    C --> C1[Validar Categoría]
    C1 --> C2[Crear Objeto Receta]
    C2 --> C3[Guardar en Gestor] --> B
    
    B -->|Opción 2| D[Ingresar Datos Equipo]
    D --> D1[Crear Objeto Equipo]
    D1 --> D2[Guardar en Gestor] --> B
    
    B -->|Opción 3| E[Mostrar Todo] --> B
    
    B -->|Opción 4| F[Buscar Receta por Título]
    F --> F1{¿Existe?}
    F1 -- Si --> F2[Pedir Nueva Fecha]
    F2 --> F3[Actualizar Fecha y Revisión +1] --> B
    F1 -- No --> F4[Mostrar Error] --> B
    
    B -->|Opción 5| G[Buscar Equipo por Código]
    G --> G1{¿Existe?}
    G1 -- Si --> G2[Setear fecha mant. a HOY] --> B
    G1 -- No --> G3[Mostrar Error] --> B
    
    B -->|Opción 6| H[Salir]
    H --> I((Fin del Programa))
