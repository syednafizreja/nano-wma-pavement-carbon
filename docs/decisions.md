# Decisions

## README boards

The previous landing page used shields and left the hot-mix and warm-mix strain cells empty. The paired results are in `results/results.json` and `results/monthly_eps_t.csv`: fatigue life 15.0 to 19.3 years, year-15 rut depth 10.0 to 5.6 mm, annualised carbon 4.41 to 3.25 t, and a tensile-strain reduction of 3.64 to 5.48 percent as built and 6.82 to 10.54 percent at year 15. The page prints the same rounded ranges as before. `scripts/make_readme_boards.py` checks those strings, rejects an em dash, and checks that text stays off the drawing. The version record in `results.json` does not include Matplotlib, so the page no longer says that it does.
