# -*- coding: utf-8 -*-
"""Transcreve a gravacao da qualificacao com marcas de tempo (faster-whisper, offline)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from faster_whisper import WhisperModel
from transcrever_audios import CONTEXTO

audio = Path(__file__).resolve().parents[1] / "2026_09_23_14_qualify_Pablo.mp3"
NOME = sys.argv[1] if len(sys.argv) > 1 else "small"
sufixo = "" if NOME == "small" else "-" + NOME
saida = Path(__file__).resolve().parents[1] / ("transcricao-qualificacao-2026-09-23%s.md" % sufixo)
modelo = WhisperModel(NOME, device="cpu", compute_type="int8")
# VAD mais permissivo (a sala tem eco e o small perdeu trechos inteiros) e sem
# condicionar no texto anterior, o que evita os lacos de repeticao do small.
segs, info = modelo.transcribe(str(audio), language="pt", vad_filter=True,
                               vad_parameters={"threshold": 0.3, "min_silence_duration_ms": 1000},
                               condition_on_previous_text=False,
                               initial_prompt=CONTEXTO + " Banca de qualificacao, examinadores, Rondonia.")
print("duracao: %.0f min" % (info.duration / 60), flush=True)
linhas = ["# Transcricao da qualificacao (23/09/2026)", "",
          "Transcricao automatica (faster-whisper `%s`, offline). Confira no audio antes de citar como fala literal." % NOME, ""]
def hms(t):
    t = int(t); return "%d:%02d:%02d" % (t // 3600, t % 3600 // 60, t % 60)
for s in segs:
    linhas.append("[%s] %s" % (hms(s.start), s.text.strip()))
    if len(linhas) % 50 == 0:
        print(hms(s.start), flush=True)
        saida.write_text("\n".join(linhas), encoding="utf-8")
saida.write_text("\n".join(linhas) + "\n", encoding="utf-8")
print("Salvo em:", saida)
