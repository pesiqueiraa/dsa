def busca_menor(arr):

    menor = arr[0]  # Assume que o primeiro elemento é o menor
    menor_index = 0  # Armazena o índice do menor elemento
    
    for i in range(len(arr)):
        # Se encontrar um elemento menor que o atual, atualiza
        if arr[i] < menor: 
            menor = arr[i]  # Atualiza o valor do menor
            menor_index = i  # Atualiza o índice do menor
            
    return menor_index  # Retorna a posição do menor elemento


def selection_sort(arr):
    """
    Funcionamento:
    1. Encontra o menor elemento
    2. Remove do array original
    3. Adiciona ao novo array ordenado
    4. Repete até que todos os elementos sejam ordenados
    """
    novoArr = []  # Array que armazenará os elementos ordenados
    
    # Repete o processo para cada elemento do array original
    for i in range(len(arr)):
        menor = busca_menor(arr)  # Encontra o índice do menor elemento
        novoArr.append(arr.pop(menor))  # Remove o menor de arr e adiciona a novoArr
    
    return novoArr  # Retorna o array completamente ordenado

print(selection_sort([5, 3, 2, 19, 10]))