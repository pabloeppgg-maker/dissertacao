"""Exporta cada slide do .pptx em PNG via PowerPoint (COM), para conferência visual.
Usa DispatchEx (instância própria), como os demais scripts do projeto."""
import os, sys, glob
import win32com.client

pptx = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "../apresentacao-qualificacao-2026-09-23.pptx")
out = os.path.abspath("slides_png")
os.makedirs(out, exist_ok=True)
for f in glob.glob(os.path.join(out, "*.png")):
    os.remove(f)

app = win32com.client.DispatchEx("PowerPoint.Application")
pres = app.Presentations.Open(pptx, ReadOnly=True, WithWindow=False)
try:
    for i, slide in enumerate(pres.Slides, 1):
        slide.Export(os.path.join(out, f"slide-{i:02d}.png"), "PNG", 1600, 900)
    print(f"{pres.Slides.Count} slides exportados em {out}")
finally:
    pres.Close()
    app.Quit()
