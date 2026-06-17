# 🌤️ Sistema de Consulta de CEP e Clima

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Pytest](https://img.shields.io/badge/Pytest-8.3-green)
![Requests](https://img.shields.io/badge/Requests-2.32-orange)

## 📋 Sobre o Projeto

Este sistema interativo consulta **CEP** e **Clima** diretamente do terminal, consumindo duas APIs públicas:

- **ViaCEP**: Busca endereço a partir de um CEP
- **OpenWeatherMap**: Busca clima atual de uma cidade

## 🎯 Funcionalidades

- ✅ Consultar CEP (logradouro, bairro, cidade, UF)
- ✅ Consultar Clima (temperatura e descrição)
- ✅ Histórico de consultas salvo em arquivo
- ✅ Menu interativo no terminal
- ✅ Testes automatizados com Pytest

## 🛠️ Tecnologias
- Python 3.13
- Requests
- Pytest
- datetime
- Git

- ## 📂 Estrutura do Projeto

projeto_clima_cep/
├── consultas/
│ ├── init.py
│ ├── clima.py
│ └── cep.py
├── tests/
│ ├── init.py
│ ├── test_clima.py
│ └── test_cep.py
├── main.py
├── historico.txt
├── .gitignore
└── README.md

## 🚀 Como Executar

### Pré-requisitos

- Python 3.13+ instalado
- Git (opcional)

### Passo 1: Clonar o repositório

```bash
git clone https://github.com/BiancaSantosQueiros/projeto_clima_cep.git
cd projeto_clima_cep

### Passo 2: Instalar as dependências

pip install requests pytest

### Passo 3: Executar o programa
python main.py

### Passo 4: Executar os testes 
python -m pytest tests/ -v


- 
