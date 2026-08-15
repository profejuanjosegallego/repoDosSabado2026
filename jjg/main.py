#caso estudio 1

#Necesitamos implmentar un ciclo que permita el registro de 5 estudiantes
#cada estudiante debe suministrar su nombre, correo y contraseña

integrantes=[]
for _ in range(5): 
   integrante={
      "nombre":input("🧓 Digita tu nombre: "),
      "correo":input("✉️ Digita tu correo: "),
      "contraseña":input("🔒 Digita tu contraseña: ")
   }
   integrantes.append(integrante)
print(integrantes)
