from django.contrib import admin
from django.urls import path
from clinicaApp.views import personas, crearPersona, editarPersona, eliminarPersona, agendas, crearAgenda, editarAgenda, eliminarAgenda, citas, crearCita, editarCita, eliminarCita, consultas, crearConsulta, editarConsulta, eliminarConsulta, especialistas, crearEspecialista, editarEspecialista, eliminarEspecialista

urlpatterns = [
    path('personas/', personas, name='personas'),
    path('crearpersonas/', crearPersona, name='crear_persona'),
    path('editarpersonas/<int:id>/', editarPersona, name='editar_persona'),
    path('eliminarpersona/<int:id>/', eliminarPersona),

    path('agendas/', agendas, name='agendas'),
    path('crearagenda/', crearAgenda, name='crear_agenda'),
    path('editaragenda/<int:id>/', editarAgenda, name='editar_agenda'),
    path('eliminaragenda/<int:id>/', eliminarAgenda),

    path('citas/', citas, name='citas'),
    path('crearcitas/', crearCita, name='crear_cita'),
    path('editarcitas/<int:id>/', editarCita, name='editar_cita'),
    path('eliminarcita/<int:id>/', eliminarCita),
    
    path('consultas/', consultas, name='consultas'),
    path('crearconsultas/', crearConsulta, name='crear_consulta'),
    path('editarconsultas/<int:id>/', editarConsulta, name='editar_consulta'),
    path('eliminarconsulta/<int:id>/', eliminarConsulta),

    path('especialistas/', especialistas, name='especialistas'),
    path('crearespecialista/', crearEspecialista, name='crear_especialista'),
    path('editarespecialista/<int:id>/', editarEspecialista, name='editar_especialista'),
    path('eliminarespecialista/<int:id>/', eliminarEspecialista)
]