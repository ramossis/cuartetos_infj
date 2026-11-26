def infijo_a_posfijo(expresion):
    precedencia = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
    asociatividad_derecha = {'^'}
    
    pila = []
    salida = []
    
    tokens = expresion.replace(" ", "")
    
    for token in tokens:
    # Caso 1: El token es un operando (Letra o Número)
        if token.isalnum():
            salida.append(token)
    # Caso 2: Paréntesis de apertura
        elif token == '(':
            pila.append(token)
    # Caso 3: Paréntesis de cierre
        elif token == ')':
            while pila and pila[-1] != '(':
                salida.append(pila.pop())
                if pila and pila[-1] == '(':
                    pila.pop() # Eliminar el '(' residual
    # Caso 4: El token es un operador
                elif token in precedencia:
                    while (pila and pila[-1] != '(' and 
                           (precedencia[pila[-1]]> precedencia[token] or
                            (precedencia[pila[-1]]== precedencia[token not in asociatividad_derecha]))):
                        salida.append(token)
    
    while pila:
        salida.append(pila.pop())

    return salida 

# Adaptacion para cuartetos

def generar_cuartetos(tokens_postfijos):
    pila_opetandos=[]
    cuartetos=[]
    contador_temporales=1
    operadores = {'+','-','*','/','^'}
    
    for token in tokens_postfijos:
        if token.isalnum():
            pila_opetandos.append(token)
            
        elif token in operadores:
            arg2= pila_opetandos.pop()
            arg1 = pila_opetandos.pop()
            temporal= f"T{contador_temporales}"
            cuarteto= (token,arg1,arg2,temporal)
            cuartetos.append(cuarteto)
            pila_opetandos.append(temporal)
    
    return cuartetos

# Pruebas de ejecución
if __name__ == " main ": 
    ejemplo= "A + B * C ^ D - E"
    posfijo = infijo_a_posfijo(ejemplo)
    print(f"Infijo: {ejemplo}")
    print(f"Postfijo :{''.join(posfijo)}")
    
    # Generacion de Cuartettos
    
    lista_cuartetos=generar_cuartetos(posfijo)
    print ("======= TABLA DE CUARETOS ENMITIDOS======")
    print(f"{'N°':<5}|{'Operador'<10} |{'Arg'<10}|{'Arg 2'<10} | {'Resultado'<10}")
    print("-"*55)
    for i,(op,a1,a2,res) in enumerate(lista_cuartetos,1):
        print(f"{i:<5}|{op:<10}|{a1:<10}|{a2:<10}|{res:<10}")
print("================================================")