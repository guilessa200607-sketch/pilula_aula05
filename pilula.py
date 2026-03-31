def validarSenha(senha):
    if len(senha) < 8:
        return 'Senha inválida, muito curta'
    temNumero = False
    temMaiscula = False
    for c in senha:
        if c == ' ':
            return 'Senha iválida, não pode conter espaços.'
        if c >= '0' and c <= '9': 
            temNumero = True
        if c >= 'A' and c <= 'Z':
            temMaiscula = True
    if not temNumero:
        return 'Senha invalida, não tem numero'
    if not temNumero:
        return 'Senha invalida, não tem maiscula'
    return 'Senha invalida'
        
#main
senha = input('Digite sua senha: ')
print(validarSenha(senha))