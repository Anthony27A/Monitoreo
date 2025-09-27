# URLs específicas de la Aplicación "Control de Calidad de Aire"
from django.urls import path
from . import views

urlpatterns = [
    # Especie
    path('', views.inicio),
    path('nuevaEspecie/', views.nuevaEspecie),
    path('listadoEspecie/', views.listadoEspecie),
    path('guardarEspecie/', views.guardarEspecie),
    path('eliminarEspecie/<int:id>/', views.eliminarEspecie),
    path('editarEspecie/<int:id>/', views.editarEspecie),
    path('procesarEdicionEspecie/', views.procesarEdicionEspecie),

    # Árbol
    path('nuevoArbol/', views.nuevoArbol),
    path('listadoArbol/', views.listadoArbol),
    path('guardarArbol/', views.guardarArbol),
    path('eliminarArbol/<int:id>/', views.eliminarArbol),
    path('editarArbol/<int:id>/', views.editarArbol),
    path('procesarEdicionArbol/', views.procesarEdicionArbol),

    # Muestra
    path('nuevaMuestra/', views.nuevaMuestra),
    path('listadoMuestra/', views.listadoMuestra),
    path('guardarMuestra/', views.guardarMuestra),
    path('eliminarMuestra/<int:id>/', views.eliminarMuestra),
    path('editarMuestra/<int:id>/', views.editarMuestra),
    path('procesarEdicionMuestra/', views.procesarEdicionMuestra),

    # Calidad de Aire
    path('nuevaCalidad/', views.nuevoCalidad),
    path('listadoCalidad/', views.listadoCalidad),
    path('guardarCalidad/', views.guardarCalidad),
    path('eliminarCalidad/<int:id>/', views.eliminarCalidad),
    path('editarCalidad/<int:id>/', views.editarCalidad),
    path('procesarEdicionCalidad/', views.procesarEdicionCalidad),

    # Estudio
    path('nuevoEstudio/', views.nuevoEstudio),
    path('listadoEstudio/', views.listadoEstudio),
    path('guardarEstudio/', views.guardarEstudio),
    path('eliminarEstudio/<int:id>/', views.eliminarEstudio),
    path('editarEstudio/<int:id>/', views.editarEstudio),
    path('procesarEdicionEstudio/', views.procesarEdicionEstudio),


    # Gráfico
    path('grafico/', views.nuevoGrafico),



]
