import re

print("Bienvenido al sistema, ingrese su credenciales para continuar.")
nombre_usuario = input("Nombre de usuario: ")
contrasena = input("Contraseña: ")
correo = input("Correo electrónico: ")

validar_email = lambda email: re.match(r'^[^@]+@[^@]+\.(com|org|co|net|edu|gov|io|es)$', email.strip().lower()) is not None

if not validar_email(correo):
    print("❌ Correo electrónico inválido. Asegúrese de que contenga un dominio válido.")
else:
    print(f"✅ Bienvenido, {nombre_usuario}.")  