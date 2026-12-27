# Blood demos

Two programs written in Blood and compiled to WebAssembly.

Try them here: https://njdevpro.github.io/Fast-Multipole-Method/

Created by Claude code.

## Run

Extract the whole zip, then double-click `index.html`. Nothing to install, no network needed.

## Contents

| File or folder | What it is |
|---|---|
| `fmm-galaxies.html` | 2D gravity (force falls off as 1/r), Fast Multipole Method |
| `mandelbrot.html` | Mandelbrot explorer |
| `galaxy/`, `mandelbrot/` | Blood source, tests and page template for each |
| `build.py` | Rebuilds both HTML pages from the source |

## Change and rebuild (optional)

You need Blood (built here with 0.0.25), Python 3 and LLVM (Clang and `wasm-ld`).

    cd galaxy
    blood test
    cd ..
    python build.py

Running the pages has been tested in Chrome on Linux. Rebuilding has been tested on Linux only, not on Windows.
Blood is pre-alpha: newer versions may not compile this source unchanged.
