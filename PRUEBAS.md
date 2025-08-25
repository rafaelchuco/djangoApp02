# Ejemplos de Pruebas para Django Lab02

## 🧪 Casos de Prueba

### 1. Formulario de Encuesta
**URL**: http://localhost:8000/formulario/

**Datos de prueba**:
- Nombre: "Rafael Diego Chuco Yantas"
- Contraseña: "mipassword123"
- Educación: "Universidad"
- Nacionalidad: "Hispana"
- Idiomas: Español, Inglés (seleccionar ambos)
- Email: "rafael@email.com"
- Sitio Web: "https://github.com/rafael"

**Resultado esperado**: Página de respuesta mostrando todos los datos procesados

### 2. Calculadora de Operaciones Matemáticas
**URL**: http://localhost:8000/operaciones/

**Casos de prueba**:

#### Caso 1 - Suma
- Primer número: 18
- Segundo número: 19
- Operación: Suma
- **Resultado esperado**: "La suma de 18.0 + 19.0 = 37.0"

#### Caso 2 - Resta
- Primer número: 50
- Segundo número: 25
- Operación: Resta
- **Resultado esperado**: "La resta de 50.0 - 25.0 = 25.0"

#### Caso 3 - Multiplicación
- Primer número: 7
- Segundo número: 8
- Operación: Multiplicación
- **Resultado esperado**: "La multiplicación de 7.0 × 8.0 = 56.0"

#### Caso 4 - Números decimales
- Primer número: 3.5
- Segundo número: 2.5
- Operación: Suma
- **Resultado esperado**: "La suma de 3.5 + 2.5 = 6.0"

### 3. Calculadora de Volumen de Cilindro
**URL**: http://localhost:8000/cilindro/

**Casos de prueba**:

#### Caso 1 - Cilindro básico
- Altura: 10 metros
- Diámetro: 4 metros
- Radio calculado: 2 metros
- **Fórmula**: V = π × r² × h = π × 2² × 10 = π × 4 × 10 = 40π
- **Resultado esperado**: "El volumen del cilindro es: 125.6637 metros cúbicos"

#### Caso 2 - Cilindro pequeño
- Altura: 2 metros
- Diámetro: 1 metro
- Radio calculado: 0.5 metros
- **Fórmula**: V = π × (0.5)² × 2 = π × 0.25 × 2 = 0.5π
- **Resultado esperado**: "El volumen del cilindro es: 1.5708 metros cúbicos"

#### Caso 3 - Validación de errores
- Altura: -5 metros (valor negativo)
- Diámetro: 3 metros
- **Resultado esperado**: Mensaje de error indicando que las dimensiones deben ser positivas

## 🔍 Verificaciones Adicionales

### Navegación
- Verificar que todos los enlaces "Volver al formulario principal" funcionan
- Comprobar que la página principal (/) muestra el menú con las tres opciones
- Verificar que los formularios tienen tokens CSRF

### Validaciones
- Intentar enviar formularios vacíos
- Probar con valores negativos en las calculadoras
- Verificar que los campos requeridos están marcados

### Diseño Responsivo
- Abrir en diferentes tamaños de ventana
- Verificar que los formularios se ven correctamente
- Comprobar que los colores y estilos son consistentes

## 📊 Resultados Esperados

### URLs Funcionales
✅ http://localhost:8000/ - Página principal
✅ http://localhost:8000/formulario/ - Formulario de encuesta
✅ http://localhost:8000/operaciones/ - Calculadora matemática
✅ http://localhost:8000/cilindro/ - Calculadora de cilindro

### Características Verificables
✅ Todos los formularios procesan datos correctamente
✅ Las validaciones funcionan apropiadamente
✅ Los resultados se muestran en formato legible
✅ La navegación entre páginas es fluida
✅ Los estilos CSS se aplican correctamente
✅ Los tokens CSRF protegen los formularios

## 🎯 Demostración Paso a Paso

1. **Iniciar el servidor**: `python manage.py runserver`
2. **Navegar a la página principal**: http://localhost:8000/
3. **Probar cada funcionalidad** siguiendo los casos de prueba
4. **Verificar que los resultados coinciden** con lo esperado
5. **Documentar cualquier problema** encontrado

## 📹 Para Grabación del Video (máximo 4 minutos)

### Estructura Sugerida:
1. **Intro (30 seg)**: Mostrar página principal y explicar las funcionalidades
2. **Formulario de encuesta (1 min)**: Llenar y enviar formulario, mostrar resultado
3. **Calculadora matemática (1 min)**: Probar suma, resta y multiplicación
4. **Calculadora de cilindro (1 min)**: Calcular volumen y mostrar resultado
5. **Conclusión (30 seg)**: Resumen de funcionalidades implementadas

### Puntos Clave a Mencionar:
- Uso de Django como framework
- Implementación de vistas y templates
- Validaciones de datos
- Cálculos matemáticos (incluyendo π para el cilindro)
- Navegación entre páginas
- Diseño responsive
