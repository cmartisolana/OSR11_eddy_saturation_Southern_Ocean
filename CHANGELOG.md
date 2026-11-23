# Changelog

## v2.0.0 (2026-11-23) — final manuscript and Supplement

Version of the revised, final manuscript "Observational constraints on eddy saturation in the Antarctic Circumpolar Current"
and of its Supplement. The repository was rebuilt around the final analysis:

- `figures/`: one script per figure (Figs. 1–4, S1–S7); `rendered/`: the figures of the manuscript and the Supplement.
- `scripts/`: the pipeline from the data download to the processed outputs (00 extraction, 01 base fields, 02 circumpolar energy
  and energetic pathway, 03 Drake Passage, 04 wind and isopycnal slope, 05 statistics, 06 two-satellite product).
- `outputs/`: the processed outputs the figures and notebooks read, with `MANIFEST.csv` (producing script, checksums, figures
  that read each file). Figures and notebooks run without the raw data.
- `notebooks/`: four executed notebooks, one per part of the paper.
- `src/osr11/`: shared code (paths, parameters, trend tests, half-power detection, figure style); `tests/`.

Changes of method since the discussion paper (1.0.0-alpha): 2001–2025 all-satellite record with the two-satellite product as a
sensitivity test; energetic pathway tracked with a longitude-dependent half-power threshold and compared with fixed ADT
contours; Drake Passage section compared with the shipboard ADCP record of Gutierrez-Villanueva et al. (2023); isopycnal slope
from the Roemmich–Gilson Argo fields; lagged correlations and power-law exponents with respect to the wind stress; trend tests
with autoregressive surrogates.

Updated on 23 November 2026 (same version) to the figures of the final manuscript and Supplement:

- Fig. 1a: kinetic energy in an orange scale (was grey); the monthly half-power points drawn larger in purple so that they
  stay visible over it.
- Fig. 2a: the North Scotia Ridge (NSR) is labelled.
- Fig. 3c: the 95 % interval of the KE trend is drawn darker so that it is visible.
- Supplement figures renumbered and reduced to those of the final Supplement: S2 all-satellite and two-satellite products
  (`figS2_products.py`), S3 comparison with previous studies (`figS3_previous_studies.py`), S4 sensitivity of the half-power
  latitude to the threshold (`figS4_threshold_sensitivity.py`), S5 height of the energetic pathway (`figS5_pathway_height.py`),
  S6 position by longitude (`figS6_position_longitude.py`, was S7), S7 lagged correlation with the wind for both products
  (`figS7_lag_products.py`). The timing figure (old S2) and the occurrence maps (old S6a,b) are no longer in the Supplement and
  their scripts were removed; their outputs stay in `outputs/`.
- Notebooks, README, Makefile, tests, `docs/figure_inputs.json` and `outputs/MANIFEST.csv` updated to the new numbering; no
  output data changed. The archive DOI in `README.md` and `CITATION.cff` is now the concept DOI (all versions).

Earlier tags `v2.0.0` (2 and 17 November 2026, intermediate states) were replaced by this release.

## v1.0.0-alpha (2026-07-22)

Code of the discussion paper (sp-2026-11). Archived at https://doi.org/10.5281/zenodo.21485764.
