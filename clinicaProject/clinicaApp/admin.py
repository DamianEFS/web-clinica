from django.contrib import admin

from clinicaApp.models import Persona, Agenda, Cita, Consulta, Especialista

admin.site.register(Persona)
admin.site.register(Agenda)
admin.site.register(Cita)
admin.site.register(Consulta)
admin.site.register(Especialista)