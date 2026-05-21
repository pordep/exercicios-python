nome_completo = input("Digite seu nome completo: ").upper()
email = input("Digite seu email para contato: ")
confirmação = "@" in email
print(f"Usuário {nome_completo} cadastrado ao email {email} com sucesso!")
print(confirmação)