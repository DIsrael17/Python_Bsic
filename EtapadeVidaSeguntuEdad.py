edad= int(input('Ingrese su edad iniciando de 1 año, maximo 30:'))
valorMinimo = 0
valorMaximo = 10

etapav = edad >= valorMinimo and edad <= valorMaximo
if etapav:
    print('cuando estas en la edad te encuentras en LA INFANCIA ES INCREIBLE')
else:
    print(f'El valor esta etapa no es reconocida')
valorMinimo2 = 11
valorMaximo2 = 20
etapa2 = edad >= valorMinimo2 and edad <= valorMaximo2
if etapa2:
    print('cuando estas en la edad te encuentras en muchos cambios muchos estudios')
else:
    print(f'El valor está fuera de rango')
    valorMinimo3 = 21
    valorMaximo3 = 30
    etapa3 = edad >= valorMinimo3 and edad <= valorMaximo3
    if etapa3:
        print('cuando estas en la edad te encuentras en amor y comienza el trabajo')
    else:
        print(f'El valor está fuera de rango')
#
# edad = int(input('Proporciona tu edad: '))
# mensaje = None
# if 0 <= edad < 10:
#     mensaje = 'La infancia es increíble...'
# elif  10 <= edad < 20:
#     mensaje = 'Muchos cambios, mucho estudio...'
# elif  20 <= edad < 30:
#     mensaje = 'Amor y comienza el trabajo...'
# else:
#     mensaje = 'Etapa de vida NO reconocida'
# print(f'Tu edad es: {edad}, {mensaje}')