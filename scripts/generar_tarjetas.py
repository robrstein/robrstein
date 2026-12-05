"""Genera las tarjetas SVG (tema oscuro) de la sección Proyectos y reescribe esa sección del README.
Uso: python scripts/generar_tarjetas.py   (desde la raíz del repo)"""
import html, os, re, textwrap

GH = "https://github.com/robrstein/"
P = [
 dict(id="antudrive-lite", name="antudrive-lite", cat="APP MÓVIL", acc=("#22c55e", "#06b6d4"),
      desc="App de conducción inteligente.",
      tech=["Dart", "Kotlin", "Swift", "C++"],
      links=[("🔗 Repositorio", GH+"antudrive-lite"),
             ("▶️ Google Play", "https://play.google.com/store/apps/details?id=com.antutech.antudrive_lite&hl=es_CL")]),
 dict(id="pillanTrack", name="pillanTrack", cat="FINTECH", acc=("#a855f7", "#ec4899"),
      desc="App financiera que permite a los usuarios consultar sus portafolios y fondos de inversión de manera segura.",
      tech=["Python", "FastAPI", "Oracle", "Flutter"],
      links=[("🔗 Repositorio", GH+"pillanTrack")]),
 dict(id="wenuRoute", name="wenuRoute", cat="ANÁLISIS DE CÓDIGO", acc=("#06b6d4", "#3b82f6"),
      desc="Herramienta multiplataforma de análisis de código que actúa como guía visual para desarrolladores: muestra las rutas de ejecución de un proyecto como un grafo interactivo navegable.",
      tech=[],
      links=[("🔗 Repositorio", GH+"wenuRoute")]),
 dict(id="dbmlStudio", name="dbmlStudio", cat="BASES DE DATOS", acc=("#3b82f6", "#6366f1"),
      desc="Editor y visualizador de diagramas de bases de datos en un único archivo HTML. Escribes en texto plano a la izquierda y el diagrama se renderiza en tiempo real a la derecha, con layouts automáticos, exportación y soporte táctil.",
      tech=["DBML", "UML", "DFD", "HTML"],
      links=[("🔗 Repositorio", GH+"database-dbml-studio")]),
 dict(id="mmdGanttStudio", name="mmdGanttStudio", cat="GESTIÓN DE PROYECTOS", acc=("#f59e0b", "#ef4444"),
      desc="Visor y editor de diagramas de Gantt en sintaxis Mermaid, con un gantt general y múltiples subproyectos de detalle. Todo en el navegador, sin backend ni build step.",
      tech=["Mermaid", "HTML"],
      links=[("🔗 Repositorio", GH+"mmd-gantt-sutdio")]),
 dict(id="powerbee-backup", name="PowerBee Backup", cat="RESPALDO", acc=("#f97316", "#eab308"),
      desc="Respaldo lógico de esquemas Oracle Autonomous Database a scripts SQL restaurables, con visor web sin servidor, consola SQL y copia automática en Cloudflare R2 coordinada entre varias VM.",
      tech=["Python", "Oracle", "PL/SQL", "R2"],
      links=[("🔗 Repositorio", GH+"PowerBee-Backup")]),
 dict(id="siimulator", name="Siimulator", cat="SANDBOX SII", acc=("#0ea5e9", "#6366f1"),
      desc="El SII de Chile simulado para probar software propio de facturación electrónica antes de tener certificado o folios reales: mismas rutas, formatos y estados, con RUT y kits de prueba.",
      tech=["C# .NET", "ASP.NET Core", "XMLDSig", "SOAP"],
      links=[("🔗 Repositorio", GH+"siimulator"), ("🌐 Sitio", "https://siimulator.powerbeetech.cl")]),
 dict(id="dte-developers", name="dte-developers", cat="DOCUMENTACIÓN", acc=("#14b8a6", "#22c55e"),
      desc="Sitio para desarrolladores de la API de PowerBee DTE: guía de integración con ejemplos en Node.js, Python y C#, referencia OpenAPI, casos de prueba con claves de sandbox y llms.txt para asistentes de IA.",
      tech=["TypeScript", "Vite", "OpenAPI", "Playwright"],
      links=[("🔗 Repositorio", GH+"dte-developers"), ("🌐 Sitio", "https://developers.powerbeetech.cl")]),
 dict(id="dte-mcp", name="dte-mcp", cat="MCP · IA", acc=("#ec4899", "#f43f5e"),
      desc="Servidor MCP para que asistentes de IA como Claude Code, Cursor o VS Code se integren con la API de PowerBee DTE en sandbox o prueben un core propio contra el Siimulator.",
      tech=["C# .NET", "ASP.NET Core", "MCP SDK", "Nginx"],
      links=[("🔗 Repositorio", GH+"dte-mcp"), ("🌐 Servidor MCP", "https://mcp.powerbeetech.cl/"),
             ("📖 Cómo conectarlo", "https://developers.powerbeetech.cl/integracion-ia/")]),
 dict(id="powerbee-vmm", name="PowerBee VMM", cat="MONITOREO · EDICIÓN COMUNITARIA", acc=("#f2b134", "#f97316"),
      desc="Monitor de escritorio para Windows que vigila tus VMs Linux por SSH en solo lectura, sin instalar nada en ellas, y también el equipo local. Mosaico tipo CCTV, alertas por umbrales y notificaciones.",
      tech=["Rust", "Tauri", "Svelte", "TypeScript"],
      links=[("🔗 Repositorio", GH+"PowerBeeVM-Monitor"), ("📦 Descargar", GH+"PowerBeeVM-Monitor/releases/latest")]),
]

W, H = 440, 244
def esc(s): return html.escape(s, quote=True)

def card(p):
    a, b = p["acc"]
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(p["name"] + ": " + p["desc"])}">',
         '<style>text{font-family:"Segoe UI",-apple-system,Helvetica,Arial,sans-serif}'
         '.t{font-size:19px;font-weight:700;fill:#e6edf3}.b{font-size:10.5px;font-weight:700;fill:#0d1117;letter-spacing:.4px}'
         '.d{font-size:13px;fill:#9da7b3}.c{font-size:11.5px;font-weight:600;fill:#c9d1d9}</style>',
         f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs>',
         f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="14" fill="#0d1117" stroke="#30363d"/>',
         f'<rect x="16" y="1" width="{W-32}" height="3" rx="1.5" fill="url(#g)"/>']
    bw = len(p["cat"]) * 7 + 18
    s.append(f'<rect x="20" y="22" width="{bw}" height="20" rx="10" fill="url(#g)"/><text class="b" x="29" y="36">{esc(p["cat"])}</text>')
    s.append(f'<text class="t" x="20" y="72">{esc(p["name"])}</text>')
    lines = textwrap.wrap(p["desc"], 54)[:5]
    y = 96
    for l in lines:
        s.append(f'<text class="d" x="20" y="{y}">{esc(l)}</text>'); y += 19
    x, py = 20, H - 42
    for t in p["tech"]:
        w = len(t) * 6.6 + 18
        s.append(f'<rect x="{x}" y="{py}" width="{w:.0f}" height="22" rx="11" fill="#161b22" stroke="#30363d"/>'
                 f'<text class="c" x="{x+9}" y="{py+15}">{esc(t)}</text>')
        x += w + 6
    s.append('</svg>')
    return '\n'.join(s)

def cell(p):
    alt = f'{p["name"]}: {p["desc"]}' + (f' Tecnologías: {", ".join(p["tech"])}.' if p["tech"] else '')
    img = f'<img src="docs/cards/{p["id"]}.svg" alt="{esc(alt)}" width="100%">'
    first = p["links"][0][1]
    row = ' · '.join(f'<a href="{esc(u)}">{esc(t)}</a>' for t, u in p["links"])
    return f'<td width="50%" valign="top">\n<a href="{esc(first)}">{img}</a><br>\n{row}\n</td>'

def main():
    os.makedirs("docs/cards", exist_ok=True)
    for p in P:
        open(f"docs/cards/{p['id']}.svg", "w", encoding="utf-8", newline="\n").write(card(p))
    rows = ['<table>']
    for i in range(0, len(P), 2):
        rows.append('<tr>\n' + '\n'.join(cell(p) for p in P[i:i+2]) + '\n</tr>')
    rows.append('</table>')
    sec = "## 🚀 Proyectos \n\n" + '\n'.join(rows) + "\n\n---\n\n"
    t = open("README.md", encoding="utf-8").read()
    a = t.index("## 🧪") if "## 🧪" in t else t.index("## 🚀 Proyectos")
    b = t.index("## 🔒 Proyectos Privados")
    open("README.md", "w", encoding="utf-8", newline="\n").write(t[:a] + sec + t[b:])

main()
