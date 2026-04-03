# Sistema de Cadastro de Pessoas
# Utiliza: funções, listas, estruturas condicionais e laços de repetição

# Lista para armazenar os cadastros
cadastros = []

def exibir_menu():
    """Exibe o menu principal do sistema"""
    print("\n" + "="*50)
    print("         SISTEMA DE CADASTRO DE PESSOAS")
    print("="*50)
    print("1. Adicionar novo cadastro")
    print("2. Listar todos os cadastros")
    print("3. Buscar cadastro por nome")
    print("4. Atualizar cadastro")
    print("5. Deletar cadastro")
    print("6. Estatísticas")
    print("7. Sair")
    print("="*50)

def adicionar_cadastro():
    """Adiciona um novo cadastro à lista"""
    print("\n--- Adicionar Novo Cadastro ---")
    
    nome = input("Digite o nome completo: ").strip()
    
    # Validar se o nome está vazio
    if not nome:
        print("❌ Erro: Nome não pode estar vazio!")
        return
    1
    # Verificar se nome já existe
    if any(cadastro['nome'].lower() == nome.lower() for cadastro in cadastros):
        print("❌ Erro: Este nome já existe no cadastro!")
        return
    
    try:
        idade = int(input("Digite a idade: "))
        if idade < 0 or idade > 150:
            print("❌ Erro: Idade deve estar entre 0 e 150!")
            return
    except ValueError:
        print("❌ Erro: Idade deve ser um número inteiro!")
        return
    
    email = input("Digite o email: ").strip()
    telefone = input("Digite o telefone: ").strip()
    
    # Criar dicionário com os dados
    novo_cadastro = {
        'nome': nome,
        'idade': idade,
        'email': email,
        'telefone': telefone
    }
    
    cadastros.append(novo_cadastro)
    print("✅ Cadastro adicionado com sucesso!")

def listar_cadastros():
    """Lista todos os cadastros registrados"""
    print("\n--- Lista de Cadastros ---")
    
    if not cadastros:
        print("📋 Nenhum cadastro registrado.")
        return
    
    print(f"\nTotal de cadastros: {len(cadastros)}\n")
    
    for indice, cadastro in enumerate(cadastros, 1):
        print(f"{indice}. Nome: {cadastro['nome']}")
        print(f"   Idade: {cadastro['idade']} anos")
        print(f"   Email: {cadastro['email']}")
        print(f"   Telefone: {cadastro['telefone']}")
        print("-" * 40)

def buscar_cadastro():
    """Busca um cadastro pelo nome"""
    print("\n--- Buscar Cadastro ---")
    
    if not cadastros:
        print("📋 Nenhum cadastro registrado.")
        return
    
    nome_busca = input("Digite o nome a buscar: ").strip().lower()
    encontrados = [c for c in cadastros if nome_busca in c['nome'].lower()]
    
    if not encontrados:
        print(f"❌ Nenhum cadastro encontrado com '{nome_busca}'")
        return
    
    print(f"\n✅ {len(encontrados)} cadastro(s) encontrado(s):\n")
    for cadastro in encontrados:
        print(f"Nome: {cadastro['nome']}")
        print(f"Idade: {cadastro['idade']} anos")
        print(f"Email: {cadastro['email']}")
        print(f"Telefone: {cadastro['telefone']}")
        print("-" * 40)

def atualizar_cadastro():
    """Atualiza os dados de um cadastro existente"""
    print("\n--- Atualizar Cadastro ---")
    
    if not cadastros:
        print("📋 Nenhum cadastro registrado.")
        return
    
    listar_cadastros()
    
    try:
        indice = int(input("\nDigite o número do cadastro a atualizar: ")) - 1
        
        if indice < 0 or indice >= len(cadastros):
            print("❌ Erro: Número de cadastro inválido!")
            return
        
        cadastro = cadastros[indice]
        print(f"\n📝 Atualizando cadastro de {cadastro['nome']}")
        
        print("\nO que deseja atualizar?")
        print("1. Nome")
        print("2. Idade")
        print("3. Email")
        print("4. Telefone")
        
        opcao = input("Escolha uma opção: ").strip()
        
        if opcao == "1":
            novo_nome = input("Digite o novo nome: ").strip()
            if novo_nome:
                cadastro['nome'] = novo_nome
                print("✅ Nome atualizado!")
        elif opcao == "2":
            try:
                nova_idade = int(input("Digite a nova idade: "))
                if 0 <= nova_idade <= 150:
                    cadastro['idade'] = nova_idade
                    print("✅ Idade atualizada!")
                else:
                    print("❌ Idade inválida!")
            except ValueError:
                print("❌ Erro: Digite um número!")
        elif opcao == "3":
            novo_email = input("Digite o novo email: ").strip()
            if novo_email:
                cadastro['email'] = novo_email
                print("✅ Email atualizado!")
        elif opcao == "4":
            novo_telefone = input("Digite o novo telefone: ").strip()
            if novo_telefone:
                cadastro['telefone'] = novo_telefone
                print("✅ Telefone atualizado!")
        else:
            print("❌ Opção inválida!")
    
    except ValueError:
        print("❌ Erro: Digite um número válido!")

def deletar_cadastro():
    """Deleta um cadastro da lista"""
    print("\n--- Deletar Cadastro ---")
    
    if not cadastros:
        print("📋 Nenhum cadastro registrado.")
        return
    
    listar_cadastros()
    
    try:
        indice = int(input("\nDigite o número do cadastro a deletar: ")) - 1
        
        if indice < 0 or indice >= len(cadastros):
            print("❌ Erro: Número de cadastro inválido!")
            return
        
        nome_removido = cadastros[indice]['nome']
        confirmacao = input(f"Tem certeza que deseja deletar '{nome_removido}'? (s/n): ").strip().lower()
        
        if confirmacao == 's':
            cadastros.pop(indice)
            print(f"✅ Cadastro de {nome_removido} deletado com sucesso!")
        else:
            print("❌ Operação cancelada.")
    
    except ValueError:
        print("❌ Erro: Digite um número válido!")

def exibir_estatisticas():
    """Exibe estatísticas dos cadastros"""
    print("\n--- Estatísticas ---")
    
    if not cadastros:
        print("📋 Nenhum cadastro registrado.")
        return
    
    total = len(cadastros)
    idades = [c['idade'] for c in cadastros]
    
    idade_media = sum(idades) / total
    idade_minima = min(idades)
    idade_maxima = max(idades)
    
    print(f"Total de cadastros: {total}")
    print(f"Idade média: {idade_media:.1f} anos")
    print(f"Idade mínima: {idade_minima} anos")
    print(f"Idade máxima: {idade_maxima} anos")
    
    # Contar cadastros por faixa etária
    criancas = sum(1 for i in idades if i < 12)
    adolescentes = sum(1 for i in idades if 12 <= i < 18)
    adultos = sum(1 for i in idades if 18 <= i < 60)
    idosos = sum(1 for i in idades if i >= 60)
    
    print("\nPor faixa etária:")
    print(f"  Crianças (< 12 anos): {criancas}")
    print(f"  Adolescentes (12-17 anos): {adolescentes}")
    print(f"  Adultos (18-59 anos): {adultos}")
    print(f"  Idosos (60+ anos): {idosos}")

def main():
    """Função principal - controla o fluxo do programa"""
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção (1-7): ").strip()
        
        if opcao == "1":
            adicionar_cadastro()
        elif opcao == "2":
            listar_cadastros()
        elif opcao == "3":
            buscar_cadastro()
        elif opcao == "4":
            atualizar_cadastro()
        elif opcao == "5":
            deletar_cadastro()
        elif opcao == "6":
            exibir_estatisticas()
        elif opcao == "7":
            print("\n👋 Até logo! Programa encerrado.")
            break
        else:
            print("❌ Opção inválida! Tente novamente.")

# Executar o programa
if __name__ == "__main__":
    main()