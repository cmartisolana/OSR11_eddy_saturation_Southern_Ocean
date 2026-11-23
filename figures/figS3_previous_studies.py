"""Supplement Fig. S3: comparison with previous studies (rows chosen in the Supplement text, Sect. S3).

Marker semantics are stated once in the legend at the top: black diamond = published value with its interval where given;
colour = this study over the overlap with the published period; light colour = this study over 2001-2025; circle/solid =
Product 1, square/dashed = Product 4; open = p >= 0.05.
Values: outputs/m1/m1_previous_studies.csv (scripts 05k_previous_studies.py).
  a  EKE trends in % per decade: Hogg et al. (2015) Indian and Pacific boxes.
  b  EKE trend in cm2 s-2 per decade: Zhang et al. (2021), 180-150 W sector (ours: between the mean SAF and PF).
  c  Half-power latitude trends in km per decade (positive northward): Chambers (2018), 90-170 E and 160-90 W.
Usage: python figures/figS3_previous_studies.py [outputs dir] [figure dir]   (defaults: $OSR11_OUTPUTS, rendered/)
"""
import _sifig as F
import numpy as np, pandas as pd
import matplotlib.transforms as mtrans
from matplotlib.lines import Line2D

S, Q, C, plt, OUT, FIGD = F.S, F.Q, F.C, F.plt, F.OUT, F.FIGD
T = pd.read_csv(OUT / "m1" / "m1_previous_studies.csv")
LIGHT = {C["eke"]: "#8FD6C2", C["pos"]: "#D3A9C8", C["grey"]: "#BDBDBD"}
PUB = "#111111"
MS_PUB, MS_OUR = 3.2, 3.2


def get(study, region, series, period):
    r = T[(T.study == study) & (T.region == region) & (T.our_series == series) & (T.our_period == period)]
    assert len(r) == 1, (study, region, series, period, len(r))
    return r.iloc[0]


NCLIP = [0]


def seg(ax, lo, hi, y, col, ls, xl):
    """interval clipped to the axis, with an arrow head where clipped"""
    a, b = max(lo, xl[0]), min(hi, xl[1])
    ax.plot([a, b], [y, y], color=col, lw=0.8, ls=ls, solid_capstyle="butt", zorder=2)
    for end, cl, d in ((lo, a, -1), (hi, b, 1)):
        if end != cl:
            NCLIP[0] += 1
            ax.annotate("", xy=(cl, y), xytext=(cl - d * 0.04 * (xl[1] - xl[0]), y),
                        arrowprops=dict(arrowstyle="-|>", lw=0.6, color=col, mutation_scale=4, shrinkA=0, shrinkB=0), zorder=2)


def panel(fig, ax, groups, xl, xlabel, xticks, dodge=0.17, lab_x=3.0):
    """groups: [(line 1, line 2, published row, [(colour, prod, row), ...])], top first; labels in the figure label column"""
    ys = -np.arange(len(groups), dtype=float)
    tr = mtrans.blended_transform_factory(fig.transFigure, ax.transData)
    for (l1, l2, pub, ent), y in zip(groups, ys):
        n = len(ent) + 1; off = lambda i: y + ((n - 1) / 2 - i) * dodge   # noqa: E731
        yp = off(0)
        if np.isfinite(pub.published_lo):
            seg(ax, pub.published_lo, pub.published_hi, yp, PUB, "-", xl)
        ax.plot(pub.published_value, yp, "D", color=PUB, ms=MS_PUB, zorder=3)
        for i, (col, pk, r) in enumerate(ent, start=1):
            yy = off(i); st = Q.PROD[pk]
            seg(ax, r.our_lo, r.our_hi, yy, col, st["ls"], xl)
            sg = S.sigp(r.p)
            ax.plot(r.our_value, yy, st["marker"], color=col, mfc=col if sg else "white", mec=col, mew=0.8, ms=MS_OUR, zorder=3)
        ax.text(lab_x / S.W2, y + 0.04, l1, transform=tr, ha="left", va="bottom", fontsize=F.FS, color="#222222")
        ax.text(lab_x / S.W2, y - 0.04, S.um(l2), transform=tr, ha="left", va="top", fontsize=F.FS, color=F.GREY_TXT)
    for y in ys[:-1]:
        ax.axhline(y - 0.5, color=C["light"], lw=0.5, zorder=0)
    ax.axvline(0, color="#9A9A9A", lw=0.5, zorder=0)
    ax.set_yticks([]); ax.spines["left"].set_visible(False); ax.set_ylim(ys[-1] - 0.5, ys[0] + 0.5)
    ax.set_xlim(*xl); ax.set_xticks(xticks); ax.set_xlabel(xlabel); S.xticks_minus(ax)
    return ys


def eke_entries(study, region, matched, prods=("P1", "P4"), col=C["eke"]):
    e = []
    for per, c in ((matched, col), ("2001-2025", LIGHT[col])):
        for pk in prods:
            e.append((c, pk, get(study, region, Q.PROD[pk]["name"].split(" (")[0], per)))
    return e


HO, MM, BL, ZH = "Hogg et al. (2015)", "Martinez-Moreno et al. (2021)", "Barcelo-Llull et al. (2025)", "Zhang et al. (2021)"
RI, RP = "Indian box 40-150E, 57-44S", "Pacific box 150E-72W, 62-48S"
RM = "ACC region (their mask: 35-60S without boundary currents and gyres); ours: 35-65S area integral, not their ACC-region mask"
RB = "high-EKE regions (global, 5 % of ocean area); ours: ACC band (not the same region)"
ZI, ZP, ZS = "Hogg Indian box 40-150E, 57-44S", "Hogg Pacific box 150E-72W, 62-40S (as published by Zhang et al. 2021, p. 11)", "30 deg sector 180-150W (ours: between mean SAF and PF)"
CH, GI = "Chambers (2018)", "Gille (2014), after Sokolov and Rintoul (2009)"
HP, CT = "Product 1, half-power latitude", "Product 1, fixed ADT contour"

ga = [("Hogg et al. (2015), Indian box", "1993–2012 · ours 2001–2012", get(HO, RI, "Product 1", "2001-2012"), eke_entries(HO, RI, "2001-2012")),
      ("Hogg et al. (2015), Pacific box", "1993–2012 · ours 2001–2012", get(HO, RP, "Product 1", "2001-2012"), eke_entries(HO, RP, "2001-2012"))]

gb = [("Zhang et al. (2021), 180–150°W", "1993–2019 · ours 2001–2019, between the fronts", get(ZH, ZS, "Product 1", "2001-2019"), eke_entries(ZH, ZS, "2001-2019", prods=("P1",)))]


def pe(study, region, matched, series=HP, col=C["pos"]):
    e = []
    if matched:
        e.append((col, "P1", get(study, region, series, matched)))
    e.append((LIGHT[col], "P1", get(study, region, series, "2001-2025")))
    return e


gc = [("Chambers (2018), 90–170°E", "1993–2016 · ours 2001–2016", get(CH, "90-170E", HP, "2001-2016"), pe(CH, "90-170E", "2001-2016")),
      ("Chambers (2018), 160–90°W", "1993–2016 · ours 2001–2016", get(CH, "160-90W (200-270E)", HP, "2001-2016"), pe(CH, "160-90W (200-270E)", "2001-2016"))]

# ---------------------------------------------------------------- geometry (mm)
TOP, GAB, GBC, BOT = 15.8, 14.17, 14.77, 8.6                    # top margin, gaps a-b and b-c, bottom margin (mm)
H = TOP + GAB + GBC + BOT + 10.0 * 2 + 9.0 * 3; AX0, AXW = 66.0, 100.0; GA, GB = 10.0, 9.0          # axes left/width; group heights
fig = S.figure(S.W2, H)
# top legend: marker semantics stated once
h = [Line2D([], [], ls="-", lw=0.8, marker="D", color=PUB, ms=MS_PUB, label="published value (its interval where given)"),
     Line2D([], [], ls="none", marker="o", color="#444444", mfc="white", mew=0.8, ms=MS_OUR, label="open: p ≥ 0.05"),
     Line2D([], [], ls="-", lw=0.8, marker="o", color=C["eke"], ms=MS_OUR, label="this study, overlap with the published period"),
     Line2D([], [], ls="-", lw=0.8, marker="o", color=LIGHT[C["eke"]], ms=MS_OUR, label="this study, 2001–2025 (light colour)"),
     Line2D([], [], ls=Q.PROD["P1"]["ls"], lw=0.8, marker="o", color="#444444", ms=MS_OUR, label="Product 1 (all-satellite)"),
     Line2D([], [], ls=Q.PROD["P4"]["ls"], lw=0.8, marker="s", color="#444444", ms=MS_OUR, label="Product 4 (two-satellite)")]
fig.legend(handles=h, loc="upper left", bbox_to_anchor=(2 / S.W2, (H - 1.5) / H), ncol=3, handlelength=2.4, columnspacing=1.6,
           labelspacing=0.45, borderaxespad=0)
# a ---------------------------------------------------------------- relative EKE trends
ya_top = H - TOP; ha = GA * len(ga)
ax = S.axmm(fig, AX0, ya_top - ha, AXW, ha)
panel(fig, ax, ga, (-30, 32), "EKE trend (% per decade)", [-30, -20, -10, 0, 10, 20, 30])
S.letter(fig, 2, ya_top + 2.5, "a", "EKE, relative trends")
# b ---------------------------------------------------------------- absolute EKE trends (Zhang et al. 2021)
yb_top = ya_top - ha - GAB; hb = GB * len(gb)
ax = S.axmm(fig, AX0, yb_top - hb, AXW, hb)
panel(fig, ax, gb, (-25, 35), "EKE trend (cm$^2$ s$^{−2}$ per decade)", [-20, -10, 0, 10, 20, 30])
S.letter(fig, 2, yb_top + 2.5, "b", "EKE, absolute trends")
# c ---------------------------------------------------------------- front position
yc_top = yb_top - hb - GBC; hc = GB * len(gc)
ax = S.axmm(fig, AX0, yc_top - hc, AXW, hc)
panel(fig, ax, gc, (-50, 55), "Trend (km per decade, positive northward)", [-40, -20, 0, 20, 40], dodge=0.2)
S.letter(fig, 2, yc_top + 2.5, "c", "Front position")
ax.legend(handles=[Line2D([], [], ls="-", lw=0.8, marker="o", color=C["pos"], ms=MS_OUR, label="half-power latitude"),
                   Line2D([], [], ls="-", lw=0.8, marker="o", color=C["grey"], ms=MS_OUR, label="fixed ADT contour")],
          loc="lower right", bbox_to_anchor=(1.0, 1.0 + 1.2 / hc), ncol=2, handlelength=2.0, columnspacing=1.4, borderaxespad=0)
F.check(fig); S.save(fig, FIGD, "FigureS3"); plt.close(fig)
print("S3 clipped interval ends:", NCLIP[0])
for nm, gg in (("a", ga), ("b", gb), ("c", gc)):
    for l1, l2, pub, ent in gg:
        print(f"S3{nm} {l1} | published {pub.published_value:+.1f}", "| ours:", ", ".join(f"{r.our_series.split(',')[0]} {r.our_period} {r.our_value:+.1f} [{r.our_lo:+.1f}, {r.our_hi:+.1f}] p={r.p:.3f}" for _, _, r in ent))
