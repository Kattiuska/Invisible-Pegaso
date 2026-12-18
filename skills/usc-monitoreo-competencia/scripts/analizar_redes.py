#!/usr/bin/env python3
"""Analiza publicaciones de Facebook, Instagram y TikTok desde un CSV.

Sirve para dos cosas:
  * Monitoreo de competencia: compara varias cuentas en la misma red.
  * Informe propio: resume el rendimiento de la cuenta de la unidad.

Uso:
  python3 analizar_redes.py publicaciones.csv --propia "@mi_cuenta,Mi Cuenta FB" \
      [--desde 2026-11-01] [--hasta 2026-11-30] [--salida informe.md]

Columnas del CSV (encabezado obligatorio; las marcadas con * son requeridas):
  fecha*        AAAA-MM-DD
  hora          HH:MM (opcional)
  red*          facebook | instagram | tiktok
  cuenta*       nombre o @usuario
  tipo*         reel, carrusel, foto, video, historia, texto, en_vivo...
  pilar         tema o pilar de contenido (opcional)
  reacciones    me gusta / reacciones
  comentarios
  compartidos
  guardados
  vistas        reproducciones (clave en TikTok y Reels)
  seguidores    seguidores de la cuenta al momento de registrar el dato
  url
  notas

Solo usa la biblioteca estándar de Python.
"""

from __future__ import annotations

import argparse
import csv
import statistics
import sys
from collections import defaultdict
from datetime import date, datetime

DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
NOMBRES = {"facebook": "Facebook", "instagram": "Instagram", "tiktok": "TikTok"}
REDES_VALIDAS = set(NOMBRES)
MIN_MUESTRA = 2  # publicaciones mínimas para opinar sobre un formato, día o pilar


def num(valor: str | None) -> float:
    if valor is None:
        return 0.0
    texto = str(valor).strip().replace(" ", "")
    if not texto:
        return 0.0
    # Acepta "1.2k", "3,4k", "1.5m" y separadores de miles.
    mult = 1.0
    if texto[-1].lower() == "k":
        mult, texto = 1_000.0, texto[:-1]
    elif texto[-1].lower() == "m":
        mult, texto = 1_000_000.0, texto[:-1]
    if "," in texto and "." in texto:
        texto = texto.replace(".", "").replace(",", ".")
    elif "," in texto:
        partes = texto.split(",")
        texto = texto.replace(",", ".") if len(partes[-1]) != 3 else texto.replace(",", "")
    try:
        return float(texto) * mult
    except ValueError:
        return 0.0


def leer(ruta: str, desde: date | None, hasta: date | None) -> tuple[list[dict], list[str]]:
    filas, avisos = [], []
    with open(ruta, newline="", encoding="utf-8-sig") as f:
        lector = csv.DictReader(f)
        faltan = {"fecha", "red", "cuenta", "tipo"} - set(lector.fieldnames or [])
        if faltan:
            sys.exit(f"Faltan columnas obligatorias en el CSV: {', '.join(sorted(faltan))}")
        for i, fila in enumerate(lector, start=2):
            try:
                fecha = datetime.strptime(fila["fecha"].strip(), "%Y-%m-%d").date()
            except ValueError:
                avisos.append(f"Fila {i}: fecha inválida '{fila['fecha']}', se omitió.")
                continue
            if (desde and fecha < desde) or (hasta and fecha > hasta):
                continue
            red = fila["red"].strip().lower()
            if red not in REDES_VALIDAS:
                avisos.append(f"Fila {i}: red '{fila['red']}' no reconocida, se omitió.")
                continue
            interacciones = sum(
                num(fila.get(c)) for c in ("reacciones", "comentarios", "compartidos", "guardados")
            )
            filas.append(
                {
                    "fecha": fecha,
                    "hora": (fila.get("hora") or "").strip(),
                    "red": red,
                    "cuenta": fila["cuenta"].strip(),
                    "tipo": (fila["tipo"] or "sin tipo").strip().lower(),
                    "pilar": (fila.get("pilar") or "").strip(),
                    "interacciones": interacciones,
                    "comentarios": num(fila.get("comentarios")),
                    "compartidos": num(fila.get("compartidos")),
                    "vistas": num(fila.get("vistas")),
                    "seguidores": num(fila.get("seguidores")),
                    "url": (fila.get("url") or "").strip(),
                }
            )
    return filas, avisos


def dec(x: float, d: int = 1) -> str:
    return f"{x:.{d}f}".replace(".", ",")


def pct(x: float | None) -> str:
    return "n/d" if x is None else f"{dec(x, 2)} %"


def entero(x: float) -> str:
    return f"{x:,.0f}".replace(",", ".")


def media(valores: list[float]) -> float | None:
    return statistics.mean(valores) if valores else None


def er_seguidores(p: dict) -> float | None:
    return p["interacciones"] / p["seguidores"] * 100 if p["seguidores"] > 0 else None


def er_vistas(p: dict) -> float | None:
    return p["interacciones"] / p["vistas"] * 100 if p["vistas"] > 0 else None


def mejor_grupo(posts: list[dict], clave) -> str:
    grupos: dict[str, list[float]] = defaultdict(list)
    for p in posts:
        k = clave(p)
        if k:
            grupos[k].append(p["interacciones"])
    validos = {k: statistics.mean(v) for k, v in grupos.items() if len(v) >= MIN_MUESTRA}
    if not validos:
        return "muestra insuficiente"
    k = max(validos, key=validos.get)
    return f"{k} ({entero(validos[k])} interacciones prom., n={len(grupos[k])})"


def resumen_cuenta(posts: list[dict], semanas: float) -> dict:
    inter = [p["interacciones"] for p in posts]
    seg = max((p["seguidores"] for p in posts), default=0)
    ers = [e for e in (er_seguidores(p) for p in posts) if e is not None]
    erv = [e for e in (er_vistas(p) for p in posts) if e is not None]
    vistas = [p["vistas"] for p in posts if p["vistas"] > 0]
    return {
        "n": len(posts),
        "por_semana": len(posts) / semanas if semanas else float(len(posts)),
        "seguidores": seg,
        "inter_prom": statistics.mean(inter) if inter else 0.0,
        "inter_med": statistics.median(inter) if inter else 0.0,
        "er_seg": media(ers),
        "er_vis": media(erv),
        "vistas_prom": media(vistas),
        "conversacion": (
            sum(p["comentarios"] + p["compartidos"] for p in posts) / sum(inter) * 100
            if sum(inter) > 0
            else None
        ),
        "formato": mejor_grupo(posts, lambda p: p["tipo"]),
        "dia": mejor_grupo(posts, lambda p: DIAS[p["fecha"].weekday()]),
        "pilar": mejor_grupo(posts, lambda p: p["pilar"]),
        "top": sorted(posts, key=lambda p: p["interacciones"], reverse=True)[:3],
    }


def informe(filas: list[dict], propia: str | None, avisos: list[str]) -> str:
    if not filas:
        return "# Análisis de redes\n\nNo hay publicaciones en el periodo indicado.\n"

    inicio = min(p["fecha"] for p in filas)
    fin = max(p["fecha"] for p in filas)
    semanas = max(((fin - inicio).days + 1) / 7, 1 / 7)
    propias_n = {n.strip().lower().lstrip("@") for n in propia.split(",")} if propia else set()

    def es_propia(cuenta: str) -> bool:
        return cuenta.lower().lstrip("@") in propias_n

    out = [
        "# Análisis de redes sociales",
        "",
        f"**Periodo analizado:** {inicio:%d/%m/%Y} al {fin:%d/%m/%Y} ({dec(semanas)} semanas)  ",
        f"**Publicaciones registradas:** {len(filas)}  ",
        f"**Cuenta propia:** {propia or 'no indicada'}",
        "",
        "> ER por seguidores = (reacciones + comentarios + compartidos + guardados) / seguidores × 100.",
        "> ER por vistas = mismas interacciones / vistas × 100 (la métrica justa para TikTok y Reels).",
        "> Conversación = % de interacciones que son comentarios o compartidos (señal de contenido que mueve).",
        f"> Los mejores formatos, días y pilares solo se calculan con al menos {MIN_MUESTRA} publicaciones.",
        "",
    ]

    por_red: dict[str, dict[str, list[dict]]] = defaultdict(lambda: defaultdict(list))
    for p in filas:
        por_red[p["red"]][p["cuenta"]].append(p)

    for red in ("instagram", "facebook", "tiktok"):
        if red not in por_red:
            continue
        cuentas = por_red[red]
        res = {c: resumen_cuenta(ps, semanas) for c, ps in cuentas.items()}
        out += [f"## {NOMBRES[red]}", ""]
        out += [
            "| Cuenta | Seguidores | Publ. | Publ./sem | Interacc. prom. | Mediana | ER seguidores | ER vistas | Vistas prom. | Conversación |",
            "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
        ]
        orden = sorted(res, key=lambda c: res[c]["inter_prom"], reverse=True)
        for c in orden:
            r = res[c]
            marca = " **(propia)**" if es_propia(c) else ""
            out.append(
                f"| {c}{marca} | {entero(r['seguidores']) if r['seguidores'] else 'n/d'} | {r['n']} | "
                f"{dec(r['por_semana'])} | {entero(r['inter_prom'])} | {entero(r['inter_med'])} | "
                f"{pct(r['er_seg'])} | {pct(r['er_vis'])} | "
                f"{entero(r['vistas_prom']) if r['vistas_prom'] else 'n/d'} | {pct(r['conversacion'])} |"
            )
        out.append("")

        # Benchmark interno: mediana de las cuentas que no son la propia.
        ajenas = [c for c in res if not es_propia(c)]
        propias = [c for c in res if c not in ajenas]
        if ajenas:
            def mediana(campo):
                vals = [res[c][campo] for c in ajenas if res[c][campo] is not None]
                return statistics.median(vals) if vals else None

            bench = {k: mediana(k) for k in ("por_semana", "inter_prom", "er_seg", "er_vis")}
            out += [
                "**Benchmark (mediana de las otras cuentas):** "
                f"{dec(bench['por_semana'])} publ./sem · {entero(bench['inter_prom'])} interacciones prom. · "
                f"ER seguidores {pct(bench['er_seg'])} · ER vistas {pct(bench['er_vis'])}",
                "",
            ]
            for c in propias:
                r = res[c]
                comparaciones = []
                for campo, nombre in (
                    ("por_semana", "frecuencia"),
                    ("inter_prom", "interacciones promedio"),
                    ("er_seg", "ER por seguidores"),
                    ("er_vis", "ER por vistas"),
                ):
                    if r[campo] is None or not bench[campo]:
                        continue
                    dif = (r[campo] - bench[campo]) / bench[campo] * 100
                    signo = "por encima" if dif >= 0 else "por debajo"
                    comparaciones.append(f"{nombre}: {abs(dif):.0f} % {signo}")
                if comparaciones:
                    out += [f"**{c} frente al benchmark:** " + "; ".join(comparaciones) + ".", ""]

        out += ["### Qué le funciona a cada cuenta", ""]
        for c in orden:
            r = res[c]
            out += [
                f"**{c}**",
                f"- Mejor formato: {r['formato']}",
                f"- Mejor día: {r['dia']}",
                f"- Mejor pilar o tema: {r['pilar']}",
                "- Publicaciones con más interacciones:",
            ]
            for p in r["top"]:
                enlace = f" — {p['url']}" if p["url"] else ""
                out.append(
                    f"  - {p['fecha']:%d/%m} · {p['tipo']} · {entero(p['interacciones'])} interacciones{enlace}"
                )
            out.append("")

    if avisos:
        out += ["## Avisos de datos", ""] + [f"- {a}" for a in avisos] + [""]
    out += [
        "## Lectura",
        "",
        "_Completa aquí la interpretación: qué patrones se repiten, qué oportunidades no está "
        "aprovechando nadie y qué tres acciones probar en las próximas cuatro semanas._",
        "",
    ]
    return "\n".join(out)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv", help="Ruta del CSV de publicaciones")
    ap.add_argument(
        "--propia",
        help="Cuenta(s) propia(s) tal como aparecen en el CSV, separadas por coma "
        '(ej.: "@cultura_uni,Cultura Uni")',
    )
    ap.add_argument("--desde", type=date.fromisoformat, help="Fecha inicial AAAA-MM-DD")
    ap.add_argument("--hasta", type=date.fromisoformat, help="Fecha final AAAA-MM-DD")
    ap.add_argument("--salida", help="Archivo .md de salida (por defecto, pantalla)")
    args = ap.parse_args()

    filas, avisos = leer(args.csv, args.desde, args.hasta)
    texto = informe(filas, args.propia, avisos)
    if args.salida:
        with open(args.salida, "w", encoding="utf-8") as f:
            f.write(texto)
        print(f"Informe guardado en {args.salida}")
    else:
        print(texto)


if __name__ == "__main__":
    main()
