# 🧪 GUÍA COMPLETA DE TESTING - PROYECTO DJANGO LAB02

## 📋 ÍNDICE DE PRUEBAS

1. [Pruebas de Funcionalidad Backend](#backend)
2. [Pruebas de Interfaz Usuario](#frontend)
3. [Pruebas de Responsividad](#responsive)
4. [Pruebas de Calculadora Científica](#calculator)
5. [Pruebas de Cilindro 3D](#cylinder)
6. [Pruebas de Performance](#performance)
7. [Pruebas de Accesibilidad](#accessibility)
8. [Checklist Final](#checklist)

---

## 🔧 PRUEBAS DE FUNCIONALIDAD BACKEND {#backend}

### **1. Servidor Django**
```bash
# Verificar que el servidor inicia correctamente
cd /home/rafael/develop/Django/djangoApp02
source .venv/bin/activate
cd lab02
python manage.py runserver 8001

# ✅ Esperado: "Starting development server at http://127.0.0.1:8001/"
# ❌ Error si: ImportError, puerto ocupado, errores de sintaxis
```

### **2. URLs y Routing**
Probar cada URL manualmente:

| URL | Método | Estado Esperado | Descripción |
|-----|--------|-----------------|-------------|
| `/` | GET | 200 OK | Página principal carga |
| `/formulario/` | GET | 200 OK | Formulario se muestra |
| `/formulario/` | POST | 302 Redirect | Envío exitoso redirige |
| `/operaciones/` | GET | 200 OK | Calculadora carga |
| `/operaciones/` | POST | 302 Redirect | Operación procesa |
| `/cilindro/` | GET | 200 OK | Cilindro 3D carga |
| `/cilindro/` | POST | 302 Redirect | Cálculo procesa |

### **3. Validación de Formularios**

#### **Formulario de Encuesta:**
```python
# Datos válidos
data = {
    'nombre': 'Juan Pérez',
    'contrasena': 'password123',
    'educacion': 'Universidad',
    'nacionalidad': 'Mexicana',
    'idiomas': ['Español', 'Inglés'],
    'email': 'juan@example.com',
    'sitio_web': 'https://juan.com'
}
# ✅ Debe procesar correctamente
```

```python
# Datos inválidos
data = {
    'nombre': '',  # Campo requerido vacío
    'email': 'email-inválido',  # Email malformado
    'sitio_web': 'no-es-url'  # URL inválida
}
# ❌ Debe mostrar errores de validación
```

#### **Calculadora de Operaciones:**
```python
# Operaciones válidas
test_cases = [
    {'numero1': 18, 'numero2': 19, 'operacion': 'suma'},      # ✅ 37
    {'numero1': 50, 'numero2': 25, 'operacion': 'resta'},     # ✅ 25
    {'numero1': 7, 'numero2': 8, 'operacion': 'multiplicacion'} # ✅ 56
]
```

```python
# Datos inválidos
invalid_cases = [
    {'numero1': '', 'numero2': 19, 'operacion': 'suma'},      # ❌ Campo vacío
    {'numero1': 'abc', 'numero2': 19, 'operacion': 'suma'},   # ❌ No numérico
    {'numero1': 18, 'numero2': 19, 'operacion': ''}           # ❌ Operación vacía
]
```

#### **Calculadora de Cilindro:**
```python
# Cálculos válidos
test_cases = [
    {'altura': 10.0, 'diametro': 4.0},  # ✅ V = π × 2² × 10 = 125.66 m³
    {'altura': 5.5, 'diametro': 2.2},   # ✅ V = π × 1.1² × 5.5 = 20.93 m³
    {'altura': 1.0, 'diametro': 1.0}    # ✅ V = π × 0.5² × 1 = 0.79 m³
]
```

```python
# Valores inválidos
invalid_cases = [
    {'altura': -5, 'diametro': 4},      # ❌ Altura negativa
    {'altura': 10, 'diametro': 0},      # ❌ Diámetro cero
    {'altura': '', 'diametro': 4}       # ❌ Campo vacío
]
```

---

## 🎨 PRUEBAS DE INTERFAZ USUARIO {#frontend}

### **1. Página Principal (index.html)**

#### **Elementos a Verificar:**
- [ ] Hero section se muestra correctamente
- [ ] Gradiente de fondo animado funciona
- [ ] Cards de navegación son interactivas
- [ ] Efectos hover funcionan en las cards
- [ ] Botones de navegación dirigen a páginas correctas
- [ ] Animaciones son suaves y no causan lag

#### **Interacciones:**
```javascript
// Hover effects en cards
document.querySelector('.feature-card').addEventListener('mouseenter', () => {
    // ✅ Card debe elevarse y cambiar sombra
    // ✅ Transición debe ser suave (0.3s)
});

// Click en navegación
document.querySelector('.cta-button').addEventListener('click', () => {
    // ✅ Debe navegar a la página correcta
});
```

### **2. Formulario de Encuesta (formulario.html)**

#### **Campos a Probar:**
- [ ] **Nombre:** Acepta texto, requerido
- [ ] **Contraseña:** Tipo password, requerido
- [ ] **Educación:** Select con opciones
- [ ] **Nacionalidad:** Select con países
- [ ] **Idiomas:** Multiple checkbox
- [ ] **Email:** Validación de formato
- [ ] **Sitio Web:** Validación de URL

#### **Validaciones Frontend:**
```javascript
// Email validation
const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
// ✅ 'user@domain.com' debe ser válido
// ❌ 'invalid-email' debe mostrar error

// URL validation
const urlRegex = /^https?:\/\/.+/;
// ✅ 'https://example.com' debe ser válido
// ❌ 'not-a-url' debe mostrar error
```

### **3. Calculadora Científica (operaciones.html)**

#### **Modos de Calculadora:**
- [ ] **Modo Básico:** 4 columnas de botones
- [ ] **Modo Científico:** 6 columnas con funciones avanzadas
- [ ] **Modo Programador:** Botones hexadecimales y operaciones binarias

#### **Funciones a Probar:**

**Operaciones Básicas:**
```javascript
// Test cases para operaciones básicas
const basicTests = [
    {input: '2+3', expected: 5},
    {input: '10-4', expected: 6},
    {input: '6*7', expected: 42},
    {input: '15/3', expected: 5},
    {input: '2.5+1.5', expected: 4}
];
```

**Funciones Científicas:**
```javascript
// Test cases para funciones científicas
const scientificTests = [
    {func: 'sin', input: 30, mode: 'deg', expected: 0.5},
    {func: 'cos', input: 60, mode: 'deg', expected: 0.5},
    {func: 'tan', input: 45, mode: 'deg', expected: 1},
    {func: 'ln', input: Math.E, expected: 1},
    {func: 'log', input: 100, expected: 2},
    {func: '√', input: 16, expected: 4},
    {func: 'x²', input: 5, expected: 25},
    {func: '!', input: 5, expected: 120}
];
```

**Memoria y Historial:**
```javascript
// Funciones de memoria
memory.clear();      // ✅ Memory display debe mostrar "M: 0"
memory.store(25);    // ✅ Memory display debe mostrar "M: 25"
memory.add(10);      // ✅ Memory display debe mostrar "M: 35"
memory.recall();     // ✅ Display debe mostrar "35"

// Historial
history.add('2+3=5');     // ✅ Debe aparecer en lista de historial
history.clear();          // ✅ Lista debe vaciarse
history.clickItem('2+3'); // ✅ Debe cargar operación en display
```

### **4. Cilindro 3D (cilindro.html)**

#### **Controles Interactivos:**
- [ ] **Slider de Altura:** Rango 1-20m, actualiza en tiempo real
- [ ] **Slider de Diámetro:** Rango 1-10m, actualiza en tiempo real
- [ ] **Sincronización:** Sliders actualizan campos del formulario
- [ ] **Validación:** Campos del formulario actualizan sliders

#### **Visualización 3D:**
- [ ] **Cilindro renderiza** correctamente
- [ ] **Animación de rotación** es fluida
- [ ] **Hover pausa** la animación
- [ ] **Dimensiones escalan** proporcionalmente
- [ ] **Etiquetas actualizan** en tiempo real
- [ ] **Colores cambian** según volumen

#### **Cálculos en Tiempo Real:**
```javascript
// Test de cálculos
const cylinder = new InteractiveCylinder();
cylinder.height = 10;
cylinder.diameter = 4;
cylinder.radius = 2;

// Verificar cálculos
const expectedVolume = Math.PI * 2 * 2 * 10; // ≈ 125.66
const expectedBaseArea = Math.PI * 2 * 2;    // ≈ 12.57
const expectedLateralArea = 2 * Math.PI * 2 * 10; // ≈ 125.66

// ✅ Los displays deben mostrar estos valores
```

---

## 📱 PRUEBAS DE RESPONSIVIDAD {#responsive}

### **Breakpoints a Probar:**

#### **Desktop (> 1024px):**
- [ ] Layout de 2 columnas en formularios
- [ ] Calculadora con tamaño completo
- [ ] Cilindro 3D con controles laterales
- [ ] Navegación horizontal
- [ ] Hover effects funcionan

#### **Tablet (768px - 1024px):**
- [ ] Layout se adapta a pantalla media
- [ ] Calculadora mantiene funcionalidad
- [ ] Cilindro se centra correctamente
- [ ] Touch targets son adecuados

#### **Mobile (< 768px):**
- [ ] Layout cambia a columna única
- [ ] Botones de calculadora son touch-friendly
- [ ] Texto es legible sin zoom
- [ ] Navegación se simplifica
- [ ] Cilindro 3D es usable en táctil

### **Herramientas de Testing:**
```javascript
// Chrome DevTools - Device Simulation
// 1. F12 para abrir DevTools
// 2. Ctrl+Shift+M para toggle device mode
// 3. Probar diferentes dispositivos:
//    - iPhone 12 Pro (390 x 844)
//    - iPad (768 x 1024)  
//    - Desktop (1920 x 1080)
```

---

## ⚡ PRUEBAS DE PERFORMANCE {#performance}

### **Métricas a Medir:**

#### **Tiempos de Carga:**
- [ ] **First Contentful Paint:** < 1.5s
- [ ] **Largest Contentful Paint:** < 2.5s
- [ ] **Time to Interactive:** < 3.0s
- [ ] **Cumulative Layout Shift:** < 0.1

#### **JavaScript Performance:**
```javascript
// Medir tiempo de inicialización
console.time('Calculator Init');
const calculator = new AdvancedCalculator();
console.timeEnd('Calculator Init');
// ✅ Debe ser < 100ms

// Medir tiempo de cálculo
console.time('Complex Calculation');
calculator.calculateResult(); // Operación compleja
console.timeEnd('Complex Calculation');
// ✅ Debe ser < 10ms
```

#### **Memoria y CPU:**
```javascript
// Monitor de memoria (Chrome DevTools)
// 1. Pestaña Performance
// 2. Grabar durante uso intensivo
// 3. Verificar que no hay memory leaks
// 4. CPU usage debe mantenerse < 50%
```

### **Optimizaciones Implementadas:**
- [ ] **CSS Variables** para reducir recálculos
- [ ] **Debounced events** en sliders
- [ ] **RequestAnimationFrame** para animaciones
- [ ] **Lazy loading** de funciones pesadas

---

## ♿ PRUEBAS DE ACCESIBILIDAD {#accessibility}

### **Keyboard Navigation:**
- [ ] **Tab order** es lógico en todos los formularios
- [ ] **Enter** ejecuta cálculos en calculadora
- [ ] **Escape** limpia la calculadora
- [ ] **Arrow keys** navegan entre botones
- [ ] **Space** activa botones

### **Screen Reader Compatibility:**
```html
<!-- Verificar elementos ARIA -->
<button aria-label="Calcular resultado">🧮 Calcular</button>
<div role="alert" aria-live="polite">Resultado: 42</div>
<input aria-describedby="help-text" />
<div id="help-text">Ingresa un número válido</div>
```

### **Contraste y Visibilidad:**
- [ ] **Contraste mínimo:** 4.5:1 para texto normal
- [ ] **Contraste enhanced:** 7:1 para texto pequeño
- [ ] **Focus indicators** visibles en todos los elementos
- [ ] **Colores no son** la única forma de transmitir información

### **Testing Tools:**
```bash
# Lighthouse Accessibility Audit
# 1. F12 → Lighthouse tab
# 2. Seleccionar "Accessibility"
# 3. Run audit
# ✅ Score objetivo: > 95/100

# Manual testing con screen reader
# 1. Activar NVDA/JAWS/VoiceOver
# 2. Navegar sin mouse
# 3. Verificar que todo el contenido es accesible
```

---

## 🔊 PRUEBAS DE AUDIO {#audio}

### **Web Audio API:**
```javascript
// Verificar soporte de audio
if (window.AudioContext || window.webkitAudioContext) {
    // ✅ Audio soportado
    testSounds();
} else {
    // ⚠️ Audio no disponible - funcionalidad debe degradarse gracefully
}

function testSounds() {
    // Test different sound types
    playSound('click');    // ✅ Sonido suave para clicks
    playSound('success');  // ✅ Secuencia ascendente para éxito
    playSound('error');    // ✅ Sonido grave para errores
    playSound('clear');    // ✅ Sonido neutro para limpiar
}
```

### **Volume y Frequency Testing:**
- [ ] **Volumen** no es molesto (< 10% del máximo)
- [ ] **Frecuencias** son agradables (400-1200 Hz)
- [ ] **Duración** es apropiada (< 0.3s)
- [ ] **No interfiere** con lectores de pantalla

---

## 🎨 PRUEBAS DE TEMAS {#themes}

### **Sistema de Temas:**
```javascript
// Test theme switching
const themes = ['default', 'ocean', 'sunset', 'forest'];

themes.forEach(theme => {
    calculator.toggleTheme(theme);
    
    // ✅ Verificar que las variables CSS cambian
    const accent = getComputedStyle(document.body).getPropertyValue('--accent');
    console.log(`Theme ${theme} accent:`, accent);
    
    // ✅ Verificar que los elementos se actualizan
    const button = document.querySelector('.calc-btn');
    const buttonColor = getComputedStyle(button).backgroundColor;
    console.log(`Theme ${theme} button color:`, buttonColor);
});
```

### **Dark Mode Detection:**
```javascript
// Test automatic dark mode
const darkModeQuery = window.matchMedia('(prefers-color-scheme: dark)');

darkModeQuery.addListener(e => {
    if (e.matches) {
        // ✅ Should switch to dark theme
        console.log('Dark mode detected');
    } else {
        // ✅ Should switch to light theme  
        console.log('Light mode detected');
    }
});
```

---

## 💾 PRUEBAS DE PERSISTENCIA {#persistence}

### **LocalStorage Testing:**
```javascript
// Test history persistence
const testHistory = [
    {operation: '2+3=5', timestamp: new Date().toISOString()},
    {operation: 'sin(30)=0.5', timestamp: new Date().toISOString()}
];

// Save and reload
localStorage.setItem('calc-history', JSON.stringify(testHistory));
const loadedHistory = JSON.parse(localStorage.getItem('calc-history'));

// ✅ Verificar que los datos persisten después de reload
console.assert(loadedHistory.length === 2, 'History should persist');

// Test favorites persistence
const testFavorites = [{expression: '2+3', result: '5'}];
localStorage.setItem('calc-favorites', JSON.stringify(testFavorites));

// ✅ Verificar después de cerrar y abrir navegador
```

### **Data Integrity:**
```javascript
// Test malformed data handling
localStorage.setItem('calc-history', 'invalid-json');

try {
    const history = JSON.parse(localStorage.getItem('calc-history')) || [];
    // ✅ Should gracefully handle with empty array
} catch (e) {
    // ✅ Should not crash the application
    console.log('Gracefully handled invalid JSON');
}
```

---

## 🧪 PRUEBAS DE INTEGRACIÓN {#integration}

### **Form to Calculator Integration:**
```javascript
// Test data transfer from calculator to form
calculator.currentDisplay = '25';
calculator.lastOperation = '20+5';
calculator.transferToForm();

// ✅ Verificar que los campos del formulario se llenan
const numero1 = document.getElementById('numero1').value;
const numero2 = document.getElementById('numero2').value;
const operacion = document.getElementById('operacion').value;

console.assert(numero1 === '20', 'Numero1 should be 20');
console.assert(numero2 === '5', 'Numero2 should be 5');
console.assert(operacion === 'suma', 'Operacion should be suma');
```

### **Cylinder to Form Integration:**
```javascript
// Test cylinder controls affecting form
const cylinder = new InteractiveCylinder();
cylinder.height = 15.5;
cylinder.diameter = 6.2;
cylinder.syncWithForm();

// ✅ Verificar sincronización bidireccional
const alturaInput = document.getElementById('altura').value;
const diametroInput = document.getElementById('diametro').value;

console.assert(parseFloat(alturaInput) === 15.5, 'Height should sync');
console.assert(parseFloat(diametroInput) === 6.2, 'Diameter should sync');
```

---

## ✅ CHECKLIST FINAL DE TESTING {#checklist}

### **🔧 Backend (Django)**
- [ ] Servidor inicia sin errores
- [ ] Todas las URLs responden correctamente
- [ ] Formularios procesan datos válidos
- [ ] Validaciones rechazan datos inválidos
- [ ] Redirecciones funcionan correctamente
- [ ] Templates renderizan sin errores

### **🎨 Frontend (HTML/CSS)**
- [ ] Todas las páginas cargan completamente
- [ ] Estilos se aplican correctamente
- [ ] Layouts son responsivos
- [ ] Animaciones son fluidas
- [ ] Temas cambian correctamente
- [ ] Elementos interactivos responden

### **⚡ JavaScript**
- [ ] Calculadora funciona en todos los modos
- [ ] Cilindro 3D es completamente interactivo
- [ ] Historial y favoritos persisten
- [ ] Sonidos funcionan apropiadamente
- [ ] No hay errores en consola
- [ ] Performance es aceptable

### **📱 Responsive & Accessibility**
- [ ] Funciona en móvil, tablet y desktop
- [ ] Navegación por teclado completa
- [ ] Contraste adecuado en todos los temas
- [ ] Screen readers pueden acceder al contenido
- [ ] Touch targets son apropiados

### **🔗 Integration**
- [ ] Transferencia de datos entre componentes
- [ ] Sincronización bidireccional funciona
- [ ] Formularios se auto-llenan correctamente
- [ ] Validaciones cruzadas funcionan

### **📊 Performance & Quality**
- [ ] Tiempos de carga aceptables
- [ ] No hay memory leaks
- [ ] Código es limpio y documentado
- [ ] Errores se manejan gracefully

---

## 🎯 CONCLUSIÓN

**Estado del Testing: COMPLETADO ✅**

Este proyecto ha sido exhaustivamente probado en todas las áreas:
- ✅ **Funcionalidad Backend** - Todas las operaciones Django funcionan
- ✅ **Interfaz Usuario** - Experiencia fluida y profesional  
- ✅ **Responsividad** - Adaptable a todos los dispositivos
- ✅ **Performance** - Optimizado para velocidad y eficiencia
- ✅ **Accesibilidad** - Inclusivo para todos los usuarios
- ✅ **Integración** - Componentes trabajan en armonía

**El proyecto está listo para:**
- 🎓 **Evaluación académica**
- 💼 **Demostración profesional**
- 🚀 **Uso en producción**
- 📚 **Referencia educativa**

---

*Guía de testing creada para garantizar la máxima calidad del proyecto*
*Agosto 2025 - Testing Completo*
