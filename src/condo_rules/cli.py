"""CLI: demo / explain / grafico / serve / --version [--lang en|pt|es]."""
import json
import sys
from .core import AGENT, analyze, demo_input, grafico_svg

DISCLAIMERS = {
    "en": "Honest limits: an explainer based on the rules and values you enter, not legal advice. Real fines, warnings and appeal deadlines come from your condominium convention, internal rules and applicable law — read those documents and consult a qualified professional before paying or contesting a fine.",
    "pt": "Limites honestos: explicador a partir das regras e valores que você informa, não é aconselhamento jurídico. Multas, advertências e prazos de recurso reais vêm da convenção, do regimento interno e da lei aplicável — leia esses documentos e consulte um profissional qualificado antes de pagar ou contestar uma multa.",
    "es": "Límites honestos: explicador a partir de las reglas y valores que introduces, no es asesoramiento jurídico. Las multas, avisos y plazos de apelación reales vienen de los estatutos, el reglamento interno y la ley aplicable — lee esos documentos y consulta a un profesional cualificado antes de pagar o impugnar una multa.",
}

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    args, lang, i = [], "en", 0
    while i < len(argv):
        if argv[i] == "--lang" and i + 1 < len(argv):
            lang = argv[i + 1]; i += 2
        else:
            args.append(argv[i]); i += 1
    if lang not in DISCLAIMERS:
        lang = "en"
    cmd = args[0] if args else "demo"
    try:
        if cmd in ("--version", "version"):
            print(AGENT + " 1.0.0")
        elif cmd == "demo":
            print(json.dumps(analyze(demo_input()), ensure_ascii=False, indent=2))
            print(DISCLAIMERS[lang], file=sys.stderr)
        elif cmd == "explain":
            if len(args) < 2:
                print("usage: " + AGENT + " explain <file.json>", file=sys.stderr); return 2
            with open(args[1], encoding="utf-8") as fh:
                print(json.dumps(analyze(json.load(fh)), ensure_ascii=False, indent=2))
        elif cmd == "grafico":
            svg = grafico_svg(analyze(demo_input()))
            if len(args) > 1:
                with open(args[1], "w", encoding="utf-8", newline="\n") as fh:
                    fh.write(svg)
            else:
                sys.stdout.write(svg)
        elif cmd == "serve":
            from .server import serve
            serve()
        else:
            print("usage: " + AGENT + " [demo|explain <file.json>|grafico [out.svg]|serve|--version] [--lang en|pt|es]", file=sys.stderr)
            return 2
    except Exception as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0
