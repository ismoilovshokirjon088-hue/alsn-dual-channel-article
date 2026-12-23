# Dual-channel ALSN article: figures, scripts and data

Figures and the evaluation scripts for the article "A Dual-Channel Rail and Radio Architecture for
Verifying Cab Signal Codes" (MDPI *Network*, in preparation).

All ten figures are drawn in Python as vector graphics (SVG, PDF) with a 600 dpi PNG copy, at the MDPI
full-page width of 18.46 cm, with no text smaller than 8 pt.

## Layout

```
src/                     one script per figure (fig_net_f1.py ... fig_net_f10.py, fig_net_f8_f9.py)
                         svglib.py, fig_cases.py, fig_flow_visual.py: shared drawing helpers
network-article/figures  outputs, captions.md, sim_topology.json
network-article/data     LTE-R delay samples and the values behind Figs. 7–9
```

## Reproduce

```bash
pip install -r requirements.txt     # also needs the Carlito font (fonts-crosextra-carlito)
cd src
python3 fig_net_f1.py               # and so on for each figure
```

## Data sources

| Figure | Source |
|---|---|
| 2, 6 | line and topology data of the ALSN demonstrator (alsn-radio-double-track-sim, commit 61474a0), dumped to `sim_topology.json` |
| 7 | LTE-R: delay samples of the authors' published model (Network 2026, 6, 119; repository lte-r-simulation, commit 6b962a4). GSM-R: SUBSET-093 v2.3.0. FRMCS: 3GPP TS 22.289, Table 5.2.2-1. DMR: ETSI TS 102 361 frame timing |
| 8 | GSM-R: SUBSET-093 v2.3.0; LTE-R: model parameters of the same published model |
| 9 | one code cycle (1.6 s KPTSh-5, 1.86 s KPTSh-7) plus the radio uplink bounds used in Fig. 7 |
| 10 | rows copied from the demonstrator's dispatcher screens |

Only values that a source states are drawn; no delay distribution is assumed for GSM-R, FRMCS or DMR.
