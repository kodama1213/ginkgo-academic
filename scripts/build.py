#!/usr/bin/env python3
"""Generate the committed static pages from modular sources. Standard library only."""
import argparse
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOKEN = re.compile(r"@@(INCLUDE|DATA):([^@]+)@@")
VALUE = re.compile(r"@@VALUE:([a-z_]+)@@")
DRIVE_ID = re.compile(r"[A-Za-z0-9_-]+")
TEMPLATES = ROOT / "src" / "templates"

def within(base, relative):
    path = (base / relative).resolve()
    if not path.is_relative_to(base.resolve()):
        raise ValueError(f"Ruta fuera de su directorio: {relative}")
    return path

def read(path):
    return path.read_bytes().decode("utf-8")

def esc(value):
    return html.escape(str(value), quote=True)

def expand_values(template, values):
    return VALUE.sub(lambda m: str(values[m.group(1)]), template)

class Catalog:
    def __init__(self, path):
        data = json.loads(read(path))
        self.documents = data["documents"]
        self.unit_order = data["unit_order"]
        self.by_id = {}
        used = set()
        for d in self.documents:
            id_ = d["id"]
            if not DRIVE_ID.fullmatch(id_) or id_ in self.by_id:
                raise ValueError(f"Identificador inválido o duplicado: {id_}")
            if d["group"] not in ("Teoría", "Práctica") or d["type"] not in ("PDF", "DOCX"):
                raise ValueError(f"Grupo o tipo inválido: {id_}")
            for key in ("title", "topic", "topic_label"):
                if not isinstance(d[key], str) or not d[key].strip():
                    raise ValueError(f"{key} vacío: {id_}")
            self.by_id[id_] = d
        for unit, ids in self.unit_order.items():
            if not unit.isdecimal() or not ids:
                raise ValueError(f"Unidad inválida: {unit}")
            for id_ in ids:
                if id_ not in self.by_id or self.by_id[id_]["type"] != "PDF":
                    raise ValueError(f"PDF de unidad no encontrado: {id_}")
                if id_ in used:
                    raise ValueError(f"PDF asignado a más de una unidad: {id_}")
                used.add(id_)
        expected = {d["id"] for d in self.documents if d["type"] == "PDF" and d["topic"] != "general"}
        if used != expected:
            raise ValueError(f"PDF sin unidad o asignaciones inesperadas: {sorted(used ^ expected)}")

    def card(self, d):
        preview = (f'<button class="docopen" type="button" data-preview="{esc(d["id"])}">'
                   'Ver PDF</button>') if d["type"] == "PDF" else ""
        values = {key: esc(d[key]) for key in ("id", "group", "topic", "topic_label", "title", "type")}
        values["preview"] = preview
        return expand_values(read(TEMPLATES / "document-card.html"), values)

    def viewer(self, unit):
        items = [self.by_id[id_] for id_ in self.unit_order[unit]]
        first = items[0]["id"]
        options = ""
        for group in ("Teoría", "Práctica"):
            options += f'<optgroup label="{esc(group)}">'
            for d in items:
                if d["group"] != group:
                    continue
                selected = " selected" if d["id"] == first else ""
                options += (f'<option value="{esc(d["id"])}" data-topic="{esc(d["topic"])}"'
                            f'{selected}>{esc(d["title"])}</option>')
            options += "</optgroup>"
        return expand_values(read(TEMPLATES / "unit-viewer.html"),
                             dict(unit=esc(unit), first=esc(first), count=len(items), options=options))

    def value(self, key):
        if key == "cards":
            return "".join(self.card(d) for d in self.documents)
        if key == "count":
            return str(len(self.documents))
        if key.startswith("unit_viewer:"):
            return self.viewer(key.split(":", 1)[1])
        if key.startswith("topic_count:"):
            topic = key.split(":", 1)[1]
            return str(sum(d["topic"] == topic for d in self.documents))
        raise ValueError(f"Token de datos desconocido: {key}")

def render(page):
    base = within(ROOT, page["root"])
    catalog = Catalog(within(base, page["catalog"])) if "catalog" in page else None
    def resolve(path, parents=()):
        if path in parents:
            raise ValueError(f"Inclusión circular: {path}")
        def replace(match):
            verb, arg = match.groups()
            if verb == "INCLUDE":
                return resolve(within(base, arg), (*parents, path))
            if catalog is None:
                raise ValueError(f"No hay catálogo para {arg}")
            return catalog.value(arg)
        return TOKEN.sub(replace, read(path))
    result = resolve(within(ROOT, page["template"]))
    if re.search(r"@@(?:INCLUDE|DATA|VALUE):", result):
        raise ValueError(f"Token sin resolver: {page['id']}")
    return result.encode("utf-8")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verificar sin escribir")
    parser.add_argument("--page", help="Generar o verificar una sola página por identificador")
    args = parser.parse_args()
    cfg = json.loads(read(ROOT / "src" / "paginas.json"))
    chosen = [p for p in cfg["pages"] if args.page is None or p["id"] == args.page]
    if not chosen:
        parser.error(f"Página desconocida: {args.page}")
    errors = False
    for page in chosen:
        result = render(page)
        out = within(ROOT, page["output"])
        if args.check:
            if not out.exists() or out.read_bytes() != result:
                print(f"DESACTUALIZADO: {page['output']}", file=sys.stderr)
                errors = True
            else:
                print(f"OK idéntico: {page['output']}")
        else:
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(result)
            print(f"Generado: {page['output']}")
    return int(errors)

if __name__ == "__main__":
    sys.exit(main())
