Instalar dependencias:
pip install -r requirements.txt
Antes de ejecutar el microservicio, es necesario cargar los datos iniciales de clientes.

Configuración de variables de entorno



Este proyecto requiere un archivo .env para funcionar correctamente.



Por seguridad, el archivo .env no está incluido en el repositorio. En su lugar, se proporciona un archivo de ejemplo:



env.example

👉 Pasos para configurar:

Crear un archivo llamado .env en la raíz del proyecto.

Copiar el contenido del archivo envexample dentro del archivo .env.

Editar el archivo .env y colocar tus credenciales reales:

GROQ\_API\_KEY=tu\_api\_key\_real



⚠️ Importante: La aplicación no funcionará si no se crea correctamente el archivo .env.



Ejecutar:

python seed\_data.py

Este script se encarga de crear los clientes necesarios para el funcionamiento del sistema.
Una vez cargados los datos, iniciar la aplicación con:

python run.py

El servicio quedará disponible en: http://127.0.0.1:8000/procesar\_solicitud
Notas
Es obligatorio ejecutar seed\_data.py antes de iniciar el servicio pero solo una primera vez ya que la informacion queda en bd .
Asegúrese de tener todas las dependencias instaladas correctamente.
El proyecto está diseñado para ejecutarse en entorno local.



Casos de Prueba

Se diseñaron pruebas para validar el comportamiento funcional, la robustez y la correcta integración de la IA.

4.1 Pruebas Funcionales

Caso 1: Incidente crítico

Entrada:

{
"compania": "GASES DEL ORINOCO",
"solicitud\_id": "{{$guid}}",
"solicitud\_descripcion": “Hay una fuga de gas urgente”
}
Resultado esperado:
Tipo: Incidente técnico
Prioridad: Alta
Próximo paso: Gestión externa
Estado: Pendiente

Caso 2: Consulta
Entrada:
{
"compania": "GASES DEL ORINOCO",
"solicitud\_id": "{{$guid}}",
"solicitud\_descripcion": “Quiero saber el valor de mi factura”
}

Resultado esperado:
Tipo: Consulta
Prioridad: Baja
Próximo paso: Respuesta directa
Estado: Cerrado

Caso 3: Queja

Entrada:
{
"compania": "GASES DEL ORINOCO",
"solicitud\_id": "{{$guid}}",
"solicitud\_descripcion": “Estoy inconforme con el servicio”
}

Resultado esperado:
Tipo: Queja
Prioridad: Media

