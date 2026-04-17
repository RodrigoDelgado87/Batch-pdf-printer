🚀 Batch PDF Printer (Windows)
Um software de automação simples, pequeno e eficiente desenvolvido em Python para impressão de arquivos PDF em lote. Ideal para quem precisa imprimir boletos, documentos ou relatórios respeitando uma ordem específica de forma rápida e silenciosa.

✨ Funcionalidades
Seleção Múltipla: Carregue vários arquivos de uma vez.

Ordem Flexível: Escolha imprimir de cima para baixo (ordem de inserção) ou de baixo para cima.

Fila Editável: Clique com o botão direito em qualquer item para removê-lo antes de iniciar a impressão.

Impressão Silenciosa: Utiliza o motor do SumatraPDF para imprimir sem abrir abas de navegadores ou janelas externas.

Detecção Automática: Identifica e utiliza a impressora padrão do Windows.

Interface Minimalista: Visual limpo e direto ao ponto.

🛠️ Tecnologias Utilizadas
Python 3.x

Tkinter: Para a interface gráfica (GUI).

PyWin32: Para comunicação com as APIs do Windows.

SumatraPDF (Portable): Motor de impressão leve e independente.

📂 Estrutura do Projeto
Plaintext
├── main.py            # Ponto de entrada do aplicativo
├── interface.py       # Lógica da interface gráfica e eventos
├── printer_service.py # Gerenciamento de comandos de impressão
└── SumatraPDF.exe     # Executável portátil (motor de impressão)
🚀 Como Executar
Pré-requisitos
Ter o Python instalado.

Baixar o SumatraPDF.exe (versão portátil) e colocá-lo na raiz do projeto.

Instalação
Clone o repositório:

Bash
git clone https://github.com/seu-usuario/nome-do-repositorio.git
Instale as dependências necessárias:

Bash
pip install pywin32
Execução
Basta rodar o arquivo principal:

Bash
python main.py
📦 Como Gerar o Executável (.exe)
Se você deseja transformar o projeto em um arquivo único para usar em outros computadores:

Instale o PyInstaller:

Bash
pip install pyinstaller
Execute o comando de build:

Bash
pyinstaller --noconsole --onefile --add-binary "SumatraPDF.exe;." main.py
O executável será gerado na pasta dist/.

📝 Notas
O software foi desenhado especificamente para Windows.

Certifique-se de que a impressora desejada está definida como Padrão no Painel de Controle