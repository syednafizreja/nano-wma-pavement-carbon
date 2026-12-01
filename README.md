# nano-wma-pavement-carbon

![Fatigue life rises from 15.0 yr to 19.3 yr. Annualised A1-A3 carbon falls from 4.41 t to 3.25 t per lane-kilometre per year, a reduction of 26.5 percent. The section is 120 mm of asphalt on base, subbase and subgrade, under a dual wheel.](assets/hero.svg)

Nanosilica warm mix asphalt is compared with hot mix on one lane-kilometre. Fatigue life goes from 15.0 years to 19.3 years. The year-15 rut depth goes from 10.0 mm to 5.6 mm. Annualised A1-A3 carbon goes from 4.41 t to 3.25 t CO2e per lane-kilometre per year, a reduction of 26.5 percent. The stored production share of that reduction is 0.172. The rest is the longer life.

The numbers are in [`results/results.json`](results/results.json). The equations are in [`docs/MODEL.md`](docs/MODEL.md).

The manuscript is Hasib, S. N. R., *Coupled finite element and life cycle analysis of the annualised carbon benefit of nanosilica modified warm mix asphalt pavements*, under review at *Discover Civil Engineering*. The package was called `nwpc` in the submission. It is now `pavecarbon`. `nwpc` remains an alias. The code and the stored results are the same.

## Results

![Four stored results. N-WMA fatigue life 19.3 yr against an HMA anchor of 15.0 yr. Year-15 tensile strain at the bottom of the asphalt falls by 6.8 to 10.5 percent. Annualised carbon falls 26.5 percent. The Monte Carlo 5th to 95th percentile of that reduction is 14 to 43 percent.](assets/pieces.svg)

| Quantity | HMA | N-WMA | Change |
| --- | ---: | ---: | --- |
| Fatigue life | 15.0 yr | 19.3 yr | +29 percent |
| Rut depth at year 15 | 10.0 mm | 5.6 mm | -44 percent |
| Annualised A1-A3 carbon | 4.41 t | 3.25 t | -26.5 percent |
| Tensile strain, bottom of asphalt, as built | | | -3.6 to -5.5 percent |
| Tensile strain, bottom of asphalt, year 15 | | | -6.8 to -10.5 percent |
| Monte Carlo, 5th to 95th of the reduction | | | 14 to 43 percent |

The unit of the carbon row is t CO2e per lane-kilometre per year. The Monte Carlo uses 1,500 draws and seed 2026. The largest Spearman rank correlation of the reduction is 0.83, with the fatigue factor beta_f. A warm mix without the nano benefit has a stored life of 9.709 years and a stored carbon change of -46.5 percent.

| Check | Result |
| --- | --- |
| Axis stress against the closed form, z = 50 to 400 mm | within 0.3 percent on the base mesh, 0.4 percent on the doubled mesh |
| Surface deflection against the closed form | -1.5 percent on a 4 by 6 m domain, -0.8 percent on an 8 by 12 m domain |
| Layered mesh doubled to 5,120 elements | tensile strain changes by less than 0.01 percent, compressive strain by 0.17 percent |
| Witczak modulus at 21 °C and 10 Hz | 6,189 MPa |
| HMA fatigue life and rutting life | both 15.0 years |

## Limits

![Seven limits. The asphalt is elastic at 10 Hz. Unbound layers are linear and bonded. Traffic is one axle with fixed growth. The moisture law is an assumption. Transfer functions are not field data. Absolute lives are illustrations. Without the nano benefit the carbon change is -46.5 percent.](assets/limits.svg)

The asphalt is elastic at an equivalent frequency of 10 Hz. Layers are fully bonded, and the unbound layers are linear. Traffic is one standard axle with fixed growth. The moisture law is an assumption. The transfer functions are global forms anchored to this reference section, not fitted to field performance. Material inputs are published laboratory ranges, not measurements of one mixture. Absolute lives illustrate that anchor. Ratios between the two mixtures are the result that travels. Carbon is A1-A3 of the 120 mm asphalt layer only: 3.75 m wide, 1 km long, 2.40 t/m³, 1,080 t. Plant factors are 61.31 and 58.15 kg CO2e/t, from the cradle-to-gate model in [nano-wma-lca-model](https://github.com/syednafizreja/nano-wma-lca-model). Monthly air temperatures are the 1991-2020 Chengdu (Shuangliu) normals.

## Run

```bash
pip install -r requirements.txt
python run_all.py --selftest
python run_all.py --outdir results
pytest -q
```

`make all` runs the tests and the full reproduction. `--selftest` compares the axisymmetric solution with the closed form. The full command rewrites `results/`. `pytest` checks the committed headline numbers. The finite-element solution is deterministic. Monte Carlo percentiles can differ in the last digit under another NumPy. The run that wrote `results/results.json` records Python 3.13.16, NumPy 2.5.3, SciPy 1.18.1 and pandas 3.0.5.

## Where the paper items are

| Paper item | File |
| --- | --- |
| Structure and mesh | `results/fig1_structure_mesh` |
| Verification | `results/verification_boussinesq.csv`, `results/fig2_verification` |
| Monthly temperatures and moduli | `results/monthly_states.csv` |
| Critical responses | `results/responses_table4.csv`, `results/monthly_eps_t.csv`, `results/fig3_monthly_strain` |
| Lives, damage, rutting | `results/damage_history.csv`, `results/results.json`, `results/fig4_damage` |
| Channel decomposition | `results/decomposition.csv` |
| Carbon and Monte Carlo | `results/results.json`, `results/monte_carlo.csv`, `results/fig5_carbon` |
| Sensitivity | `results/sensitivity_oat.csv`, `results/fig6_tornado` |

Column definitions are in [`docs/DATA_DICTIONARY.md`](docs/DATA_DICTIONARY.md).

## Layout

```text
pavecarbon/     fe_axisym, pavement, damage, lca, analysis, plots
nwpc/           alias of pavecarbon
tests/          closed-form checks and the headline numbers
results/        the files named above
docs/           MODEL.md, DATA_DICTIONARY.md, graphical abstract
run_all.py      one-command reproduction
```

## Figures

![Reference pavement and the axisymmetric mesh.](results/fig1_structure_mesh.png)

![Axis stress and surface deflection against the closed form.](results/fig2_verification.png)

![Monthly tensile strain at the bottom of the asphalt.](results/fig3_monthly_strain.png)

![Damage and rut depth. HMA is anchored at 15.0 years and 10.0 mm.](results/fig4_damage.png)

![Annualised carbon, 4.41 t to 3.25 t, and the Monte Carlo of the reduction.](results/fig5_carbon.png)

![One-at-a-time sensitivity of the annualised-carbon reduction.](results/fig6_tornado.png)

## Citation

Cite the manuscript. The machine-readable record is [`CITATION.cff`](CITATION.cff).

Syed Nafiz Reja Hasib, independent researcher, Chengdu. [ORCID 0009-0002-7162-7890](https://orcid.org/0009-0002-7162-7890).

A related moisture-damage model is [pavement-digital-twin](https://github.com/syednafizreja/pavement-digital-twin).

## Licence

MIT. See [LICENSE](LICENSE).
