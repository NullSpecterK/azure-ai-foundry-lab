from os import getenv

import streamlit as st
import json
import pandas as pd

# 💡 DICA PARA A AULA 1: A Importação
# Graças à atualização do Azure AI Foundry, podemos usar a biblioteca 
# padrão da OpenAI, o que torna nosso código muito mais portável!
from openai import OpenAI

# ==========================================
# 1. Configuração da Página e Funções Auxiliares
# ==========================================
st.set_page_config(page_title="HelpDesk de TI", page_icon="🖥️", layout="wide")

def simular_chamado_ti(descricao, prioridade, departamento):
    """Simula a abertura de um chamado no sistema da empresa."""
    numero_ticket = f"SIM-{st.session_state.interaction_count * 100}"
    st.toast(f"Simulação {numero_ticket} concluída. Nenhum chamado foi enviado.", icon="✅")
    return json.dumps({"status": "simulação local", "numero_ticket": numero_ticket})

def limpar_conversa():
    st.session_state.messages = [
        {"role": "system", "content": "Você é o Bot Supervisor de TI da Contoso Corp. Avalie o problema do usuário. Se for hardware/software, use a ferramenta de simular chamado. Nunca informe que um chamado real foi aberto. Para outros problemas, oriente educadamente."}
    ]
    st.session_state.token_history = []
    st.session_state.interaction_count = 0
    st.session_state.total_tokens = 0

# ==========================================
# 2. Inicialização do Estado (Session State)
# ==========================================
if "messages" not in st.session_state:
    limpar_conversa()

# ==========================================
# 3. Configuração do Cliente OpenAI (Azure Foundry)
# ==========================================
# 💡 DICA PARA A AULA 2: O Endpoint Inteligente
# Note que o endereço termina com '/openai/v1'. Isso avisa aos servidores da 
# Microsoft que vamos conversar no padrão universal, dispensando o 'api_version'.
endpoint = getenv("AZURE_OPENAI_BASE_URL")
deployment_name = getenv("AZURE_OPENAI_DEPLOYMENT", "gpt-5.4-mini")
api_key = getenv("AZURE_OPENAI_API_KEY")

if not endpoint or not api_key:
    st.info("Configure AZURE_OPENAI_BASE_URL e AZURE_OPENAI_API_KEY no ambiente para usar o assistente.")
    st.stop()

client = OpenAI(base_url=endpoint, api_key=api_key)

# Definição da Ferramenta para o modelo (Function Calling)
ferramentas = [
    {
        "type": "function",
        "function": {
            "name": "simular_chamado_ti",
            "description": "Simula localmente um ticket de suporte técnico para problemas de TI.",
            "parameters": {
                "type": "object",
                "properties": {
                    "descricao": {"type": "string"},
                    "prioridade": {"type": "string", "enum": ["alta", "media", "baixa"]},
                    "departamento": {"type": "string"}
                },
                "required": ["descricao", "prioridade", "departamento"]
            }
        }
    }
]

# ==========================================
# 4. Interface da Barra Lateral (Sidebar)
# ==========================================
with st.sidebar:
    st.title("⚙️ Painel de Controle")
    
    if st.button("🗑️ Nova Conversa / Limpar Histórico", use_container_width=True):
        limpar_conversa()
        st.rerun()
    
    st.divider()
    
    st.subheader("📊 Consumo de Tokens")
    st.metric(label="Tokens Totais (Sessão)", value=st.session_state.total_tokens)
    
    if st.session_state.token_history:
        # 💡 DICA PARA A AULA 4: Integração com Pandas
        # Transformamos um dicionário simples em um DataFrame Pandas 
        # para alimentar rapidamente os gráficos nativos do Streamlit.
        df_tokens = pd.DataFrame(st.session_state.token_history)
        df_tokens.set_index("Interação", inplace=True)
        
        st.markdown("**Histórico por Interação:**")
        st.bar_chart(df_tokens["Tokens"])

# ==========================================
# 5. Interface Principal do Chat
# ==========================================
st.title("🤖 Bot Supervisor de TI")
st.markdown("Relate seu problema. Eu avaliarei e, se necessário, vou simular um chamado localmente. Nenhuma solicitação será enviada ao suporte.")

for msg in st.session_state.messages:
    if msg["role"] == "user":
        with st.chat_message("user"): st.markdown(msg["content"])
    elif msg["role"] == "assistant" and msg.get("content"):
        with st.chat_message("assistant"): st.markdown(msg["content"])

# ==========================================
# 6. Lógica de Processamento do Input
# ==========================================
prompt = st.chat_input("Ex: Minha tela ficou azul e sou do setor Financeiro...")

if prompt:
    st.session_state.interaction_count += 1
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    tokens_nesta_rodada = 0

    with st.chat_message("assistant"):
        with st.spinner("Analisando e decidindo ação..."):
            
            from simulation import respond
            texto, tokens_nesta_rodada = respond(
                client, deployment_name, st.session_state.messages, ferramentas, simular_chamado_ti
            )
            st.session_state.messages.append({"role": "assistant", "content": texto})
            st.markdown(texto)

    # Atualiza as métricas e força o redesenho da tela
    st.session_state.total_tokens += tokens_nesta_rodada
    st.session_state.token_history.append({
        "Interação": f"Turno {st.session_state.interaction_count}",
        "Tokens": tokens_nesta_rodada
    })
    
    st.rerun()
