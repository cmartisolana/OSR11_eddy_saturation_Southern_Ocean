"""Supplement Fig. S5: height of the energetic pathway and sea level of the ACC band, Product 1, 2001-2025.

ADT at the half-power point, mean anomaly over the 1826 retained tracks (outputs/x7/x7_tracks.npz; trend adt_hp of
outputs/x7/x7_trends.csv), monthly and 12-month running mean, with the ACC-band mean ADT (outputs/x1/x1_band_adt.npy); implied
displacement of a fixed contour across the median gradient from outputs/x7/x7_implied_shift.csv (circumpolar).
Usage: python figures/figS5_pathway_height.py [outputs dir] [figure dir]   (defaults: $OSR11_OUTPUTS, rendered/)
"""
import _sifig as F
import numpy as np, pandas as pd

S, C, plt, OUT, FIGD = F.S, F.C, F.plt, F.OUT, F.FIGD
X7 = OUT / "x7"; Z = np.load(X7 / "x7_tracks.npz"); TR = pd.read_csv(X7 / "x7_trends.csv"); TR = TR[TR.region == "circumpolar"].set_index("series")
IMP = pd.read_csv(X7 / "x7_implied_shift.csv").set_index("region").loc["circumpolar"]; band = 100 * np.load(OUT / "x1" / "x1_band_adt.npy")
LSD = (0, (3.0, 1.6))
t = 2001 + (np.arange(300) + 0.5) / 12; tc = t.mean()


def series(a):
    return np.nanmean(a - np.nanmean(a, 0), 1)


CA = C["vel"]
YC, HC = 8.5, 40.0
H = YC + HC + 7.7
fig = S.figure(S.W2, H)
ax = S.axmm(fig, 16, YC, 112, HC)
y = series(Z["adt_hp"]) * 100; r = TR.loc["adt_hp"]
ax.plot(t, y, color=CA, lw=S.LW["raw"], alpha=0.5, label="_")
ax.plot(t, S.runfull(y), color=CA, lw=S.LW["smooth"] + 0.1, label="ADT at the half-power point (12-month running mean)")
S.trend_line(ax, 2001, 2026, tc, 0.0, r.slope / 10, r.lo / 10, r.hi / 10, r.p, CA, wedge=True)
yb = band - band.mean(); ax.plot(t, S.runfull(yb), color="#222222", lw=0.8, ls=LSD, label="ACC-band mean ADT (12-month running mean)")
ax.text(2026.7, 4.0, S.um(f"{r.slope:+.1f} cm per decade\n({r.lo:+.1f} to {r.hi:+.1f}), {S.fp(r.p)}"), color=CA, fontsize=F.FS, ha="left",
        va="center", linespacing=1.15, clip_on=False)
ax.text(2026.7, -3.0, S.um(f"implied displacement\nof a fixed contour across\nthe median gradient\n({IMP.median_grad_cm_per_10km:.1f} cm per 10 km):\n"
                           f"{IMP.implied_contour_shift_km_per_decade:+.1f} km per decade"), color="#222222", fontsize=F.FS, ha="left", va="center",
        linespacing=1.2, clip_on=False)
ax.legend(loc="upper left", frameon=False, handlelength=2.2)
ax.set_ylabel("ADT anomaly (cm)"); ax.set_ylim(-9, 9); S.zero(ax); S.yticks_minus(ax); S.ts_axis(ax, 2000.8, 2026.2)
S.letter(fig, 2, YC + HC + 4.5, "", f"Height of the energetic pathway ({Z['lat_hp'].shape[1]} tracks) and sea level of the ACC band")
F.check(fig); S.save(fig, FIGD, "FigureS5"); plt.close(fig)
print(f"S5 ADT at half-power point: {r.slope:+.2f} [{r.lo:+.2f}, {r.hi:+.2f}] cm per decade, p = {r.p:.3f}; tracks {Z['lat_hp'].shape[1]}; "
      f"median gradient {IMP.median_grad_cm_per_10km:.2f} cm per 10 km; implied {IMP.implied_contour_shift_km_per_decade:+.2f} km per decade")
