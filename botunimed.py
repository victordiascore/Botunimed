from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import os
from datetime import datetime


DOWNLOAD_FOLDER = "C:\\Automacao\\unimed_downloads"
USERNAME = "HOGYN@TERRA.COM.BR"
PASSWORD = "ho142200g"


today = datetime.today()
filename = f"demonstrativo_{today.strftime('%m%d%Y')}.xlsx"
filepath = os.path.join(DOWNLOAD_FOLDER, filename)


if os.path.exists(filepath):
    print("Arquivo já foi baixado.")
    exit()


chrome_options = Options()
prefs = {
    "download.default_directory": DOWNLOAD_FOLDER,
    "download.prompt_for_download": False,
    "download.directory_upgrade": True,
    "safebrowsing.enabled": True
}
chrome_options.add_experimental_option("prefs", prefs)


from selenium import webdriver
from selenium.webdriver.common.by import By
import time

USERNAME = "HOGYN@TERRA.COM.BR"
PASSWORD = "ho142200g"

driver = webdriver.Chrome()
driver.get("https://www.unimedgoiania.coop.br/wps/portal/usuariosunimed") 

try:
   
    campo_usuario = driver.find_element(By.ID, "userID")
    campo_usuario.send_keys(USERNAME)

    
    campo_senha = driver.find_element(By.ID, "password")
    campo_senha.send_keys(PASSWORD)

   
    botao_entrar = driver.find_element(By.ID, "login.button.login")
    botao_entrar.click()
    print("Login realizado com sucesso!")
except Exception as e:
    print("Erro ao tentar realizar login:", e)
finally:
   
    time.sleep(5)
   

time.sleep(5)


driver.execute_script("window.scrollTo(0, 500);")
time.sleep(2)
driver.find_element(By.PARTIAL_LINK_TEXT, "Demonstrativo").click()



time.sleep(5)

linhas = driver.find_elements(By.XPATH, "//tbody/tr")

mais_recente = None
data_mais_nova = None
numero_demonstrativo = ""

for linha in linhas:
    colunas = linha.find_elements(By.TAG_NAME, "td")
    if len(colunas) >= 3:
        mes_ano_txt = colunas[0].text.strip()
        demonstrativo = colunas[2].text.strip()
        dt = None
        try:
            dt = datetime.strptime(mes_ano_txt, "%m/%Y")
        except Exception:
            try:
                dt = datetime.strptime(colunas[1].text.strip(), "%d/%m/%Y")
            except Exception:
                continue
        if data_mais_nova is None or dt > data_mais_nova:
            data_mais_nova = dt
            numero_demonstrativo = demonstrativo
            mais_recente = linha


arquivo_destino = os.path.join(DOWNLOAD_FOLDER, f"demonstrativo_{numero_demonstrativo}.xlsx")
if os.path.exists(arquivo_destino):
    print("Arquivo mais recente já foi baixado:", arquivo_destino)
    driver.quit()
    exit()



try:
    td_element = mais_recente.find_elements(By.TAG_NAME, "td")[4]
    span_element = td_element.find_element(By.TAG_NAME, "span")
    span_element.click()
    print("Download iniciado para demonstrativo:", numero_demonstrativo)
except Exception as e:
    print("Erro ao tentar clicar no botão XLSX:", e)


try:
    td_element = mais_recente.find_elements(By.TAG_NAME, "td")[4]
    span_element = td_element.find_element(By.TAG_NAME, "span")
    driver.execute_script("arguments[0].click();", span_element)
    print("Download iniciado para demonstrativo:", numero_demonstrativo)
except Exception as e:
    print("Erro ao tentar clicar no botão XLSX via JS:", e)    


# Aguarda o download e renomeia
time.sleep(10)
arquivos = os.listdir(DOWNLOAD_FOLDER)
baixado = max([os.path.join(DOWNLOAD_FOLDER, f) for f in arquivos], key=os.path.getctime)
os.rename(baixado, arquivo_destino)
print("Arquivo salvo como:", arquivo_destino)

driver.quit()