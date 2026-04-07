def search(lista, item):
    tamanho = len(lista) # Obtém o tamanho da lista
    alto = tamanho - 1 # Índice do último elemento
    baixo = 0 # Índice do primeiro elemento
    while(baixo <= alto): # baixo <= alto para garantir que ainda há elementos para verificar
        meio = (alto + baixo) // 2 
        chute = lista[meio] # Chute é o elemento do meio
        if chute == item:
            return "deu certo"
        elif chute > item:
            alto = meio - 1
        else:
            baixo = meio + 1
    return "não deu certo"

lista = [1, 4, 20, 22, 54, 67, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120]

print(search(lista, 100))  # Output: 100
print(search(lista, 20))  # Output: 105
print(search(lista, 120))  # Output: 120