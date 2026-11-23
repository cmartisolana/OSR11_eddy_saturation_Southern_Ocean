"""Supplement Fig. S2: all-satellite (Product 1, 1/8 deg) and two-satellite (Product 4, climate product, 1/4 deg) altimetry,
2001-2025 (product comparisons live only in the Supplement).

Panels:
  a  ACC-band EKE and KE, 12-month running means in % of the 2001-2025 mean, both products; 2001-2017 and 2018-2025 means of the
     monthly EKE (black segments) and the increase of the late over the early mean (P1 +13 %, P4 +6 %).
     Source: outputs/a5/a5_series_{allsat,twosat}.csv (ACC_KE, ACC_EKE).
  b, c  EKE trend maps on 1-deg cells (10 x slope, cm2 s-2 per decade), Product 1 (outputs/a1/a1_maps_bc.nc, as main Fig. 3a) and
     Product 4 (outputs/p4/p4_eke_trend_map.nc), same projection and colour scale; mean SAF and PF, 3000 m isobath, sea ice.
     Pattern correlation r over the cells finite in both maps (asserted against outputs/p4/p4_summary.csv).
  d  KE and EKE trends of the ACC band and its sectors, % of the mean per decade (outputs/retest/retest_summary.csv, keys
     <allsat|twosat>|<region>_<KE|EKE>|2001-2025).
Conventions: Product 1 circles / solid, Product 4 squares / dashed; filled p < 0.05, open p >= 0.05; colours by quantity.
The lagged correlation with the wind for both products is Fig. S7 (figS7_lag_products.py).
Usage: python figures/figS2_products.py [outputs dir] [figure dir]   (defaults: $OSR11_OUTPUTS, rendered/)
"""
import _sifig as F
import numpy as np, pandas as pd, xarray as xr
from matplotlib.lines import Line2D

S, Q, C, plt, OUT, FIGD = F.S, F.Q, F.C, F.plt, F.OUT, F.FIGD
P = F.P
P4D = OUT / "p4"   # Product 4 diagnostics (scripts/06_product4/)
cartopy = F.cartopy_local()
import cartopy.crs as ccrs, cartopy.feature as cfeature  # noqa: E402
PC = ccrs.PlateCarree()
SUM = pd.read_csv(P4D / "p4_summary.csv").set_index("quantity")
PRINTED = []


def say(*a):
    s = " ".join(str(x) for x in a); PRINTED.append(s); print(s)


H = 174.25
fig = S.figure(S.W2, H)
MS = 3.0
LS = {k: Q.PROD[k]["ls"] for k in ("P1", "P4")}
MK = {k: Q.PROD[k]["marker"] for k in ("P1", "P4")}

# ---------------------------------------------------------------- top legend (products, significance, quantities)
h1 = [Line2D([], [], ls=LS[k], lw=0.8, marker=MK[k], color="#222222", ms=MS, label=Q.PROD[k]["name"]) for k in ("P1", "P4")]
h1 += [Line2D([], [], ls="none", marker="o", color="#555555", ms=MS, label="filled: p < 0.05"),
       Line2D([], [], ls="none", marker="o", color="#555555", mfc="white", mew=0.8, ms=MS, label="open: p ≥ 0.05")]
h2 = [Line2D([], [], color=C["ke"], lw=1.2, label="KE"), Line2D([], [], color=C["eke"], lw=1.2, label="EKE"),
]
leg = fig.legend(handles=h1 + h2, loc="upper left", bbox_to_anchor=(2 / S.W2, (H - 0.8) / H), ncol=3, handlelength=2.4,
                 columnspacing=1.6, fontsize=F.FS)

# ---------------------------------------------------------------- a: band series
A = {k: pd.read_csv(OUT / "a5" / f"a5_series_{Q.PROD[k]['key']}.csv") for k in ("P1", "P4")}
yr = A["P1"].year.values; tA = A["P1"].x.values
assert (A["P4"].x.values == tA).all()
YA = H - 39.0
ax = S.axmm(fig, 16, YA, 122, 20)
inc = {}
for v, col in (("ACC_KE", C["ke"]), ("ACC_EKE", C["eke"])):
    for k in ("P1", "P4"):
        y = A[k][v].values; m = y.mean()
        ax.plot(tA, S.runfull(100 * (y / m - 1)), color=col, ls=LS[k], lw=S.LW["smooth"], zorder=3)
        if v == "ACC_EKE":
            e, l = y[yr <= 2017].mean(), y[yr >= 2018].mean(); inc[k] = 100 * (l / e - 1)
            for (x0, x1, mm) in ((2001, 2018, e), (2018, 2026, l)):
                ax.plot([x0, x1], [100 * (mm / m - 1)] * 2, color="#111111", ls=LS[k], lw=0.8, zorder=4, solid_capstyle="butt")
            say(f"a {k} EKE period means {e:.2f} / {l:.2f} cm2 s-2 -> {100 * (e / m - 1):+.2f} / {100 * (l / m - 1):+.2f} % of mean; increase {inc[k]:+.2f} %")
assert abs(inc["P1"] - SUM.loc["ACC band EKE: 2018-2025 mean over 2001-2017 mean", "P1"]) < 1e-9
assert abs(inc["P4"] - SUM.loc["ACC band EKE: 2018-2025 mean over 2001-2017 mean", "P4"]) < 1e-9
ax.axvline(2018, color="#BDBDBD", lw=0.5, zorder=0)
S.zero(ax); S.ts_axis(ax, 2000.8, 2026.2); ax.set_ylabel("% of 2001–2025 mean"); ax.set_ylim(-14, 16); ax.set_yticks([-10, 0, 10])
S.yticks_minus(ax)
hseg = [Line2D([], [], color="#111111", lw=0.8, ls=LS[k], label=S.um(f"{inc[k]:+.0f} %, {Q.PROD[k]['short']}")) for k in ("P1", "P4")]
fig.legend(handles=hseg, loc="upper left", bbox_to_anchor=(140 / S.W2, (YA + 21) / H), ncol=1, handlelength=2.4, fontsize=F.FS,
           title="EKE: 2018–2025 mean\nover 2001–2017 mean\n(black segments)", title_fontsize=F.FS, alignment="left", borderaxespad=0)
S.letter(fig, 2, YA + 24.5, "a", "ACC-band EKE and KE, 12-month running means")

# ---------------------------------------------------------------- b, c: EKE trend maps
bat = xr.open_dataset(P.BATHY).elevation; bc = bat.coarsen(latitude=4, longitude=4, boundary="trim").mean()
clim = xr.open_dataset(P.CLIM)
ice_ds = xr.open_dataset(P.ICE_MASK); ice_g = ice_ds.ice_mask.values > 0.5
Z = np.load(OUT / "drake" / "dk12" / "dk12_band_series_allsat.npz"); LEV_SAF, LEV_PF = float(Z["lev_saf"]), float(Z["lev_pf"])
M1 = xr.open_dataset(OUT / "a1" / "a1_maps_bc.nc"); M4 = xr.open_dataset(P4D / "p4_eke_trend_map.nc")
assert np.allclose(M1.lat, M4.lat) and np.allclose(M1.lon, M4.lon)
e1, e4 = 10 * M1["EKE_slope"].values, 10 * M4["EKE_slope"].values; ok = np.isfinite(e1) & np.isfinite(e4)
r_map = np.corrcoef(e1[ok], e4[ok])[0, 1]
assert abs(r_map - SUM.loc["1-deg EKE trend maps: P1-P4 pattern correlation, all common cells (n = 8184), unweighted", "P1"]) < 1e-9 and ok.sum() == 8184
say(f"b/c pattern correlation r = {r_map:.4f} over {ok.sum()} common cells")
tc = plt.get_cmap(S.TREND_CMAP).copy(); tc.set_bad(C["masked"])
D = 54.0; YM = H - 111.0
for k, (x0, let, M) in {"P1": (11, "b", M1), "P4": (83, "c", M4)}.items():
    ax = S.axmm(fig, x0, YM, D, D, projection=ccrs.SouthPolarStereo())
    S.polar(ax, ccrs, cfeature)
    S.add_isobath(ax, bc.longitude, bc.latitude, -bc.values, transform=PC)
    S.add_fronts(ax, clim.longitude, clim.latitude, clim.adt.values, LEV_PF, LEV_SAF, transform=PC)
    S.add_ice(ax, ccrs, ice_ds.longitude.values, ice_ds.latitude.values, ice_g)
    im = ax.pcolormesh(S.edges(M.lon.values), S.edges(M.lat.values), np.ma.masked_invalid(10 * M["EKE_slope"].values), transform=PC,
                       cmap=tc, vmin=-S.EKE_TREND_LIM, vmax=S.EKE_TREND_LIM, shading="flat", rasterized=True, zorder=0)
    S.letter(fig, 2 if let == "b" else 70, YM + D + 8, let, f"EKE trend, {Q.PROD[k]['name']}" + ("" if let == "b" else f"; pattern correlation with b: r = {r_map:.2f}"))
XR = 147.0
cax = S.axmm(fig, XR, YM + 24, 2.2, 28)
cb = fig.colorbar(im, cax=cax, orientation="vertical", extend="both", extendfrac=0.04, ticks=S.EKE_TREND_TICKS)
cb.ax.set_yticklabels([S.um(f"{t:g}") for t in S.EKE_TREND_TICKS]); cb.ax.tick_params(labelsize=F.FS, width=0.4, length=2, pad=1.5)
cb.outline.set_linewidth(0.4); cb.set_label("EKE trend (cm$^2$ s$^{-2}$ per decade)", fontsize=F.FS, labelpad=1.5)
fig.legend(handles=S.map_legend_handles(fdr=False), loc="upper left", bbox_to_anchor=(140.5 / S.W2, (YM + 17) / H), ncol=1,
           handlelength=1.4, fontsize=F.FS, borderaxespad=0)

# ---------------------------------------------------------------- d: forest rows
def forest(ax, rows, xl, xt, xlabel, dodge=0.19):
    ys = -np.arange(len(rows), dtype=float)
    for (lab, ent), y in zip(rows, ys):
        n = len(ent)
        for i, (col, k, r) in enumerate(ent):
            yy = y + ((n - 1) / 2 - i) * dodge
            lo, hi = max(r["lo"], xl[0]), min(r["hi"], xl[1]); assert (lo, hi) == (r["lo"], r["hi"]), (lab, r)
            ax.plot([lo, hi], [yy, yy], color=col, lw=0.8, ls=LS[k], solid_capstyle="butt", zorder=2)
            sg = S.sigp(r["p"])
            ax.plot(r["val"], yy, MK[k], color=col, mfc=col if sg else "white", mec=col, mew=0.8, ms=MS, zorder=3)
    for y in ys[:-1]:
        ax.axhline(y - 0.5, color=C["light"], lw=0.5, zorder=0)
    ax.axvline(0, color="#9A9A9A", lw=0.5, zorder=0)
    ax.set_yticks(ys); ax.set_yticklabels([l for l, _ in rows]); ax.tick_params(axis="y", length=0)
    ax.spines["left"].set_visible(False); ax.set_ylim(ys[-1] - 0.5, ys[0] + 0.5)
    ax.set_xlim(*xl); ax.set_xticks(xt); ax.set_xlabel(xlabel); S.xticks_minus(ax)


YE = 11; HE = 40
rr = lambda key: Q.retest_row(OUT, key)
rows = []
for reg, lab in (("ACC", "ACC band"), ("Pacific", "Pacific"), ("Atlantic", "Atlantic"), ("Indian", "Indian")):
    ent = []
    for v, col in (("KE", C["ke"]), ("EKE", C["eke"])):
        for k in ("P1", "P4"):
            r = rr(f"{Q.PROD[k]['key']}|{reg}_{v}|2001-2025"); ent.append((col, k, r))
            q = SUM.loc[f"{reg + ' band' if reg == 'ACC' else reg + ' sector'} {v} trend 2001-2025"]
            q = q[q.unit == "% of mean per decade"].iloc[0] if isinstance(q, pd.DataFrame) else q
            assert abs(r["val"] - q[k]) < 1e-9 and abs(r["lo"] - q[f"{k}_lo"]) < 1e-9 and abs(r["p"] - q[f"{k}_p"]) < 1e-9
            say(f"d {reg} {v} {k}: {r['val']:+.2f} [{r['lo']:+.2f}, {r['hi']:+.2f}] p = {r['p']:.3f}")
    rows.append((lab, ent))
ax = S.axmm(fig, 17, YE, 38, HE)
forest(ax, rows, (-4, 18), [0, 5, 10, 15], "Trend (% of mean per decade)", dodge=0.19)
S.letter(fig, 2, YE + HE + 3.5, "d", "KE and EKE trends")

F.check(fig)
S.save(fig, FIGD, "FigureS2"); plt.close(fig)
