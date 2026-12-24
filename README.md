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
network-article/data     LTE-R delay samples and the values behind Figures 8–10
```

## Reproduce

```bash
pip install -r requirements.txt     # also needs the Carlito font (fonts-crosextra-carlito)
cd src
python3 fig_net_f1.py               # and so on for each figure
```

## Figure numbers

File names keep the numbers of the first draft. In the manuscript the figures are numbered as follows
(captions in `network-article/figures/captions.md`):

| Manuscript | File | Script |
|---|---|---|
| Figure 1 | Fig1_problem_solution_en | fig_net_f1.py |
| Figure 2 | Fig2_architecture_en | fig_net_f2.py |
| Figure 3 | Fig10_dispatcher_en | fig_net_f10.py |
| Figure 4 | Fig3_sensors_en | fig_net_f3.py |
| Figure 5 | Fig4_cab_states_en | fig_net_f4.py |
| Figure 6 | Fig5_message_sequence_en | fig_net_f5.py |
| Figure 7 | Fig6_line_overview_en | fig_net_f6.py |
| Figure 8 | Fig7_k2_delay_en | fig_net_f7.py |
| Figure 9 | Fig8_k2_interruptions_en | fig_net_f8_f9.py |
| Figure 10 | Fig9_detection_time_en | fig_net_f8_f9.py |

## Data sources (manuscript numbering)

| Figure | Source |
|---|---|
| 2, 7 | line and topology data of the ALSN demonstrator (alsn-radio-double-track-sim, commit 61474a0), dumped to `sim_topology.json`, including the light signals of Figure 2 |
| 3 | rows copied from the demonstrator's dispatcher screens |
| 8 | LTE-R: delay samples of the authors' published model (Network 2026, 6, 119; repository lte-r-simulation, commit 6b962a4). GSM-R: SUBSET-093 Issue 2.3.0. FRMCS: 3GPP TS 22.289 V18.0.1, Table 5.2.2-1. DMR: ETSI TS 102 361-1 V2.6.1 frame timing |
| 9 | GSM-R: SUBSET-093 Issue 2.3.0; LTE-R: model parameters of the same published model |
| 10 | one code cycle (1.6 s KPTSh-5, 1.86 s KPTSh-7) plus the radio uplink bounds used in Figure 8 |

Only values that a source states are drawn; no delay distribution is assumed for GSM-R, FRMCS or DMR.
