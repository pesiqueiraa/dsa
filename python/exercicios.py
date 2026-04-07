# ========== Exercicios de nivel 1 em Python ==========

# Escreva uma função soma_ate_n(n) 
# que recebe um número n e retorna a soma de todos os números de 1 até n.

def soma_ate_n(n):
    if n == 1:
        return 1
    return n + soma_ate_n(n - 1)

# print(soma_ate_n(3))


# ========================================
## Escreva uma função maior_numero(lista) que recebe uma lista de 
# números e retorna o maior deles. Não use a função max() do Python.

def maior_numero(lista):
    maior = 0
    for i in lista:
        if maior < i: 
            maior = i
            
    return maior

# print(maior_numero([1,4,2,6,774,3,11,88,6605,3334]))


# ========================================
#Escreva uma função contar_vogais(texto) que recebe 
# uma string e retorna quantas vogais existem nela.

def contar_vogais(texto):

    vogais = ["a", "e", "i", "o", "u",]
    count = 0
    
    for i in texto:
        if i in vogais:
            count +=1
    return count
        
# print(contar_vogais("pedro"))

# ========================================
# Escreva uma função inverter_lista(lista) que retorna 
# a lista na ordem inversa. Não use .reverse() ou slicing [::-1].

def inverter_lista(lista):
    return lista[::-1]
    
# print(inverter_lista([1,4,2,6,774,3,11,88,6605,3334]))

# ========================================
# Escreva uma função recursiva fatorial(n) que calcula o fatorial de n.
# Lembre-se: fatorial(0) = 1.

def fatorial(n):
    if n == 0:
        return 1
    return n * fatorial(n-1)
# print(fatorial(4))

# ========================================
# Escreva uma função eh_palindromo(palavra) que retorna True se a 
# palavra é um palíndromo (lida igual de frente e de trás), False caso contrário.

def eh_palindromo(palavra):
    if palavra == palavra[::-1]:
        return True
    else:
        return False
    
# print(eh_palindromo("arara"))


