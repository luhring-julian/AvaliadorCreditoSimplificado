<div align="center">

# 💳 Avaliador de Crédito Simplificado

[![Status do Projeto](https://img.shields.io/badge/Status-Concluído-green?style=for-the-badge)](#)
[![Python Version](https://img.shields.io/badge/Python-3.6%2B-blue?style=for-the-badge&logo=python&logoColor=white)](#)
[![GitHub repo size](https://img.shields.io/github/repo-size/luhring-julian/AvaliadorCreditoSimplificado?style=for-the-badge)](https://github.com/luhring-julian/AvaliadorCreditoSimplificado)
[![GitHub language count](https://img.shields.io/github/languages/count/luhring-julian/AvaliadorCreditoSimplificado?style=for-the-badge)](https://github.com/luhring-julian/AvaliadorCreditoSimplificado)
[![GitHub last commit](https://img.shields.io/github/last-commit/luhring-julian/AvaliadorCreditoSimplificado?style=for-the-badge)](https://github.com/luhring-julian/AvaliadorCreditoSimplificado/commits/main)
[![GitHub License](https://img.shields.io/github/license/luhring-julian/AvaliadorCreditoSimplificado?style=for-the-badge)](https://github.com/luhring-julian/AvaliadorCreditoSimplificado/blob/main/LICENSE)

<br>

_Um sistema console para avaliação de perfil creditício desenvolvido em Python_

</div>

## 📝 Descrição

<p align="justify">
O <strong>Avaliador de Crédito Simplificado</strong> é uma aplicação console desenvolvida em Python que simula um sistema de análise de perfil creditício. O projeto foi criado durante o Bootcamp de Backend com Python da DIO em parceria com Luiza Labs, com o objetivo de reforçar conceitos fundamentais da linguagem Python, incluindo entrada e saída de dados, operadores lógicos, estruturas condicionais e análise de dados.
</p>

<p align="justify">
A aplicação coleta informações pessoais e financeiras do usuário através de inputs no terminal e realiza uma análise baseada em critérios pré-definidos, fornecendo um relatório detalhado sobre a elegibilidade para concessão de crédito.
</p>

## ⚙️ Funcionalidades Principais

### 📋 Coleta de Dados

- 👤 **Informações Pessoais**: Nome, idade e profissão do usuário
- 💰 **Dados Financeiros**: Renda mensal e valor total de dívidas
- 📊 **Score de Crédito**: Pontuação creditória de 0 a 1000

### 🔍 Critérios de Avaliação

- ✅ **Verificação de Idade**: Validação de maioridade (18+ anos)
- 💸 **Análise de Renda**: Verificação de renda declarada e suficiência
- 🏆 **Score Creditício**: Análise de pontuação (>=700 considerado bom)
- 💼 **Profissão Estável**: Identificação de profissões consideradas estáveis
- 🚫 **Situação de Dívidas**: Verificação de ausência de dívidas ativas
- 📈 **Perfil Ideal**: Análise combinada de todos os critérios

### 📊 Relatório Detalhado

- 📋 **Análise Individual**: Resultado de cada critério avaliado
- ✨ **Avaliação Final**: Determinação do perfil ideal para crédito
- 🔍 **Transparência**: Exibição clara de todos os parâmetros analisados

## 🎯 Exemplo de Uso

### Fluxo da Aplicação

```
Bem-vindo ao Avaliador de Crédito Simplificado!
Por favor, responda às seguintes perguntas para avaliarmos seu crédito.

Qual o seu nome? João Silva
Qual a sua idade? 30
Qual a sua renda mensal (em R$)? 5000.00
Qual o valor total das suas dívidas (em R$)? 500.00
Qual a sua profissão? desenvolvedor
Qual o seu score de crédito (0-1000)? 750

ANALISANDO SEU PERFIL DE CRÉDITO...

Possui renda declarada?......................: True
Idade mínima (18+)?..........................: True
Sem dívidas ativas?..........................: False
Score de crédito bom (>=700)?................: True
Profissão estável?...........................: True
Renda líquida suficiente?....................: True
Nome e profissão são o mesmo objeto?.........: False
Perfil ideal para crédito?...................: True

Análise concluída para o usuário: João Silva
Obrigado por utilizar o Avaliador de Crédito Simplificado
```

## 🛠️ Tecnologias

### Linguagem Principal

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)

### Conceitos Utilizados

- **Entrada e Saída de Dados**: Uso de `input()` e `print()`
- **Tipos de Dados**: Manipulação de strings, inteiros e floats
- **Operadores Lógicos**: Implementação de `and`, `or` e `not`
- **Operadores de Comparação**: Uso de `>=`, `==`, `>`, etc.
- **Estruturas Condicionais**: Análise booleana e tomada de decisões
- **Operadores de Identidade**: Demonstração do uso de `is`

### Ferramentas de Desenvolvimento

[![VS Code](https://img.shields.io/badge/VS%20Code-%23007ACC.svg?style=for-the-badge&logo=visual-studio-code&logoColor=white)](https://code.visualstudio.com/)
[![Git](https://img.shields.io/badge/Git-%23F05032.svg?style=for-the-badge&logo=git&logoColor=white)](https://git-scm.com/)
[![GitHub](https://img.shields.io/badge/GitHub-%23181717.svg?style=for-the-badge&logo=github&logoColor=white)](https://github.com/)

<!-- Para mais badges, visite: https://github.com/Ileriayo/markdown-badges -->

## 🚀 Pré-requisitos

Antes de executar o projeto, certifique-se de ter instalado:

- [![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/) (versão 3.6 ou superior)
- [![Git](https://img.shields.io/badge/Git-%23F05032.svg?style=for-the-badge&logo=git&logoColor=white)](https://git-scm.com/)

> **Nota**: Este projeto utiliza apenas bibliotecas padrão do Python, não sendo necessário instalar dependências adicionais.

## ⚡ Instalação & Execução

### Via Git Clone

```bash
# Clone este repositório
git clone https://github.com/luhring-julian/AvaliadorCreditoSimplificado.git

# Navegue até o diretório
cd AvaliadorCreditoSimplificado

# Execute o projeto
python avaliador_credito.py
```

### Via Download Direto

1. Faça o download do arquivo `avaliador_credito.py`
2. Abra o terminal na pasta onde salvou o arquivo
3. Execute o comando:

```bash
python avaliador_credito.py
```

### 🖥️ Sistemas Operacionais

O projeto é compatível com:

- **Windows**: `python avaliador_credito.py`
- **macOS/Linux**: `python3 avaliador_credito.py`

## 📈 Aprendizados e Conceitos

### 🎓 Conceitos de Python Demonstrados

- [x] **Entrada de Dados**: Uso da função `input()` para coleta de informações
- [x] **Conversão de Tipos**: `int()`, `float()` para tratamento de dados numéricos
- [x] **Operadores Lógicos**: Implementação de `and`, `or` e `not`
- [x] **Operadores de Comparação**: `>=`, `==`, `>` para validações
- [x] **Operadores de Identidade**: Demonstração do uso de `is`
- [x] **Strings e Manipulação**: Verificação de substrings com `in`
- [x] **Estruturas Condicionais**: Lógica booleana para tomada de decisões

### 🏆 Objetivos do Projeto

- [x] Reforçar conhecimentos básicos de Python
- [x] Praticar coleta e validação de dados
- [x] Implementar lógica de negócios simples
- [x] Demonstrar uso de operadores e estruturas de controle
- [x] Criar uma aplicação console funcional

### 🔮 Possíveis Melhorias Futuras

- [ ] Implementar tratamento de exceções
- [ ] Adicionar validação de entrada de dados
- [ ] Criar sistema de pontuação mais complexo
- [ ] Implementar interface gráfica
- [ ] Adicionar persistência de dados
- [ ] Criar relatórios mais detalhados

## 🤝 Como Contribuir

Contribuições são sempre bem-vindas! Se você tem ideias para melhorar este projeto:

1. **Fork** o projeto
2. Crie uma **branch** para sua feature (`git checkout -b feature/MinhaNovaFeature`)
3. **Commit** suas mudanças (`git commit -m 'Add: nova funcionalidade de validação'`)
4. **Push** para a branch (`git push origin feature/MinhaNovaFeature`)
5. Abra um **Pull Request**

### 💡 Ideias de Contribuição

- Implementação de tratamento de erros
- Validação mais robusta de dados de entrada
- Algoritmos de pontuação mais sofisticados
- Interface gráfica com tkinter ou PyQt
- Testes unitários
- Documentação adicional

## 📜 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](./LICENSE) para mais detalhes.

## 👨‍💻 Autor

<img src="https://github.com/luhring-julian.png" width="100px" alt="Author Avatar" style="border-radius:50%"/>

**Julian Luhring**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-%230077B5.svg?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/julianluhring)
[![GitHub](https://img.shields.io/badge/GitHub-%23181717.svg?style=for-the-badge&logo=github&logoColor=white)](https://github.com/luhring-julian)

<div align="center">
    <br>
    <p>
        <em>
            Desenvolvido com ❤️ por Julian Luhring<br>
            <strong>Projeto desenvolvido durante o Bootcamp de Backend com Python da DIO em parceria com Luiza Labs</strong><br>
            <strong>Criado para fins de aprendizado e reforço de conceitos fundamentais de Python.</strong>
        </em>
    </p>
</div>

[⬆ Voltar ao topo](#-avaliador-de-crédito-simplificado)
