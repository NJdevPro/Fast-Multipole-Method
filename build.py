"""Rebuild both pages from their Blood source.  Usage: python build.py

Needs Python 3, `blood` on PATH, and Clang with wasm32 support plus wasm-ld (LLVM).
"""
import base64
import html
import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent
PROJECTS = [("mandelbrot", "mandel", "mandelbrot.html"), ("galaxy", "galaxy", "fmm-galaxies.html")]

for folder, package, page in PROJECTS:
    project = ROOT / folder
    subprocess.run(["blood", "build", f"{package}.main", "--target", "wasm32-unknown-unknown",
                    "--emit", "cdylib", "-o", f"{package}.wasm"], cwd=project, check=True)
    wasm = base64.b64encode((project / f"{package}.wasm").read_bytes()).decode()
    source = (project / "main.blood").read_text(encoding="utf-8")
    template = (project / "template.html").read_text(encoding="utf-8")
    result = template.replace("__SOURCE__", html.escape(source)).replace("__WASM__", wasm)
    (ROOT / page).write_text(result, encoding="utf-8")
    print("wrote", page)
