# Running the sections

Run from `spatialaim_env`.

```powershell
$E = "C:\Users\zi69hebi\AppData\Local\miniforge3\envs\spatialaim_env"
$env:PATH = "$E;$E\Library\mingw-w64\bin;$E\Library\usr\bin;$E\Library\bin;$E\Scripts;$E\bin;$env:PATH"
```

Every `make_excalidraw*.py` overwrites its drawing, hand edits included.

**02** (needs the Experiment 1 summary): `panels.py` → `make_excalidraw.py`, `make_excalidraw_s6.py`;
`text_numbers.py` for the numbers in the text.

**03** (from its folder): `00_perturb.py` → `01_run_robustness_experiments.ps1 -All` →
`02_make_figures.ps1 -All`.

**04**: `04_kidney_example/01_run_mappings.py --ann_key cell_ontology_relabel` (`--force` after
the dataset or the summary changed) → `04_kidney_example/02_panels.py` → `panels.py --mapper <m>`
→ `make_excalidraw.py --mapper <m>`; `text_numbers.py` for the numbers in the text.

**05**: screenshots need the GUI (`spatialaim gui --server_port 8503`) and
`chrome --headless=new --remote-debugging-port=9333 --user-data-dir=<tmp> about:blank`.
- Fig. 5: `screenshots.py`, `panels.py` → `make_excalidraw.py`
- S7/S8: `screenshots_s7.py`
- S9: `ablation_criteria/01_select.py` → `02_panels.py`
- S10: `analysis/test2_markers.py` → `panels_s10.py`
- S11: `analysis/nhood_level1.py` → `panels_s11.py`
- then `make_excalidraw_supp.py`
