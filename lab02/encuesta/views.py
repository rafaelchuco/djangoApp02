from django.shortcuts import render
import math

# Create your views here.

def index(request):
    """Vista principal con enlaces a todas las funcionalidades"""
    context = {
        'titulo': 'Laboratorio Django - Lab02'
    }
    return render(request, 'encuesta/index.html', context)

def formulario(request):
    """Vista para mostrar el formulario de encuesta"""
    context = {
        'titulo': 'Formulario de Encuesta'
    }
    return render(request, 'encuesta/formulario.html', context)

def respuesta(request):
    """Vista para procesar y mostrar los datos del formulario de encuesta"""
    if request.method == 'POST':
        nombre = request.POST.get('nombre', '')
        password = request.POST.get('password', '')
        educacion = request.POST.get('educacion', '')
        nacionalidad = request.POST.get('nacionalidad', '')
        idiomas = request.POST.getlist('idiomas')
        email = request.POST.get('email', '')
        sitioweb = request.POST.get('sitioweb', '')
        
        context = {
            'titulo': 'Respuesta de la Encuesta',
            'nombre': nombre,
            'clave': '*' * len(password),  # Ocultamos la contraseña
            'educacion': educacion,
            'nacionalidad': nacionalidad,
            'idiomas': idiomas,
            'correo': email,
            'website': sitioweb,
        }
        return render(request, 'encuesta/respuesta.html', context)
    else:
        # Si no es POST, redirigir al formulario
        return formulario(request)

def operaciones(request):
    """Vista para mostrar el formulario de operaciones matemáticas"""
    context = {
        'titulo': 'Calculadora de Operaciones Matemáticas'
    }
    return render(request, 'encuesta/operaciones.html', context)

def resultado_operacion(request):
    """Vista para procesar y mostrar el resultado de operaciones matemáticas"""
    if request.method == 'POST':
        try:
            numero1 = float(request.POST.get('numero1', 0))
            numero2 = float(request.POST.get('numero2', 0))
            operacion = request.POST.get('operacion', 'suma')
            
            if operacion == 'suma':
                resultado = numero1 + numero2
                resultado_texto = f"La suma de {numero1} + {numero2} = {resultado}"
            elif operacion == 'resta':
                resultado = numero1 - numero2
                resultado_texto = f"La resta de {numero1} - {numero2} = {resultado}"
            elif operacion == 'multiplicacion':
                resultado = numero1 * numero2
                resultado_texto = f"La multiplicación de {numero1} × {numero2} = {resultado}"
            else:
                resultado_texto = "Operación no válida"
            
            context = {
                'titulo': 'Resultado de la Operación',
                'resultado_texto': resultado_texto,
            }
            return render(request, 'encuesta/resultado_operacion.html', context)
        except ValueError:
            context = {
                'titulo': 'Error en la Operación',
                'resultado_texto': 'Error: Por favor ingrese números válidos',
            }
            return render(request, 'encuesta/resultado_operacion.html', context)
    else:
        return operaciones(request)

def cilindro(request):
    """Vista para mostrar el formulario de cálculo de volumen de cilindro"""
    context = {
        'titulo': 'Calculadora de Volumen de Cilindro'
    }
    return render(request, 'encuesta/cilindro.html', context)

def resultado_cilindro(request):
    """Vista para procesar y mostrar el resultado del volumen del cilindro"""
    if request.method == 'POST':
        try:
            altura = float(request.POST.get('altura', 0))
            diametro = float(request.POST.get('diametro', 0))
            
            if altura <= 0 or diametro <= 0:
                raise ValueError("Las dimensiones deben ser positivas")
            
            radio = diametro / 2
            # Fórmula del volumen del cilindro: V = π * r² * h
            volumen = math.pi * (radio ** 2) * altura
            
            resultado_texto = f"El volumen del cilindro es: {volumen:.4f} metros cúbicos"
            
            context = {
                'titulo': 'Resultado del Volumen del Cilindro',
                'altura': altura,
                'diametro': diametro,
                'radio': radio,
                'resultado_texto': resultado_texto,
            }
            return render(request, 'encuesta/resultado_cilindro.html', context)
        except ValueError as e:
            context = {
                'titulo': 'Error en el Cálculo',
                'altura': 0,
                'diametro': 0,
                'radio': 0,
                'resultado_texto': f'Error: {str(e)}. Por favor ingrese valores válidos y positivos.',
            }
            return render(request, 'encuesta/resultado_cilindro.html', context)
    else:
        return cilindro(request)
