import socket
import re
import time

# [40/50] Validar: ((()))
# O servidor envia o 40º desafio: verificar se '((()))' está balanceado
# O script responde automaticamente 'true', já que está correto
# ✓ Correto! (40/50) - resposta validada como certa
# 🎯 Milestone: 40 acertos consecutivos! - marco de progresso especial

# [41/50] Validar: (())(())(())
# Desafio 41: vários agrupamentos de pares de parênteses, todos fechados corretamente
# Script responde 'true'
# ✓ Correto! (41/50)

# [42/50] Validar: (()(()))
# Desafio 42: apesar de mais complexo, o agrupamento está correto e balanceado
# Script responde 'true'
# ✓ Correto! (42/50)

# [43/50] Validar: (()()
# Desafio 43: parênteses abertos não foram todos fechados
# Script responde 'false'
# ✓ Correto! (43/50)

# [44/50] Validar: ))((
# Desafio 44: começa fechando sem antes abrir, impossível estar balanceado
# Script responde 'false'
# ✓ Correto! (44/50)

# [45/50] Validar: (
# Desafio 45: um único parêntese aberto, não possui fechamento
# Script responde 'false'
# ✓ Correto! (45/50)

# [46/50] Validar: (()
# Desafio 46: dois parênteses abertos, apenas um fechado, falta um fechamento
# Script responde 'false'
# ✓ Correto! (46/50)



def is_balanced_parentheses(s):
    count = 0
    for char in s:
        if char == '(':
            count += 1
        elif char == ')':
            count -= 1
            if count < 0:
                return False
    return count == 0

def main():
    HOST = '134.122.121.198'
    PORT = 6111

    while True:
        try:
            with socket.create_connection((HOST, PORT), timeout=10) as sock:
                print("Conectado ao servidor de validação!")

                fileobj = sock.makefile(mode="rw", encoding="utf-8", newline="\n")

                # Exibe todos os textos de abertura, aguardando o início verdadeiro dos desafios
                while True:
                    linha = fileobj.readline()
                    if not linha:
                        print("Conexão encerrada pelo servidor.")
                        return
                    linha = linha.strip()
                    print(linha)
                    if re.match(r"\[\d+/50\]\s*Validar:", linha):  # Exemplo: [1/50] Validar: ...
                        break

                # Processo de desafio real
                while True:
                    match = re.match(r"\[\d+/50\]\s*Validar:\s*(.*)", linha)
                    if match:
                        pergunta = match.group(1).strip()
                        resposta = "true" if is_balanced_parentheses(pergunta) else "false"
                        print(f"Respondendo automaticamente: {resposta}")
                        fileobj.write(resposta + "\n")
                        fileobj.flush()

                    # Recebe próximas mensagens até novo desafio ou encerramento
                    while True:
                        linha = fileobj.readline()
                        if not linha:
                            print("Conexão encerrada pelo servidor.")
                            return
                        linha = linha.strip()
                        print(linha)
                        if re.match(r"\[\d+/50\]\s*Validar:", linha):
                            break
                        # Verifique pela flag/palavras finais:
                        if any(p in linha.lower() for p in ['flag', '🏁', 'parabéns', 'sucesso']):
                            print(f"\n🏁 FINAL OU FLAG: {linha}")
                            return
        except socket.timeout:
            print('Reconectando após timeout...')
            time.sleep(2)
        except Exception as e:
            print(f'Ocorreu um erro: {e}, tentando novamente em 2 segundos...')
            time.sleep(2)

if __name__ == "__main__":
    main()