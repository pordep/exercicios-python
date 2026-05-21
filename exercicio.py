nome = "pedro rodrigues barbosa"
email = "pedroemail@gmail.com"

posicao = email.find("@")

servidor = email[posicao+1:]
print(f"O servidor é {servidor}.")

nome = nome.title()
pos = nome.find(" ")
primeiro_nome = nome[:pos]

mensagem = f"Usuário {primeiro_nome} foi cadastrado com sucesso ao email {email}."
print(mensagem)