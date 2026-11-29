
# -*- coding: utf-8 -*-

"""
services.py - Fonte da verdade para dados do Paulistão 2027.
Gerencia os escudos padronizados dos 16 clubes da Série A1, datas, horários e status de aba.
"""

from datetime import datetime, timedelta
from typing import Optional
from zoneinfo import ZoneInfo

TZ_SAO_PAULO = ZoneInfo("America/Sao_Paulo")
ANTECEDENCIA_AO_VIVO = timedelta(minutes=10)
HORARIO_PADRAO_1A_RODADA = "2027-01-10T15:00:00-03:00"

ESCUDOS_CUSTOMIZADOS = {
    "Santos": "https://i.postimg.cc/qRfYVfhX/Santos-Logo.png",
    "Corinthians": "https://i.postimg.cc/vBzvPCWY/Corinthians-logo-escudo.png",
    "Palmeiras": "https://i.postimg.cc/nVXkKSXj/palmeiras.png",
    "São Paulo": "https://i.postimg.cc/tgLgKgNN/Sao-Paulo-Futebol-Clube.png",
    "Portuguesa": "https://i.postimg.cc/pLmRPHTG/portuguesa-logo-png-seeklogo-110983.png",
    "Red Bull Bragantino": "https://i.postimg.cc/VvZphJjW/Red-Bull-Bragantino.png",
    "Guarani": "https://i.postimg.cc/mDJ63vRY/Guarani-Futebol-Clube-logo-svg.webp",
    "Botafogo-SP": "https://i.postimg.cc/W4tn955w/png-clipart-botafogo-futebol-clube-botafogo-de-futebol-e-regatas-campeonato-brasileiro-serie-c-espor.png",
    "Mirassol": "https://i.postimg.cc/kXfKkx6L/Mirassol-Futebol-Clube-logo-(3-stars).png",
    "São Bernardo": "https://i.postimg.cc/ZYF3yY3X/Gemini-Generated-Image-16lgop16lgop16lg.png",
    "Primavera": "https://i.postimg.cc/L5yQRNNG/logo-ebook.png",
    "Capivariano": "https://i.postimg.cc/nL84knQn/capivariano.png",
    "Novorizontino": "https://i.postimg.cc/tJLJj4bZ/images-removebg-preview.png",
    "Ferroviária": "https://i.postimg.cc/66S3Ckt7/ad92fcd869cb0047d7c4af335b575762-removebg-preview.png",
    "Noroeste": "https://i.postimg.cc/L8PCRCtM/9500b1cc3476659e93ed698e386b2a95-removebg-preview.png",
    "Juventus": "https://i.postimg.cc/T1ySbRDP/ae184f0d31dcb85851aaab1fd2432e40.png"
}


def obter_escudo_clube(nome_clube: str) -> str:
    return ESCUDOS_CUSTOMIZADOS.get(nome_clube, "")


def zerar_estatisticas_clube(nome_clube: str) -> dict:
    return {
        "clube": nome_clube,
        "escudo": obter_escudo_clube(nome_clube),
        "pontos": 0,
        "jogos": 0,
        "vitorias": 0,
        "empates": 0,
        "derrotas": 0,
        "gols_pro": 0,
        "gols_contra": 0,
        "saldo_gols": 0
    }


def obter_tabela_paulistao() -> list:
    return [zerar_estatisticas_clube(clube) for clube in ESCUDOS_CUSTOMIZADOS.keys()]


def _resolver_estado_partida(inicio_iso: Optional[str], placar_atual: Optional[str]) -> dict:
    """
    Define em qual aba o jogo deve aparecer e o que mostrar no centro:
    - Até 10 minutos antes do início (ou sem horário definido): aba 'agendados' e centro 'vs'.
    - A partir de 10 minutos antes do início (até 2h30 após o início): aba 'ao_vivo' e placar '0 x 0'.
    """
    if not inicio_iso:
        return {
            "aba": "agendados",
            "status": "agendado",
            "exibicao_centro": "vs",
            "placar": None,
            "ao_vivo": False,
        }

    agora = datetime.now(TZ_SAO_PAULO)
    inicio = datetime.fromisoformat(inicio_iso)
    if inicio.tzinfo is None:
        inicio = inicio.replace(tzinfo=TZ_SAO_PAULO)

    janela_abertura = inicio - ANTECEDENCIA_AO_VIVO
    fim_estimado = inicio + timedelta(hours=2, minutes=30)

    if agora < janela_abertura:
        return {
            "aba": "agendados",
            "status": "agendado",
            "exibicao_centro": "vs",
            "placar": None,
            "ao_vivo": False,
        }

    if janela_abertura <= agora <= fim_estimado:
        placar = placar_atual or "0 x 0"
        return {
            "aba": "ao_vivo",
            "status": "ao_vivo",
            "exibicao_centro": placar,
            "placar": placar,
            "ao_vivo": True,
        }

    return {
        "aba": "encerrados",
        "status": "encerrado",
        "exibicao_centro": placar_atual or "0 x 0",
        "placar": placar_atual or "0 x 0",
        "ao_vivo": False,
    }


def obter_partidas_paulistao() -> list:
    confrontos_primeira_rodada = [
        {"id": 1, "rodada": 1, "mandante": "Juventus", "visitante": "São Bernardo", "inicio_iso": HORARIO_PADRAO_1A_RODADA, "placar": "0 x 0"},
        {"id": 2, "rodada": 1, "mandante": "Capivariano", "visitante": "Palmeiras", "inicio_iso": HORARIO_PADRAO_1A_RODADA, "placar": "0 x 0"},
        {"id": 3, "rodada": 1, "mandante": "Corinthians", "visitante": "Novorizontino", "inicio_iso": HORARIO_PADRAO_1A_RODADA, "placar": "0 x 0"},
        {"id": 4, "rodada": 1, "mandante": "Primavera", "visitante": "Botafogo-SP", "inicio_iso": HORARIO_PADRAO_1A_RODADA, "placar": "0 x 0"},
        {"id": 5, "rodada": 1, "mandante": "Ferroviária", "visitante": "Portuguesa", "inicio_iso": HORARIO_PADRAO_1A_RODADA, "placar": "0 x 0"},
        {"id": 6, "rodada": 1, "mandante": "Red Bull Bragantino", "visitante": "Noroeste", "inicio_iso": HORARIO_PADRAO_1A_RODADA, "placar": "0 x 0"},
        {"id": 7, "rodada": 1, "mandante": "Santos", "visitante": "Guarani", "inicio_iso": HORARIO_PADRAO_1A_RODADA, "placar": "0 x 0"},
        {"id": 8, "rodada": 1, "mandante": "São Paulo", "visitante": "Mirassol", "inicio_iso": HORARIO_PADRAO_1A_RODADA, "placar": "0 x 0"},
    ]

    partidas_enriquecidas = []
    for jogo in confrontos_primeira_rodada:
        mandante = jogo["mandante"]
        visitante = jogo["visitante"]
        inicio_iso = jogo.get("inicio_iso")
        estado = _resolver_estado_partida(inicio_iso, jogo.get("placar"))
        horario_formatado = (
            "15:00"
            if inicio_iso
            else "Horário a definir"
        )
        if inicio_iso:
            horario_formatado = datetime.fromisoformat(inicio_iso).astimezone(TZ_SAO_PAULO).strftime("%H:%M")

        partidas_enriquecidas.append({
            "id": jogo["id"],
            "rodada": jogo["rodada"],
            "data": "10/01/2027",
            "data_iso": "2027-01-10",
            "data_jogo": "Domingo, 10 de janeiro de 2027",
            "inicio_iso": inicio_iso,
            "horario": horario_formatado,
            "aba": estado["aba"],
            "status": estado["status"],
            "ao_vivo": estado["ao_vivo"],
            "exibicao_centro": estado["exibicao_centro"],
            "mandante": mandante,
            "visitante": visitante,
            "escudo_mandante": obter_escudo_clube(mandante),
            "escudo_visitante": obter_escudo_clube(visitante),
            "placar": estado["placar"],
        })
    return partidas_enriquecidas
