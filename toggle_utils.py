# toggle_utils.py

import json
import os

TOGGLE_FILE = 'toggle_states.json'
FUNCOES = ['texto', 'invasor', 'lucassom']

def carregar_toggle_states():
    if os.path.exists(TOGGLE_FILE):
        with open(TOGGLE_FILE, 'r') as f:
            return json.load(f)
    else:
        return {}

def salvar_toggle_states(states):
    with open(TOGGLE_FILE, 'w') as f:
        json.dump(states, f)

def toggle_funcao(guild_id, funcao):
    states = carregar_toggle_states()
    guild_id = str(guild_id)
    if guild_id not in states:
        states[guild_id] = {f: True for f in FUNCOES}
    estado_atual = states[guild_id].get(funcao, True)
    novo_estado = not estado_atual
    states[guild_id][funcao] = novo_estado
    salvar_toggle_states(states)
    return novo_estado

def is_func_enabled(guild_id, funcao):
    states = carregar_toggle_states()
    guild_id = str(guild_id)
    if guild_id not in states:
        return True  # Default: tudo ligado
    return states[guild_id].get(funcao, True)
