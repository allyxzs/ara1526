import json, sys
from .core import compute, grafico_svg
from .server import DEMO, serve
def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    cmd = args[0] if args else "demo"
    try:
        if cmd in ("--version", "version"): print("ara1526 1.0.0")
        elif cmd == "demo": print(json.dumps(compute(DEMO), ensure_ascii=False, indent=2))
        elif cmd == "calendar":
            if len(args) < 2: print("usage: ara1526 calendar <file.json>", file=sys.stderr); return 2
            with open(args[1], encoding="utf-8") as f: data = json.load(f)
            print(json.dumps(compute(data), ensure_ascii=False, indent=2))
        elif cmd == "grafico":
            svg = grafico_svg()
            if len(args) > 1:
                with open(args[1], "w", encoding="utf-8") as f: f.write(svg)
            else: sys.stdout.write(svg)
        elif cmd == "serve": serve()
        else: print("commands: demo | calendar <file.json> | grafico [file] | serve | --version", file=sys.stderr); return 2
    except (ValueError, OSError) as e:
        print("error: " + str(e), file=sys.stderr); return 1
    return 0
