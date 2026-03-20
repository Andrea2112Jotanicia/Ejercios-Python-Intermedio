'''Un gimnasio ofrece clases según la edad:
- Menor de 13 -> no puede ingresar
- De 13 a 17 -> clase juvenil
- De 18 a 59 -> clase general
- 60 o más -> clase senior

Pide la edad de una persona y muestra a que grupo pertenece.'''

# Practica: if, elif, else.

edad = int(input('¿Que edad posees? '))

if edad < 12:
    print(f'Tienes {edad} de edad, No puedes Ingresar.')

elif edad >= 13 or edad < 17:
    print(f'Tienes {edad} de edad, Estás en la Clase Juvenil')

elif edad >= 18 or edad < 59:
    print(f'Tienes {edad} de edad, Estás en la Clase General')

else:
    print(f'Tienes {edad} de edad, Estás en la Clase Senior')
