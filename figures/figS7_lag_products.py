"""Supplement Fig. S7: lagged correlation of KE and EKE (ACC band + 100 km) with the wind stress, wind leading 0-36 months,
Product 1 (all-satellite, 1/8 deg) and Product 4 (two-satellite climate product, 1/4 deg), 2001-2025.

Source: outputs/p4/p4_lagcorr.csv; maxima marked, filled where the family-wise p over the 37 lags is < 0.05
(outputs/p4/p4_lagcorr_summary.csv).
Conventions: Product 1 circles / solid, Product 4 squares / dashed; filled p < 0.05, open p >= 0.05; colours by quantity.
Usage: python figures/figS7_lag_products.py [outputs dir] [figure dir]   (defaults: $OSR11_OUTPUTS, rendered/)
"""
import _sifig as F
import numpy as np, pandas as pd
from matplotlib.lines import Line2D

S, Q, C, plt, OUT, FIGD = F.S, F.Q, F.C, F.plt, F.OUT, F.FIGD
P4D = OUT / "p4"   # Product 4 diagnostics (scripts/06_product4/)
MS = 3.0
LS = {k: Q.PROD[k]["ls"] for k in ("P1", "P4")}
MK = {k: Q.PROD[k]["marker"] for k in ("P1", "P4")}
W, H = 82.1, 67.83
fig = S.figure(W, H)

# ---------------------------------------------------------------- top legend (products, significance, quantities)
h1 = [Line2D([], [], ls=LS[k], lw=0.8, marker=MK[k], color="#222222", ms=MS, label=Q.PROD[k]["name"]) for k in ("P1", "P4")]
h1 += [Line2D([], [], ls="none", marker="o", color="#555555", ms=MS, label="filled: p < 0.05"),
       Line2D([], [], ls="none", marker="o", color="#555555", mfc="white", mew=0.8, ms=MS, label="open: p ≥ 0.05")]
h2 = [Line2D([], [], color=C["ke"], lw=1.2, label="KE"), Line2D([], [], color=C["eke"], lw=1.2, label="EKE")]
fig.legend(handles=h1 + h2, loc="upper left", bbox_to_anchor=(2 / W, (H - 0.8) / H), ncol=3, handlelength=2.4,
           columnspacing=1.6, fontsize=F.FS)

# ---------------------------------------------------------------- lagged correlation
YE, HE = 11, 40
LC = pd.read_csv(P4D / "p4_lagcorr.csv"); LSUM = pd.read_csv(P4D / "p4_lagcorr_summary.csv")
ax = S.axmm(fig, 12.6, YE, 36, HE)
for v, col in (("KE", C["ke"]), ("EKE", C["eke"])):
    for k in ("P1", "P4"):
        d = LC[(LC["product"] == k) & (LC.series == v)].sort_values("lag_months")
        ax.plot(d.lag_months, d.r, color=col, ls=LS[k], lw=0.9, zorder=3)
        s = LSUM[(LSUM["product"] == k) & (LSUM.series == v)].iloc[0]
        assert abs(d.r.max() - s.r_max) < 1e-12 and int(d.lag_months.values[np.argmax(d.r.values)]) == s.lag_max
        sg = S.sigp(s.p_fw)
        ax.plot(s.lag_max, s.r_max, MK[k], color=col, mfc=col if sg else "white", mec=col, mew=0.8, ms=MS, zorder=4)
        print(f"S7 {v} {k}: r_max {s.r_max:.3f} at {s.lag_max} months, family-wise p {s.p_fw:.4f}, pointwise p {s.p_pt_max:.4f}")
S.zero(ax); ax.set_xlim(0, 36); ax.set_xticks([0, 12, 24, 36]); ax.set_ylim(-0.3, 0.7); ax.set_yticks([-0.2, 0, 0.2, 0.4, 0.6])
S.yticks_minus(ax); ax.set_xlabel("Lag (months, wind leading)"); ax.set_ylabel("r with wind stress")
S.letter(fig, 2, YE + HE + 3.5, "", "Lagged correlation with wind", gap=3.26)

F.check(fig)
S.save(fig, FIGD, "FigureS7"); plt.close(fig)
