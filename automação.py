# ferramentas
import pyautogui
import time
import pandas

# variáveis
link = 'https://dlp.hashtagtreinamentos.com/python/intensivao/login'
tabela = pandas.read_csv('Python powerup/produtos.csv')
# configurar pausa entre ações
pyautogui.PAUSE = 1

# abrir o navegador
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")
pyautogui.click(x=771, y=418)  # selecionar perfil do chrome
pyautogui.click(x=844, y=28)  # maximizar janela
time.sleep(2) # esperar o navegador abrir

# abrir o site
pyautogui.write(link) # digitar o link
pyautogui.press("enter") #entrar no site
time.sleep(3) # esperar o site carregar

# fazer login
pyautogui.click(x=461, y=409)  # clicar no campo de usuário
pyautogui.write("meu_usuario")  # digitar o usuário
pyautogui.press('tab')  # ir para o campo de senha
pyautogui.press('enter') # clicar no campo de senha
pyautogui.write('senha muito muito muito forte')  # digitar a senha
pyautogui.press('tab')  # ir para o botão de login
pyautogui.press('enter')  # pressionar enter para fazer login

time.sleep(3)  # esperar o carregamento da página

# cadastrar os produtos
for linha in tabela.index:
    pyautogui.click(x=483, y=296)  # clicar no campo do código do produto
    pyautogui.write(str(tabela.loc[linha, 'codigo'])) # pega o codigo da tabela e escreve no campo
    pyautogui.press('tab')  # vai para o proximo campo
    # agora repete para os outros campos
    pyautogui.write(str(tabela.loc[linha, 'marca']))
    pyautogui.press('tab')
    pyautogui.write(str(tabela.loc[linha, 'tipo']))
    pyautogui.press('tab')
    pyautogui.write(str(tabela.loc[linha, 'categoria']))
    pyautogui.press('tab')
    pyautogui.write(str(tabela.loc[linha, 'preco_unitario']))
    pyautogui.press('tab')
    pyautogui.write(str(tabela.loc[linha, 'custo']))
    pyautogui.press('tab')
    pyautogui.write(str(tabela.loc[linha, 'obs']))
    pyautogui.press('tab')
    pyautogui.press('enter') # cadastrar o produto
    pyautogui.scroll(5000) # rolar a tela para cima
    time.sleep(1)
    if not pandas.isna(tabela.loc[linha, 'obs']):
        pyautogui.write(str(tabela.loc[linha, 'obs']))