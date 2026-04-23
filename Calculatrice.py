import customtkinter
from math import floor 

customtkinter.set_appearance_mode("dark")

MAX_CHIFFRES = 9
MAX_RESULT = 999999999
pile_ecran = []
nombre_courant = False
operation_courant = False
erreur = False
def touche_appuyer(touche):
    if touche in ['0','1','2','3','4','5','6','7','8','9','.','point']:
        traiter_touche_chiffre(touche)
    elif touche in ['plus', 'moins', 'multiplier', 'Diviser']:
        traiter_touche_operation(touche)
    elif touche == 'egale':
        traiter_touche_egale()
    elif touche == 'reset':
        traiter_touche_reset()

def get_nombre_as_text_from_pile():
    text = ''
    for num in pile_ecran:
        text += str(num)
    return text

def get_nombre_from_pile():
    text = get_nombre_as_text_from_pile()
    if '.' in pile_ecran:
        return float(text)
    else:
        return int(text)

def update_screen(value=False):
    if value:
        screen.configure(text=value[0:9])
    else:
        screen.configure(text='0')


def traiter_touche_chiffre(num):
    if num == 'point':
        num = '.'
    if len(pile_ecran)< MAX_CHIFFRES:
        if num == '.' and '.' in pile_ecran:
            return
        pile_ecran.append(num)
        update_screen(get_nombre_as_text_from_pile())


def traiter_touche_egale():
    traiter_operation_courant()

def traiter_touche_reset():
    pile_ecran.clear()
    global operation_courant, nombre_courant, erreur
    nombre_courant = False
    operation_courant = False
    erreur = False
    update_screen() 

def traiter_touche_operation(operation):
    global nombre_courant, operation_courant
    traiter_operation_courant()
    if not nombre_courant:
        nombre_courant = get_nombre_from_pile()
    operation_courant = operation
    pile_ecran.clear()


def traiter_operation_courant():
    global operation_courant
    if nombre_courant and operation_courant:
        execute_operation(operation_courant)
        operation_courant = False

def Affiche_resultat():
    flotante = nombre_courant -floor(nombre_courant)
    if erreur:
        update_screen('Erreur')
    else:
        if flotante > 0:
            update_screen(str(nombre_courant))
        else:
            update_screen(str(floor(nombre_courant)))

def execute_operation(operation):
    global nombre_courant, erreur
    if operation:
        nombre2 = get_nombre_from_pile()
        resultat = 0
        if operation == 'plus':
            resultat = nombre_courant + nombre2
        elif operation == 'moins':
            resultat = nombre_courant - nombre2
        elif operation == 'multiplier':
            resultat = nombre_courant * nombre2
        elif operation == 'Diviser':
            if nombre2 == 0:
                erreur = True
                Affiche_resultat()
                return 
            else:
                resultat = nombre_courant / nombre2
        if resultat > MAX_RESULT or resultat < -MAX_RESULT:
            erreur = True 
        if not erreur :
            nombre_courant = resultat
        pile_ecran.clear()
        Affiche_resultat()


app = customtkinter.CTk()
app.title("Calculatrice 1.0")
app.geometry("380x600")

screen_font = ('Courtier', 55, 'bold')
screen = customtkinter.CTkLabel(app, text= "0", font=screen_font)
screen.grid(row=0, column=0, sticky="E", padx=(10 , 10), pady=(20, 30), columnspan=4)

font_bouton = ('Ariel', 30, 'bold')
btn_0 = customtkinter.CTkButton(app, text="0", width=75 , height=75, font=font_bouton, command=lambda : touche_appuyer('0'))
btn_1 = customtkinter.CTkButton(app, text="1", width=75 , height=75, font=font_bouton, command=lambda : touche_appuyer('1'))
btn_2 = customtkinter.CTkButton(app, text="2", width=75 , height=75, font=font_bouton, command=lambda : touche_appuyer('2'))
btn_3 = customtkinter.CTkButton(app, text="3", width=75 , height=75, font=font_bouton, command=lambda : touche_appuyer('3'))
btn_4 = customtkinter.CTkButton(app, text="4", width=75 , height=75, font=font_bouton, command=lambda : touche_appuyer('4'))
btn_5 = customtkinter.CTkButton(app, text="5", width=75 , height=75, font=font_bouton, command=lambda : touche_appuyer('5'))
btn_6 = customtkinter.CTkButton(app, text="6", width=75 , height=75, font=font_bouton, command=lambda : touche_appuyer('6'))
btn_7 = customtkinter.CTkButton(app, text="7", width=75 , height=75, font=font_bouton, command=lambda : touche_appuyer('7'))
btn_8 = customtkinter.CTkButton(app, text="8", width=75 , height=75, font=font_bouton, command=lambda : touche_appuyer('8'))
btn_9 = customtkinter.CTkButton(app, text="9", width=75 , height=75, font=font_bouton, command=lambda : touche_appuyer('9'))
btn_plus = customtkinter.CTkButton(app, text="+", width=75 , height=180, font=font_bouton, command=lambda : touche_appuyer('plus'))
btn_moins = customtkinter.CTkButton(app, text="-", width=75 , height=75, font=font_bouton, command=lambda : touche_appuyer('moins'))
btn_multiplier = customtkinter.CTkButton(app, text="X", width=75 , height=75, font=font_bouton, command=lambda : touche_appuyer('multiplier'))
btn_Diviser = customtkinter.CTkButton(app, text="/", width=75 , height=75, font=font_bouton, command=lambda : touche_appuyer('Diviser'))
btn_point = customtkinter.CTkButton(app, text=".", width=75 , height=75, font=font_bouton, command=lambda : touche_appuyer('point'))
btn_egale = customtkinter.CTkButton(app, text="=", width=75 , height=75, font=font_bouton, command=lambda : touche_appuyer('egale'))
btn_reset = customtkinter.CTkButton(app, text="CE", width=75 , height=75, font=font_bouton, command=lambda : touche_appuyer('reset'))

btn_0.grid(row=5,column=0, padx=(10,10), pady=(10,10))
btn_1.grid(row=4,column=0, padx=(10,10), pady=(10,10))
btn_2.grid(row=4,column=1, padx=(10,10), pady=(10,10))
btn_3.grid(row=4,column=2, padx=(10,10), pady=(10,10))
btn_4.grid(row=3,column=0, padx=(10,10), pady=(10,10))
btn_5.grid(row=3,column=1, padx=(10,10), pady=(10,10))
btn_6.grid(row=3,column=2, padx=(10,10), pady=(10,10))
btn_7.grid(row=2,column=0, padx=(10,10), pady=(10,10))
btn_8.grid(row=2,column=1, padx=(10,10), pady=(10,10))
btn_9.grid(row=2,column=2, padx=(10,10), pady=(10,10))
btn_plus.grid(row=4,column=3, padx=(10,10), pady=(10,10), rowspan=2)
btn_moins.grid(row=3,column=3, padx=(10,10), pady=(10,10))
btn_multiplier.grid(row=2,column=3, padx=(10,10), pady=(10,10))
btn_Diviser.grid(row=1,column=3, padx=(10,10), pady=(10,10))
btn_point.grid(row=5,column=1, padx=(10,10), pady=(10,10))
btn_egale.grid(row=5,column=2, padx=(10,10), pady=(10,10))
btn_reset.grid(row=1,column=0, padx=(10,10), pady=(10,10))

app.mainloop()


