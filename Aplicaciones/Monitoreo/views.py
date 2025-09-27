from django.shortcuts import render, redirect, get_object_or_404
from .models import Especie, Arbol, Muestra, CalidadAire, Estudio
from django.contrib import messages
from django.db import transaction
from django.db.models import Count


# Create your views here.

#PRIMERA TABLA ESPECIE

def inicio(request):
    return render(request,'inicio.html')


def nuevaEspecie(request):
    return render(request, 'nuevaEspecie.html')

def listadoEspecie(request):
    especiesBdd = Especie.objects.all()
    return render(request, 'listadoespecie.html', {'especies': especiesBdd})

def guardarEspecie(request):
    nombre = request.POST['txt_nombre']
    sensibilidad = request.POST['txt_sensibilidad']

    nuevaEspecie = Especie.objects.create(
        nombre=nombre,
        sensibilidad_contaminacion=sensibilidad
    )

    messages.success(request, "Especie insertada correctamente")
    return redirect('/listadoEspecie')

def eliminarEspecie(request, id):
    especieEliminar = Especie.objects.get(id=id)
    especieEliminar.delete()
    messages.success(request, "Especie eliminada correctamente")
    return redirect('/listadoEspecie')

def editarEspecie(request, id):
    especieEditar = Especie.objects.get(id=id)
    return render(request, "editarEspecie.html", {'especie': especieEditar})

def procesarEdicionEspecie(request):
    especie = Especie.objects.get(id=request.POST['id'])
    nombre = request.POST['txt_nombre']
    sensibilidad = request.POST['txt_sensibilidad']

    especie.nombre = nombre
    especie.sensibilidad_contaminacion = sensibilidad
    especie.save()

    messages.success(request, "Especie editada exitosamente")
    return redirect('/listadoEspecie')

#SEGUNDA TABLA 

def nuevoArbol(request):
    especies = Especie.objects.all() 
    return render(request, 'nuevoArbol.html', {'especies': especies})

def listadoArbol(request):
    arboles = Arbol.objects.select_related('especie').all() 
    return render(request, 'listadoArbol.html', {'arboles': arboles})


def guardarArbol(request):
    if request.method == 'POST':
        try:
            especie = Especie.objects.get(id=request.POST['select_especie'])
        except Especie.DoesNotExist:
            messages.error(request, "La especie seleccionada no existe.")
            return redirect('/nuevoArbol/')

        ubicacion_gps = request.POST['txt_ubicacion']

        Arbol.objects.create(
            especie=especie,
            ubicacion_gps=ubicacion_gps
        )

        messages.success(request, "Árbol guardado correctamente.")
        return redirect('/listadoArbol/')



# Eliminar Árbol
def eliminarArbol(request, id):
    try:
        with transaction.atomic():
            arbolEliminar = Arbol.objects.get(id=id)
            especie_id = arbolEliminar.especie.id  

            arbolEliminar.delete()

            if not Arbol.objects.filter(especie_id=especie_id).exists():
                Especie.objects.filter(id=especie_id).delete()

            messages.success(request, "Árbol y elementos relacionados eliminados.")
    except Arbol.DoesNotExist:
        messages.error(request, "El árbol no existe.")
    except Exception as e:
        messages.error(request, f"Error al eliminar: {e}")

    return redirect('/listadoArbol/')


def editarArbol(request, id):
    arbol = get_object_or_404(Arbol, id=id)  
    especies = Especie.objects.all() 

    return render(request, "editarArbol.html", {
        'arbol': arbol,
        'especies': especies
    })


def procesarEdicionArbol(request):
    if request.method == 'POST':
        try:
            arbol = Arbol.objects.get(id=request.POST['id'])

            arbol.especie = Especie.objects.get(id=request.POST['select_especie'])
            arbol.ubicacion_gps = request.POST['txt_ubicacion_gps']

            arbol.save()

            messages.success(request, "Árbol actualizado correctamente.")
        except Arbol.DoesNotExist:
            messages.error(request, "El árbol no existe.")
        except Especie.DoesNotExist:
            messages.error(request, "La especie seleccionada no existe.")
        except Exception as e:
            messages.error(request, f"Error al actualizar el árbol: {e}")

    return redirect('/listadoArbol/')


#TERCERA TABLA

def nuevaMuestra(request):
    arboles = Arbol.objects.all()  
    return render(request, 'nuevaMuestra.html', {'arboles': arboles})

def listadoMuestra(request):
    muestras = Muestra.objects.select_related('arbol').all()  
    return render(request, 'listadoMuestra.html', {'muestras': muestras})


def guardarMuestra(request):
    if request.method == 'POST':
        try:
            arbol = Arbol.objects.get(id=request.POST['select_arbol'])
        except Arbol.DoesNotExist:
            messages.error(request, "El árbol seleccionado no existe.")
            return redirect('/nuevaMuestra/')

        liquen_id = request.POST['txt_liquen_id']
        cobertura = request.POST['txt_cobertura']

        Muestra.objects.create(
            arbol=arbol,
            liquen_id=liquen_id,
            cobertura=cobertura
        )

        messages.success(request, "Muestra guardada correctamente.")
        return redirect('/listadoMuestra/')


def eliminarMuestra(request, id):
    try:
        with transaction.atomic():
            muestraEliminar = Muestra.objects.get(id=id)
            arbol_id = muestraEliminar.arbol.id 

            muestraEliminar.delete()

            if not Muestra.objects.filter(arbol_id=arbol_id).exists():
                Arbol.objects.filter(id=arbol_id).delete()

            messages.success(request, "Muestra y elementos relacionados eliminados.")
    except Muestra.DoesNotExist:
        messages.error(request, "La muestra no existe.")
    except Exception as e:
        messages.error(request, f"Error al eliminar: {e}")

    return redirect('/listadoMuestra/')


def editarMuestra(request, id):
    muestra = get_object_or_404(Muestra, id=id)
    arboles = Arbol.objects.all()

    return render(request, "editarMuestra.html", {
        'muestra': muestra,
        'arboles': arboles
    })



def procesarEdicionMuestra(request):
    if request.method == 'POST':
        try:
            muestra = Muestra.objects.get(id=request.POST['id'])

            muestra.arbol = Arbol.objects.get(id=request.POST['select_arbol'])
            muestra.liquen_id = int(request.POST['txt_liquen_id'])
            muestra.cobertura = float(request.POST['txt_cobertura'])

            muestra.save()

            messages.success(request, "Muestra actualizada correctamente.")
        except Muestra.DoesNotExist:
            messages.error(request, "La muestra no existe.")
        except Arbol.DoesNotExist:
            messages.error(request, "El árbol seleccionado no existe.")
        except Exception as e:
            messages.error(request, f"Error al actualizar la muestra: {e}")

    return redirect('/listadoMuestra/')



def nuevoCalidad(request):
    muestras = Muestra.objects.all()  
    return render(request, 'nuevaCalidad.html', {'muestras': muestras})


def listadoCalidad(request):
    calidades = CalidadAire.objects.select_related('muestra').all() 
    return render(request, 'listadoCalidad.html', {'calidades': calidades})


def guardarCalidad(request):
    if request.method == 'POST':
        try:
            muestra = Muestra.objects.get(id=request.POST['select_muestra'])
        except Muestra.DoesNotExist:
            messages.error(request, "La muestra seleccionada no existe.")
            return redirect('/nuevaCalidad/')

        nivel_polucion = request.POST['txt_nivel_polucion']

        CalidadAire.objects.create(
            muestra=muestra,
            nivel_polucion=nivel_polucion
        )

        messages.success(request, "Calidad de aire guardada correctamente.")
        return redirect('/listadoCalidad/')
    

def eliminarCalidad(request, id):
    try:
        with transaction.atomic():
            calidadEliminar = CalidadAire.objects.get(id=id)
            muestra_id = calidadEliminar.muestra.id  

            calidadEliminar.delete()

            if not CalidadAire.objects.filter(muestra_id=muestra_id).exists():
                Muestra.objects.filter(id=muestra_id).delete()

            messages.success(request, "Calidad de aire y elementos relacionados eliminados.")
    except CalidadAire.DoesNotExist:
        messages.error(request, "La calidad de aire no existe.")
    except Exception as e:
        messages.error(request, f"Error al eliminar: {e}")

    return redirect('/listadoCalidad/')

def editarCalidad(request, id):
    calidad = get_object_or_404(CalidadAire, id=id) 
    muestras = Muestra.objects.all() 

    return render(request, "editarCalidad.html", {
        'calidad': calidad,
        'muestras': muestras
    })


def procesarEdicionCalidad(request):
    if request.method == 'POST':
        try:
            calidad = CalidadAire.objects.get(id=request.POST['id'])

            calidad.muestra = Muestra.objects.get(id=request.POST['select_muestra'])
            calidad.nivel_polucion = request.POST['txt_nivel_polucion']

            calidad.save()

            messages.success(request, "Calidad de aire actualizada correctamente.")
        except CalidadAire.DoesNotExist:
            messages.error(request, "La calidad de aire no existe.")
        except Muestra.DoesNotExist:
            messages.error(request, "La muestra seleccionada no existe.")
        except Exception as e:
            messages.error(request, f"Error al actualizar la calidad de aire: {e}")

    return redirect('/listadoCalidad/')


def nuevoEstudio(request):
    return render(request, 'nuevoEstudio.html')

def listadoEstudio(request):
    estudios = Estudio.objects.all() 
    return render(request, 'listadoEstudio.html', {'estudios': estudios})



def guardarEstudio(request):
    zona_urbana = request.POST['txt_zona_urbana']
    fecha = request.POST['txt_fecha']
    tendencia = request.POST['txt_tendencia']

    nuevoEstudio = Estudio.objects.create(
        zona_urbana=zona_urbana,
        fecha=fecha,
        tendencia=tendencia
    )

    messages.success(request, "Estudio Insertado")
    return redirect('/listadoEstudio')


def eliminarEstudio(request, id):
    estudioEliminar = Estudio.objects.get(id=id)
    estudioEliminar.delete()
    messages.success(request, "Estudio Eliminado")
    return redirect('/listadoEstudio')

def editarEstudio(request, id):
    estudioEditar = Estudio.objects.get(id=id)
    return render(request, "editarEstudio.html", {'estudio': estudioEditar})


def procesarEdicionEstudio(request):
    estudio = Estudio.objects.get(id=request.POST['id'])
    zona_urbana = request.POST['txt_zona_urbana']
    fecha = request.POST['txt_fecha']
    tendencia = request.POST['txt_tendencia']

    estudio.zona_urbana = zona_urbana
    estudio.fecha = fecha
    estudio.tendencia = tendencia
    estudio.save()

    messages.success(request, "Estudio Editado Exitosamente")
    return redirect('/listadoEstudio')



#PARA LOS GRAFICOS 
def nuevoGrafico(request):
    labels = ['Alta', 'Media', 'Baja']

    alta_count = Especie.objects.filter(sensibilidad_contaminacion='Alta').count()
    media_count = Especie.objects.filter(sensibilidad_contaminacion='Media').count()
    baja_count = Especie.objects.filter(sensibilidad_contaminacion='Baja').count()
    data = [alta_count, media_count, baja_count]


    sensibilidad_labels = []
    sensibilidad_data = []
    sensibilidad_consultas = Especie.objects.values('sensibilidad_contaminacion').annotate(total=Count('id')).order_by('-total')
    for especie in sensibilidad_consultas:
        sensibilidad_labels.append(especie['sensibilidad_contaminacion']) 
        sensibilidad_data.append(especie['total'])                       


    especie_labels = []
    especie_data = []
    especie_consultas = Arbol.objects.values('especie__nombre').annotate(total=Count('id')).order_by('-total')[:5]
    for arbol in especie_consultas:
        especie_labels.append(arbol['especie__nombre'])  
        especie_data.append(arbol['total']) 

    ubicacion_labels = []
    ubicacion_data = []
    ubicacion_consultas = Arbol.objects.values('ubicacion_gps').annotate(total=Count('id')).order_by('-total')[:5]
    for arbol in ubicacion_consultas:
        ubicacion_labels.append(arbol['ubicacion_gps']) 
        ubicacion_data.append(arbol['total'])  


    muestra_labels = []
    muestra_data = []
    muestra_consultas = Muestra.objects.order_by('-liquen_id')[:5]
    for muestra in muestra_consultas:
        muestra_labels.append(str(muestra.cobertura)) 
        muestra_data.append(muestra.liquen_id)
    

    
    cobertura_labels = []
    cobertura_data = []

    cobertura_consultas = Muestra.objects.values('cobertura').annotate(total=Count('id')).order_by('-total')[:5]
    for muestra in cobertura_consultas:
        cobertura_labels.append(str(muestra['cobertura']))  
        cobertura_data.append(muestra['total'])              


    calidad_labels = []
    calidad_data = []
    calidad_consultas = CalidadAire.objects.values('nivel_polucion').annotate(total=Count('id')).order_by('-total')
    for calidad in calidad_consultas:
        calidad_labels.append(calidad['nivel_polucion'])
        calidad_data.append(calidad['total'])


    muestra_labels = []
    muestra_data = []

    calidad_consultas = CalidadAire.objects.values('muestra__id', 'nivel_polucion').annotate(total=Count('id')).order_by('-total')[:5]

    for calidad in calidad_consultas:
        muestra_labels.append(f"Muestra {calidad['muestra__id']}")
        muestra_data.append(calidad['total'])

    
   
    tendencia_labels = []
    tendencia_data = []
    tendencia_consultas = Estudio.objects.values('tendencia').annotate(total=Count('id')).order_by('-total')
    for tendencia in tendencia_consultas:
        tendencia_labels.append(tendencia['tendencia'])  
        tendencia_data.append(tendencia['total'])       
    

    zona_labels = []
    zona_data = []

    # Consultar la cantidad de estudios agrupados por zona urbana
    zona_consultas = Estudio.objects.values('zona_urbana').annotate(total=Count('id')).order_by('-total')[:5]
    for zona in zona_consultas:
        zona_labels.append(zona['zona_urbana'])  # Nombres de las zonas urbanas
        zona_data.append(zona['total'])          # Cantidad de estudios en cada zona


 

    return render(request, 'grafico.html', { 'labels': labels, 'data': data, 'sensibilidad_labels': sensibilidad_labels, 'sensibilidad_data': sensibilidad_data, 
    'especie_labels': especie_labels, 'especie_data': especie_data, 'ubicacion_labels': ubicacion_labels, 'ubicacion_data': ubicacion_data, 
    'muestra_labels': muestra_labels, 'muestra_data': muestra_data, 'cobertura_labels': cobertura_labels, 'cobertura_data': cobertura_data,  
    'calidad_labels': calidad_labels, 'calidad_data': calidad_data, 'muestra_labels': muestra_labels,'muestra_data': muestra_data, 
    'tendencia_labels': tendencia_labels,'tendencia_data': tendencia_data, 'zona_labels': zona_labels, 'zona_data': zona_data, 


    })  





























#def graficoTorta(request):
    #labels = ['Alta', 'Media', 'Baja']
    #data = []

    #alta_count = Especie.objects.filter(sensibilidad_contaminacion='Alta').count()
    #media_count = Especie.objects.filter(sensibilidad_contaminacion='Media').count()
    #baja_count = Especie.objects.filter(sensibilidad_contaminacion='Baja').count()

    #data = [alta_count, media_count, baja_count]

    #return render(request, 'grafico.html', {
     #   'labels': labels,
     #   'data': data
    #})






