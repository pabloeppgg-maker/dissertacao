# -*- coding: utf-8 -*-
"""Transcreve audios de orientacao (.ogg do WhatsApp e afins) para Markdown.

Roda offline via faster-whisper. Nenhum audio sai da maquina.

Uso:
    python scripts/transcrever_audios.py "orientacoes" [--modelo small] [--saida arquivo.md]

Ordena os arquivos pelo nome (os PTT do WhatsApp ja trazem data e hora),
de modo que a transcricao sai na ordem em que ele falou.
"""
import argparse
import sys
from pathlib import Path

from faster_whisper import WhisperModel

EXTENSOES = {".ogg", ".opus", ".m4a", ".mp3", ".wav", ".mp4", ".aac"}

# Vocabulario do projeto: orienta o modelo nos termos que ele erraria.
CONTEXTO = (
    "Orientacao de mestrado em Politicas Publicas na UNIR, em Rondonia. "
    "Dissertacao sobre Bolsa Familia e Programa de Educacao Integral. "
    "Termos recorrentes: materialismo historico-dialetico, metodo historico-critico, "
    "Maciel, Gramsci, Poulantzas, Marx, hegemonia, mediacao economica, mediacao politica, "
    "mediacao ideologica, sustentabilidade social, Estado de bem-estar social, neoliberal, "
    "contra-hegemonico, qualificacao, banca, referencial teorico, capitulo, secao, "
    "categorias analiticas, conceitos analiticos, SEDUC, empenho, deflacionado."
)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pasta", help="pasta com os audios")
    ap.add_argument("--modelo", default="small", help="tiny, base, small, medium, large-v3")
    ap.add_argument("--saida", default=None, help="arquivo .md de saida")
    args = ap.parse_args()

    pasta = Path(args.pasta)
    audios = sorted(p for p in pasta.iterdir() if p.suffix.lower() in EXTENSOES)
    if not audios:
        sys.exit("Nenhum audio encontrado em %s" % pasta)

    print("Audios: %d | modelo: %s" % (len(audios), args.modelo), flush=True)
    modelo = WhisperModel(args.modelo, device="cpu", compute_type="int8")

    partes = ["# Transcricao dos audios de orientacao",
              "",
              "Gerado por `scripts/transcrever_audios.py` (faster-whisper `%s`, offline)." % args.modelo,
              "Transcricao automatica: confira antes de citar como fala literal do orientador.",
              ""]

    for i, audio in enumerate(audios, 1):
        print("[%d/%d] %s" % (i, len(audios), audio.name), flush=True)
        segmentos, info = modelo.transcribe(
            str(audio),
            language="pt",
            vad_filter=True,
            initial_prompt=CONTEXTO,
        )
        texto = " ".join(s.text.strip() for s in segmentos).strip()
        partes.append("## %d. %s" % (i, audio.name))
        partes.append("")
        partes.append("*(%.0f s)*" % info.duration)
        partes.append("")
        partes.append(texto if texto else "*(sem fala detectada)*")
        partes.append("")

    saida = Path(args.saida) if args.saida else pasta / "transcricao-audios.md"
    saida.write_text("\n".join(partes), encoding="utf-8")
    print("\nSalvo em: %s" % saida)


if __name__ == "__main__":
    main()
