from jinja2.nodes import Break


def verificar_cpf(cpf):
    if not cpf.isdigit():
        return "Erro: O CPF deve conter apenas números."
    elif len(cpf) != 11:
        return "Erro: O CPF deve ter exatamente 11 dígitos."
    return "CPF Valido"


while True:
    cpf = str(input("Digite seu CPF: "))
    mensagem = verificar_cpf(cpf)
    print(mensagem)
    if mensagem == "CPF Valido":
        break