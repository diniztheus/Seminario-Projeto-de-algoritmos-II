def forca_bruta(texto, padrao):
    """
    Algoritmo de Força Bruta para casamento de cadeias.
    Retorna uma lista com os índices onde o padrão foi encontrado no texto.
    """
    n = len(texto)
    m = len(padrao)
    ocorrencias = []

    if m > n or m == 0:
        return ocorrencias

    for i in range(n - m + 1):
        j = 0
        while j < m and texto[i + j] == padrao[j]:
            j += 1
        
        if j == m:
            ocorrencias.append(i)
            
    return ocorrencias

def gerar_lorem_ipsum(tamanho):
    """Gera um texto Lorem Ipsum aproximado com o tamanho requisitado."""
    base = "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum. "
    texto = (base * (tamanho // len(base) + 1))[:tamanho]
    return texto

def main():
    tamanhos_permitidos = [500, 1000, 1500, 2000, 3000]
    
    print("--- Trabalho: Casamento de Cadeias (Força Bruta) ---")
    print("Tamanhos de texto disponíveis:", tamanhos_permitidos)
    
    try:
        escolha = int(input("Escolha o tamanho do texto desejado: "))
        if escolha not in tamanhos_permitidos:
            print("Tamanho inválido. Escolha uma das opções: 500, 1000, 1500, 2000, 3000.")
            return
            
        texto = gerar_lorem_ipsum(escolha)
        
        print(f"\n--- Texto gerado ({len(texto)} caracteres) ---")
        print(texto)
        print("-" * 50)
        
        padrao = input("\nDigite o padrão que deseja buscar no texto: ")
        
        resultados = forca_bruta(texto, padrao)
        
        if resultados:
            print(f"\nO padrão '{padrao}' foi encontrado {len(resultados)} vez(es).")
            print(f"Índices das ocorrências: {resultados}")
        else:
            print(f"\nO padrão '{padrao}' não foi encontrado no texto.")
            
    except ValueError:
        print("Por favor, digite um número válido.")

if __name__ == "__main__":
    main()