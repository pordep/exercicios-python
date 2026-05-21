email = " EMAIL_FALSO@GMAIL.COM "
#print(email.lower()) formato o texto em minúsculas
#print(email.strip()) elimina espaços e quebras

email = email.lower().strip()

texto = f"O Email é: {email}."
print(texto)

tam_email = len(email)
print(f"O email tem {tam_email} caracteres.")

posicao = email.find("@") #encontrar posição.
print(f"O '@' está na posição {posicao}.")

servidor = email[posicao:] #extrair pedaço (início é inclusivo, fim é exclusivo).
print(f"O servidor é: {servidor}.")

novo_email = email.replace("gmail.com", "yahoo.com.br", 1) #por padrão, substitue todas as ocorrências.
print(f"O novo email é {novo_email}.")