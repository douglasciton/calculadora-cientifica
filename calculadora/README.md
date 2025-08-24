# 🧮 Calculadora Científica em Python

Uma calculadora científica com interface gráfica desenvolvida em Python usando Tkinter. Este projeto foi criado por Douglas com foco em funcionalidades matemáticas avançadas, validação robusta e uma interface moderna em modo escuro.

---

## 🚀 Funcionalidades

- Operações básicas: soma, subtração, multiplicação, divisão
- Funções científicas: potência, raiz quadrada, logaritmo
- Funções trigonométricas: seno, cosseno, tangente (em graus)
- Interpretação inteligente de expressões (ex: `√(9)`, `2^3`, `sin(30)`)
- Histórico de cálculos exibido na interface
- Botão para limpar o histórico com confirmação
- Interface responsiva e visual escuro

---

## 🗂 Estrutura do Projeto

calculadora-cientifica/ ├── interface.py         # Interface gráfica com Tkinter ├── operacoes.py         # Funções matemáticas ├── README.md            # Documentação do projeto


---

## 🛠 Requisitos

- Python 3.7 ou superior
- Tkinter (já incluído na maioria das distribuições Python)

---

## ▶️ Como Executar

1. Clone o repositório ou baixe os arquivos:
   ```bash
   git clone https://github.com/seu-usuario/calculadora-cientifica.git

- Navegue até a pasta do projeto:
cd calculadora-cientifica

- Execute o arquivo principal:
python interface.py

📌 Observações- O campo de histórico foi ajustado para não ocupar espaço excessivo na interface.
- O botão “Limpar Histórico” aparece abaixo do histórico e exige confirmação antes de apagar os dados.
- O eval() é usado com segurança, restringindo o ambiente de execução às funções definidas em operacoes.py

💡 Futuras Melhorias- Adicionar suporte a radianos nas funções trigonométricas
- Exportar histórico para arquivo .txt ou .json
- Adicionar rolagem ao histórico
- Criar versão web com Flask ou Streamlit
- Empacotar como .exe com PyInstaller

👨‍💻 AutorDouglas — Desenvolvedor entusiasta de Python e criador desta calculadora científica.
Se quiser contribuir ou sugerir melhorias, fique à vontade para abrir uma issue ou enviar um pull request!