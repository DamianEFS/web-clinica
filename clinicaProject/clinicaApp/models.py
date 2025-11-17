from django.db import models

class Persona(models.Model):
    nombre = models.CharField(max_length=50)
    rut = models.CharField(max_length=20, unique=True)
    fecha_nacimiento = models.DateField()
    direccion = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre
    class Meta:
        db_table = 'persona'

class Especialista(models.Model):
    nombre = models.CharField(max_length=50)
    rut = models.CharField(max_length=20, unique=True)
    especialidad = models.CharField(max_length=50)
    telefono = models.CharField(max_length=20)
    horario_atencion = models.TimeField()
    horario_salida = models.TimeField()

    def __str__(self):
        return self.nombre
    class Meta:
        db_table = 'especialista'

class Agenda(models.Model):
    persona = models.ForeignKey(Persona, on_delete=models.CASCADE)
    especialista = models.ForeignKey(Especialista, on_delete=models.CASCADE, null=True, blank=True)
    fecha_hora_inicio = models.DateTimeField()
    fecha_hora_fin = models.DateTimeField()
    estado = models.BooleanField(default=True)

    def __str__(self):
        inicio = self.fecha_hora_inicio.strftime("%d-%m-%Y a las %H:%M")
        fin = self.fecha_hora_fin.strftime("%d-%m-%Y a las %H:%M")
        return f"{self.persona.nombre} - desde el {inicio} hasta el {fin}"
    @property
    def estado_display(self):
        return "Confirmado" if self.estado else "Cancelado"
    class Meta:
        db_table = 'agenda'

class Cita(models.Model):
    agenda = models.ForeignKey(Agenda, on_delete=models.CASCADE)
    estado = models.BooleanField(default=True)

    def __str__(self):
        fecha = self.agenda.fecha_hora_inicio.strftime("%d-%m-%Y, %H:%M")
        return f"Cita de {self.agenda.persona.nombre} el {fecha} con especialista {self.agenda.especialista.nombre}"
    @property
    def estado_display(self):
        return "Confirmado" if self.estado else "Cancelado"
    class Meta:
        db_table = 'cita'

class Consulta(models.Model):
    cita = models.ForeignKey(Cita, on_delete=models.CASCADE)
    diagnostico = models.TextField(max_length=200)
    tratamiento = models.TextField(max_length=200)
    fecha_consulta = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        fecha = self.fecha_consulta.strftime("%d-%m-%Y, %H:%M")
        return f"Consulta para {self.cita.agenda.persona.nombre} el {fecha} con especialista {self.cita.agenda.especialista.nombre}"
    class Meta:
        db_table = 'consulta'

