import subprocess
import win32print
import os

def obter_impressora_padrao():
    return win32print.GetDefaultPrinter()

def imprimir_arquivo(caminho_arquivo):
    try:
        # Pega o caminho do Sumatra uma única vez para ser mais rápido
        diretorio_atual = os.path.dirname(os.path.abspath(__file__))
        caminho_sumatra = os.path.join(diretorio_atual, "SumatraPDF.exe")

        comando = [
            caminho_sumatra,
            "-print-to-default", # Usa a padrão do sistema diretamente
            "-silent",
            "-exit-when-done",
            os.path.normpath(caminho_arquivo)
        ]

        # O 'creationflags' evita que uma janela de terminal pisque rapidamente
        subprocess.Popen(comando, creationflags=0x08000000) 
        return True
    except Exception as e:
        print(f"Erro: {e}")
        return False