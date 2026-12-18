<div align="center">

<img src="assets/readme-banner.svg" alt="Bot Supervisor de TI — triagem de suporte com Python e IA" width="100%">

# Bot Supervisor de TI

[![Python](https://img.shields.io/badge/PYTHON-3776AB?style=for-the-badge&logo=python&logoColor=white)](./Bots_IA901.py)
[![Streamlit](https://img.shields.io/badge/STREAMLIT-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![IA](https://img.shields.io/badge/INTELIG%C3%8ANCIA_ARTIFICIAL-214E55?style=for-the-badge)](#visão-geral)
[![Demonstração](https://img.shields.io/badge/ABRIR-DEMONSTRA%C3%87%C3%83O-176B59?style=for-the-badge&logo=vercel&logoColor=white)](https://bot-supervisor-ti.vercel.app/)
[![Código](https://img.shields.io/badge/C%C3%93DIGO-NullSpecterK-202832?style=for-the-badge&logo=github&logoColor=white)](https://github.com/NullSpecterK/azure-ai-foundry-lab)

**Protótipo de estudo para organizar relatos de suporte e apoiar a triagem.**

</div>

## Navegação

[Visão geral](#visão-geral) · [Recursos](#recursos-identificados) · [Tecnologias](#tecnologias) · [Executar](#como-executar) · [Segurança](#segurança-e-limitações)

**Categoria:** Python · Streamlit · Help Desk · IA

**Etapa:** Protótipo de estudo · IA901

## Visão geral

**Demonstração publicada:** [bot-supervisor-ti.vercel.app](https://bot-supervisor-ti.vercel.app/)

Este protótipo está disponível também como demonstração web. As credenciais do provedor não são incluídas no repositório; recursos que dependem do serviço de IA podem variar conforme a configuração ativa.

Aplicação Streamlit que apresenta um assistente para triagem de problemas de TI. A pessoa descreve a dificuldade e o fluxo usa um modelo de IA para organizar a solicitação e apoiar a simulação local de chamados com prioridade e departamento.

## Problema e proposta

Solicitações de suporte chegam com descrições diferentes e, muitas vezes, sem informações organizadas. O protótipo explora como uma interface conversacional pode estruturar o relato para facilitar a triagem.

## Recursos identificados

- Interface de chat para relatar problemas.
- Fluxo de simulação local de chamados.
- Classificação de prioridade e departamento.
- Histórico de conversa na interface.
- Painel com informações de uso do modelo.

## Tecnologias

- Python
- Streamlit
- Pandas
- SDK compatível com OpenAI / Azure AI Foundry, conforme configuração do deployment

## Como executar

1. Instale `streamlit`, `openai` e `pandas` em um ambiente Python.
2. Configure `AZURE_OPENAI_BASE_URL` e `AZURE_OPENAI_API_KEY` como variáveis de ambiente. Se o nome do deployment no Azure for diferente, configure também `AZURE_OPENAI_DEPLOYMENT`.
3. Rode `streamlit run Bots_IA901.py`.

Não coloque credenciais no código ou em commits. Sem as variáveis obrigatórias, o app mostra um aviso de configuração e não tenta chamar o serviço.

## Segurança e limitações

As credenciais do provedor devem ser configuradas por variáveis de ambiente ou Secrets. Não publique chaves no código ou no Git. Como o resultado depende de um modelo de IA, a prioridade e o departamento sugeridos devem ser revisados por uma pessoa responsável pelo atendimento.

## O que este projeto demonstra

- Criação de uma interface conversacional para um fluxo de suporte.
- Estruturação de informações de chamados.
- Integração de uma aplicação Python com um serviço de IA.

Ambiente de referência Windows com Python 3.12. Instale com python -m pip install --require-hashes -r requirements.txt. A lista direta fica em requirements.in. Antes de publicar em outra plataforma, gere e confira o arquivo de versões nesse destino.
