#caso de estudio 1 

#nesecitamos implementar un ciclo que permita el registro de 5 estudiante, 
# cada estudiante debe de suministrar su nombre, correo y contraseña

integrantes=[]
for _ in range(5):

    integrante={
        "nombre":input("digita tu nombre: "),
        "correo":input("digita tu correo: "),
        "contraseña":input("digita tu contraseña: ")
    }

    integrantes.append(integrante)  
print(integrantes)      

