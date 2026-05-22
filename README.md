# Fundamentos de API

API de produtos desenvolvida em **Python** com **FastAPI** para o curso *Fundamentos de API*. Os alunos utilizam esta aplicação para praticar operações de CRUD (criar, consultar, atualizar e excluir) em um banco de dados SQLite.

**Repositório no GitHub:** [https://github.com/saasquate/fundamentos-api](https://github.com/saasquate/fundamentos-api)

Este guia foi escrito para quem **não tem experiência com programação**. Siga os passos na ordem indicada para o seu sistema operacional.

---

## Antes de começar: baixar o projeto

1. Acesse o repositório da API no GitHub: [https://github.com/saasquate/fundamentos-api](https://github.com/saasquate/fundamentos-api)
2. Clique em **Code** (ou **Código**) → **Download ZIP**.
3. Extraia o arquivo ZIP em uma pasta de fácil acesso (por exemplo: `Documentos/fundamentosAPI`).
4. Todos os passos abaixo devem ser feitos **dentro dessa pasta**, onde estão os arquivos do projeto.

---

## Passo 1 — Instalar o Python (todos os sistemas)

O Python é a linguagem em que a API foi desenvolvida. É necessário instalá-lo **antes** de qualquer outro passo.

**Requisito:** Python **3.12** ou superior.

### Windows

1. Acesse [https://www.python.org/downloads/](https://www.python.org/downloads/).
2. Clique em **Download Python 3.12.x** (ou versão mais recente disponível).
3. Execute o instalador baixado.
4. **Importante:** na primeira tela do instalador, marque a opção:
   - **Add python.exe to PATH** (ou **Adicionar python.exe ao PATH**)
5. Clique em **Install Now** e aguarde a conclusão.
6. Para confirmar a instalação, abra o **Prompt de Comando** (pesquise `cmd` no menu Iniciar) e digite:

   ```text
   python --version
   ```

   Deve aparecer algo como `Python 3.12.x`. Se aparecer erro de comando não encontrado, reinstale o Python marcando a opção de PATH.

### macOS

1. Acesse [https://www.python.org/downloads/](https://www.python.org/downloads/).
2. Baixe o instalador para macOS (Python 3.12 ou superior).
3. Abra o arquivo `.pkg` baixado e conclua a instalação seguindo o assistente.
4. Abra o **Terminal** (Aplicativos → Utilitários → Terminal) e digite:

   ```bash
   python3 --version
   ```

   Deve aparecer `Python 3.12.x` ou superior.

### Linux

Abra o terminal e instale o Python conforme sua distribuição.

**Ubuntu / Debian:**

```bash
sudo apt update
sudo apt install python3 python3-pip -y
python3 --version
```

**Fedora:**

```bash
sudo dnf install python3 python3-pip -y
python3 --version
```

A versão exibida deve ser **3.12** ou superior. Se a versão do repositório for mais antiga, instale o Python 3.12 pelo site oficial: [https://www.python.org/downloads/](https://www.python.org/downloads/).

---

## Passo 2 — Instalar e executar a API

Escolha o guia do seu sistema operacional.

---

### Windows

No Windows, a instalação e a execução são feitas por **dois arquivos** na pasta do projeto. Basta dar **dois cliques** em cada um (não é preciso digitar comandos).

#### 2.1 — Instalar dependências (apenas na primeira vez)

1. Abra a pasta do projeto no Explorador de Arquivos.
2. Dê **dois cliques** no arquivo:

   ```text
   instalar_api.bat
   ```

3. Uma janela preta (terminal) será aberta. Aguarde até aparecer a mensagem de instalação concluída.
4. Se aparecer algum erro sobre Python não encontrado, volte ao **Passo 1** e reinstale o Python marcando **Add python.exe to PATH**.
5. Pressione uma tecla para fechar a janela quando solicitado.

O que este arquivo faz:

- Instala o **uv** (ferramenta que gerencia pacotes e ambiente virtual)
- Instala o **FastAPI**, **Uvicorn** e demais dependências do projeto

**Execute `instalar_api.bat` somente uma vez**, ou novamente se o professor pedir para reinstalar o ambiente.

#### 2.2 — Iniciar a API (sempre que for usar)

1. Na pasta do projeto, dê **dois cliques** no arquivo:

   ```text
   iniciar_api.bat
   ```

2. Mantenha a janela **aberta** enquanto estiver usando a API.
3. Abra o navegador e acesse:
   - **Documentação do curso:** [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
   - **Documentação interativa (Swagger):** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

4. Para **parar** a API, feche a janela do terminal ou pressione `Ctrl + C` nela.

---

### macOS

Os passos abaixo são executados no **Terminal**, dentro da pasta do projeto.

#### 2.1 — Abrir a pasta do projeto no Terminal

Substitua o caminho abaixo pelo local onde você extraiu o projeto:

```bash
cd ~/Downloads/fundamentosAPI
```

> **Dica:** no Finder, arraste a pasta do projeto para dentro da janela do Terminal para preencher o caminho automaticamente.

#### 2.2 — Instalar o uv (apenas na primeira vez)

```bash
python3 -m pip install uv
```

#### 2.3 — Instalar as dependências do projeto (apenas na primeira vez)

```bash
uv sync
```

Aguarde o término. Será criada a pasta `.venv` com o ambiente virtual e os pacotes necessários.

#### 2.4 — Iniciar a API (sempre que for usar)

```bash
uv run uvicorn main:app --reload
```

Mantenha o Terminal aberto. No navegador, acesse:

- **Documentação do curso:** [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
- **Documentação interativa (Swagger):** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

Para parar a API, pressione `Ctrl + C` no Terminal.

---

### Linux

Os passos são os mesmos do macOS. Use o **Terminal** na pasta do projeto.

#### 2.1 — Entrar na pasta do projeto

```bash
cd ~/Downloads/fundamentosAPI
```

Ajuste o caminho conforme o local onde você extraiu os arquivos.

#### 2.2 — Instalar o uv (apenas na primeira vez)

```bash
python3 -m pip install uv
```

Se o comando acima falhar por permissão, use:

```bash
python3 -m pip install --user uv
```

#### 2.3 — Instalar as dependências do projeto (apenas na primeira vez)

```bash
uv sync
```

#### 2.4 — Iniciar a API (sempre que for usar)

```bash
uv run uvicorn main:app --reload
```

No navegador, acesse:

- **Documentação do curso:** [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
- **Documentação interativa (Swagger):** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

Para parar a API, pressione `Ctrl + C` no Terminal.

---

## Resumo rápido

| Sistema   | Instalar (1ª vez)        | Executar a API        |
|-----------|--------------------------|------------------------|
| Windows   | `instalar_api.bat`       | `iniciar_api.bat`      |
| macOS     | `python3 -m pip install uv` → `uv sync` | `uv run uvicorn main:app --reload` |
| Linux     | `python3 -m pip install uv` → `uv sync` | `uv run uvicorn main:app --reload` |

---

## Restaurar o banco de dados original

Durante os exercícios, você pode cadastrar, alterar ou excluir produtos. O arquivo `banco_dados.db` guarda essas alterações. Se quiser **voltar aos dados iniciais** do curso, use o arquivo de backup `banco_dados_bkp.db` que veio no projeto.

**Antes de restaurar:** encerre a API (feche a janela do `iniciar_api.bat` ou pressione `Ctrl + C` no terminal). Não altere o banco com a API em execução.

### Windows (Explorador de Arquivos)

1. Abra a pasta do projeto no Explorador de Arquivos.
2. **Apague** o arquivo `banco_dados.db`.
3. Clique com o botão direito em `banco_dados_bkp.db` → **Copiar**.
4. Clique com o botão direito em um espaço vazio da pasta → **Colar**.
5. Renomeie a cópia criada:
   - De: `banco_dados_bkp - Cópia.db` (ou nome semelhante)
   - Para: `banco_dados.db`
6. O arquivo `banco_dados_bkp.db` original deve **permanecer** na pasta (não apague o backup).
7. Inicie a API novamente com `iniciar_api.bat`.

### Windows (Prompt de Comando)

Na pasta do projeto:

```text
del banco_dados.db
copy banco_dados_bkp.db banco_dados.db
```

### macOS e Linux (Terminal)

Na pasta do projeto:

```bash
rm banco_dados.db
cp banco_dados_bkp.db banco_dados.db
```

Depois, inicie a API novamente com:

```bash
uv run uvicorn main:app --reload
```

Ao restaurar, a lista de produtos volta ao estado original do curso (50 produtos do arquivo inicial). O arquivo `banco_dados_bkp.db` não deve ser alterado — ele serve sempre como referência para uma nova restauração.

---

## Problemas comuns

### "Python não encontrado" (Windows)

Reinstale o Python marcando **Add python.exe to PATH**. Feche e abra novamente o Prompt de Comando ou reinicie o computador antes de executar os arquivos `.bat`.

### "Dependências não instaladas" ao iniciar (Windows)

Execute primeiro o `instalar_api.bat` e aguarde a mensagem de sucesso.

### Porta já em uso / erro ao iniciar

Outra instância da API pode estar rodando. Feche outras janelas do terminal que estejam executando a API e tente novamente.

### `pip` ou `uv` não reconhecido (macOS / Linux)

Confirme que o Python foi instalado (`python3 --version`). Reinstale o pip, se necessário:

```bash
python3 -m ensurepip --upgrade
```

### Página não abre no navegador

Verifique se o terminal ainda está aberto e se aparece a mensagem `Uvicorn running on http://127.0.0.1:8000`. Use exatamente esse endereço, sem `https`.

---

## Estrutura do projeto

```text
fundamentosAPI/
├── instalar_api.bat      # Instalação automática (Windows)
├── iniciar_api.bat       # Iniciar a API (Windows)
├── main.py               # Aplicação principal
├── database.py           # Banco de dados SQLite
├── banco_dados.db        # Banco em uso (alterado pelos exercícios)
├── banco_dados_bkp.db    # Backup com os dados originais
├── produtos_api.csv      # Dados iniciais dos produtos (usado na 1ª instalação)
├── templates/
│   └── index.html        # Documentação para os alunos
└── README.md             # Este arquivo
```

---

## Suporte

Em caso de dúvidas durante a instalação, consulte o professor ou o material do curso *Fundamentos de API*.
