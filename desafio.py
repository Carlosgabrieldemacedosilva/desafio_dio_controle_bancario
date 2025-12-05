menu = """

[d] Depositar
[s] Sacar
[e] Extrato
[nc] Nova Conta
[lc] lista Conta
[nu] Novo usuario
[q] Sair

=> """



def Depositar(valor,saldo,extrato):
    if valor > 0:
        saldo += valor
        extrato += f"Depósito: R$ {valor:.2f}\n"
    else:
        print("Operação falhou! O valor informado é inválido.") 

    return saldo, extrato

def Sacar(*,saldo,valor,extrato,limite,numero_saques,limite_saques):
    excedeu_saldo = valor > saldo

    excedeu_limite = valor > limite

    excedeu_saques = numero_saques >= limite_saques

    if excedeu_saldo:
        print("Operação falhou! Você não tem saldo suficiente.")

    elif excedeu_limite:
        print("Operação falhou! O valor do saque excede o limite.")

    elif excedeu_saques:
        print("Operação falhou! Número máximo de saques excedido.")

    elif valor > 0:
        saldo -= valor
        extrato += f"Saque: R$ {valor:.2f}\n"
        numero_saques += 1

    else:
        print("Operação falhou! O valor informado é inválido.")

    return saldo, extrato

def Extrato(saldo,extrato):
    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("==========================================")

def NovaConta(agencia,numero_conta,usuarios):
    cpf = str(input("Informe o cpf do usuario: "))
    usuario = filtrar_usuarios(cpf,usuarios)

    if usuario:
        print("Conta criada com sucesso")
        return {"agencia":agencia,"numero_conta":numero_conta, "usuario":usuario}
    
    print("Usuario não encontrado")

def ListaConta(contas):
    for conta in contas:
        print("Contas existentes: "+conta["usuario"]["nome"])


def filtrar_usuarios(cpf,usuarios):
    usuarios_filtrado = [user for user in usuarios if user["cpf"] == cpf]
    return usuarios_filtrado[0] if usuarios_filtrado else None

def NovoUsuario(usuarios):
    #pedir informacoes do usuario e adicioinar
    cpf = str(input("Informe o cpf do usuario: "))

    usuario = filtrar_usuarios(cpf,usuarios)

    
    if usuario:
        print("Já existe um usuario cadastrado com esse cpf")
        return
    
    nome = str(input("Nome do usuario: "))
    data_nascimento = str(input("Data de nascimento do usuario: "))
    endereco = str(input("Endereco do usuario: "))
    
    usuarios.append({"nome":nome, "data_nascimento":data_nascimento,"endereco":endereco,"cpf":cpf})

    return usuarios


def main():
    saldo = 0
    limite = 500
    extrato = ""
    numero_saques = 0
    LIMITE_SAQUES = 3
    usuarios = []
    contas = []
    AGENCIA = '0001'
    while True:
    
        opcao = input(menu)

        if opcao == "d":
            valor = float(input("Informe o valor do depósito: "))
            saldo,extrato = Depositar(valor,saldo,extrato)

        elif opcao == "s":
            valor = float(input("Informe o valor do saque: "))
            
            saldo, extrato = Sacar(saldo=saldo, 
                                valor=valor,
                                extrato=extrato,
                                numero_saques=numero_saques,
                                limite_saques=LIMITE_SAQUES)

        elif opcao == "e":
            Extrato(saldo,extrato)

        elif opcao == 'nc':
            numero_conta = len(contas)+1
            conta = NovaConta(AGENCIA,numero_conta,usuarios)
            if conta:
                contas.append(conta)

        elif opcao == 'lc':
            ListaConta(contas)
        
        elif opcao == 'nu':
            usuarios = NovoUsuario(usuarios)

        elif opcao == "q":
            break

        else:
            print("Operação inválida, por favor selecione novamente a operação desejada.")

main()