import json

ERROR = "Não foi possível concluir a análise. Tente novamente. Nenhum chamado foi enviado."


def respond(client, model, messages, tools, simulate):
    try:
        result = client.chat.completions.create(model=model, messages=messages, tools=tools,
                                                tool_choice="auto", timeout=25)
        message = result.choices[0].message
        tokens = getattr(getattr(result, "usage", None), "total_tokens", 0) or 0
        calls = getattr(message, "tool_calls", None)
        if calls:
            if len(calls) != 1 or calls[0].function.name != "simular_chamado_ti":
                return ERROR, tokens
            args = json.loads(calls[0].function.arguments)
            if args.get("prioridade") not in ("alta", "media", "baixa"):
                return ERROR, tokens
            if not all(isinstance(args[k], str) and args[k].strip() for k in ("descricao", "departamento")):
                return ERROR, tokens
            ticket = json.loads(simulate(**args))["numero_ticket"]
            return f"Simulação local {ticket}. Prioridade {args['prioridade']}. Nenhum chamado foi enviado.", tokens
        if isinstance(message.content, str) and message.content.strip():
            return message.content + "\n\nSimulação local. Nenhum chamado foi enviado.", tokens
        return ERROR, tokens
    except Exception:
        return ERROR, 0
