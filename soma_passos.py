# Lê o conteúdo do "arquivo"
file_content = input()

# Converte "\n" textual em quebra de linha real
file_content = file_content.replace("\\n", "\n")

# Inicializa total
total_steps = 0

# Percorre cada linha
for line in file_content.split("\n"):

    line = line.strip()

    # Ignora linhas vazias
    if not line:
        continue

    # Tenta converter para inteiro
    try:
        steps = int(line)

        # Soma apenas positivos
        if steps > 0:
            total_steps += steps

    # Ignora valores inválidos
    except ValueError:
        continue

# Resultado final
print(total_steps)