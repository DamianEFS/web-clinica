from django.contrib import messages
from django.shortcuts import render, redirect
from clinicaApp.forms import PersonaForm, AgendaForm, CitaForm, ConsultaForm, EspecialistaForm
from clinicaApp.models import Persona, Agenda, Cita, Consulta, Especialista
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.models import User, Group


@login_required(login_url='accounts/login')
def inicio(request):
    return render(request,'index.html')

#-------------------------------------------------------------------------------------------

@permission_required('clinicaApp.view_persona', login_url='/')
def personas(request):
    personas = Persona.objects.all()
    data = {
        'titulo': 'Listado de Pacientes',
        'personas': personas
    }
    return render(request, 'product/personas.html', data)

@permission_required('clinicaApp.add_persona', login_url='/')
def crearPersona(request):
    form = PersonaForm()
    data = {'titulo': 'Agregar Paciente', 'form': form, 'ruta' : '/product/personas/'}
    if request.method == 'POST':
        form = PersonaForm(request.POST)
        if form.is_valid():
            paciente = form.save(commit=False)
            
            username = f'{paciente.nombre}'
            password = paciente.rut
            
            user = User.objects.create_user(
                username=username,
                password=password,
            )
            
            paciente.user = user
            paciente.save()
            
            grupo = Group.objects.get(name='Pacientes')
            user.groups.add(grupo)
            form.save()
            messages.success(request, "Paciente agregado correctamente")
    return render(request, 'product/create.html', data)

@permission_required('clinicaApp.change_persona', login_url='/')
def editarPersona(request, id):
    persona = Persona.objects.get(pk=id)
    form = PersonaForm(instance=persona)
    data = {'titulo': 'Editar Paciente', 'form': form, 'ruta' : '/product/personas/'}
    if request.method == 'POST':
        form = PersonaForm(request.POST, instance=persona)
        if form.is_valid():
            form.save()
            messages.success(request, "Paciente editado correctamente")
    return render(request, 'product/create.html', data)

@permission_required('clinicaApp.delete_persona', login_url='/')
def eliminarPersona(request, id):
    persona = Persona.objects.get(pk=id)
    persona.delete()
    return redirect("/product/personas")

#-------------------------------------------------------------------------------------------

@permission_required('clinicaApp.view_agenda', login_url='/')
def agendas(request):
    agendas = Agenda.objects.all()
    data = {
        'titulo': 'Listado de Agendas',
        'agendas': agendas
    }
    return render(request, 'product/agendas.html', data)

@permission_required('clinicaApp.add_agenda', login_url='/')
def crearAgenda(request):
    form = AgendaForm()
    data = {'titulo': 'Crear Agenda', 'form': form, 'ruta' : '/product/agendas/'}
    if request.method == 'POST':
        form = AgendaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Agenda creada correctamente")
    return render(request, 'product/create.html', data)

@permission_required('clinicaApp.change_agenda', login_url='/')
def editarAgenda(request, id):
    agenda = Agenda.objects.get(pk=id)
    form = AgendaForm(instance=agenda)
    data = {'titulo': 'Editar Agenda', 'form': form, 'ruta' : '/product/agendas/'}
    if request.method == 'POST':
        form = AgendaForm(request.POST, instance=agenda)
        if form.is_valid():
            form.save()
            messages.success(request, "Agenda editada correctamente")
    return render(request, 'product/create.html', data)

@permission_required('clinicaApp.delete_agenda', login_url='/')
def eliminarAgenda(request, id):
    agenda = Agenda.objects.get(pk=id)
    agenda.delete()
    return redirect("/product/agendas")

#-------------------------------------------------------------------------------------------

@permission_required('clinicaApp.view_cita', login_url='/')
def citas(request):
    citas = Cita.objects.all()
    data = {
        'titulo': 'Listado de Citas',
        'citas': citas
    }
    return render(request, 'product/citas.html', data)

@permission_required('clinicaApp.add_cita', login_url='/')
def crearCita(request):
    form = CitaForm()
    data = {'titulo': 'Crear Cita', 'form': form, 'ruta' : '/product/citas/'}
    if request.method == 'POST':
        form = CitaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Cita creada correctamente")
    return render(request, 'product/create.html', data)

@permission_required('clinicaApp.change_cita', login_url='/')
def editarCita(request, id):
    cita = Cita.objects.get(pk=id)
    form = CitaForm(instance=cita)
    data = {'titulo': 'Editar Cita', 'form': form, 'ruta' : '/product/citas/'}
    if request.method == 'POST':
        form = CitaForm(request.POST, instance=cita)
        if form.is_valid():
            form.save()
            messages.success(request, "Cita editada correctamente")
    return render(request, 'product/create.html', data)

@permission_required('clinicaApp.delete_cita', login_url='/')
def eliminarCita(request, id):
    cita = Cita.objects.get(pk=id)
    cita.delete()
    return redirect("/product/citas")

#-------------------------------------------------------------------------------------------

@permission_required('clinicaApp.view_consulta', login_url='/')
def consultas(request):
    consultas = Consulta.objects.all()
    data = {
        'titulo': 'Listado de Consultas',
        'consultas': consultas
    }
    return render(request, 'product/consultas.html', data)

@permission_required('clinicaApp.add_consulta', login_url='/')
def crearConsulta(request):
    form = ConsultaForm()
    data = {'titulo': 'Crear Consulta', 'form': form, 'ruta' : '/product/consultas/'}
    if request.method == 'POST':
        form = ConsultaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Consulta creada correctamente")
    return render(request, 'product/create.html', data)

@permission_required('clinicaApp.change_consulta', login_url='/')
def editarConsulta(request, id):
    consulta = Consulta.objects.get(pk=id)
    form = ConsultaForm(instance=consulta)
    data = {'titulo': 'Editar Consulta', 'form': form, 'ruta' : '/product/consultas/'}
    if request.method == 'POST':
        form = ConsultaForm(request.POST, instance=consulta)
        if form.is_valid():
            form.save()
            messages.success(request, "Consulta editada correctamente")
    return render(request, 'product/create.html', data)

@permission_required('clinicaApp.delete_consulta', login_url='/')
def eliminarConsulta(request, id):
    consulta = Consulta.objects.get(pk=id)
    consulta.delete()
    return redirect("/product/consultas")

#-------------------------------------------------------------------------------------------

@permission_required('clinicaApp.view_especialista', login_url='/')
def especialistas(request):
    especialistas = Especialista.objects.all()
    data = {
        'titulo': 'Listado de Especialistas',
        'especialistas': especialistas
    }
    return render(request, 'product/especialistas.html', data)

@permission_required('clinicaApp.add_especialista', login_url='/')
def crearEspecialista(request):
    form = EspecialistaForm()
    data = {'titulo': 'Crear Especialista', 'form': form, 'ruta' : '/product/especialistas/'}
    if request.method == 'POST':
        form = EspecialistaForm(request.POST)
        if form.is_valid():
            medico = form.save(commit=False)
            
            username = f'{medico.nombre}'
            password = medico.rut
            
            user = User.objects.create_user(
                username=username,
                password=password,
            )
            
            medico.user = user
            medico.save()
            
            grupo = Group.objects.get(name='Medicos')
            user.groups.add(grupo)
            form.save()
            messages.success(request, "Especialista creado correctamente")
    return render(request, 'product/create.html', data)

@permission_required('clinicaApp.change_especialista', login_url='/')
def editarEspecialista(request, id):
    especialista = Especialista.objects.get(pk=id)
    form = EspecialistaForm(instance=especialista)
    data = {'titulo': 'Editar Especialista', 'form': form, 'ruta' : '/product/especialistas/'}
    if request.method == 'POST':
        form = EspecialistaForm(request.POST, instance=especialista)
        if form.is_valid():
            form.save()
            messages.success(request, "Especialista editado correctamente")
    return render(request, 'product/create.html', data)

@permission_required('clinicaApp.delete_especialista', login_url='/')
def eliminarEspecialista(request, id):
    especialista = Especialista.objects.get(pk=id)
    especialista.delete()
    return redirect("/product/especialistas")