---
title: Parking Lot Pole Bid Comparison
sdk: static
app_file: index.html
---
# Single and double arm parking lot bids

[Use the online calculator](https://huggingface.co/spaces/JieyaoLighting/parking-lot-single-vs-double-arm) | [Study PDF](study.pdf) | [Zenodo archive](https://doi.org/10.5281/zenodo.25818268) | [View the data](screen.csv)

Open index.html for the calculator or guide.html for the worked bid. The 27 pairs of width and angle are examples. A missing option prevents a cost recommendation. No live prices or customer data are used.

Run python study.py in this directory with Python 3.10 or later and NumPy installed to regenerate screen.csv. The underlying function in lot.py is from [our earlier model](https://github.com/Jay-xu888/parking-lot-lighting-budget) under LICENSE-MIT.txt. The earlier archive is [10.5281/zenodo.25549174](https://doi.org/10.5281/zenodo.25549174). See study.pdf for equations and sampling. Ratios use the arithmetic mean of all sampled points.

Jay · [Jieyao Lighting](https://www.jieyaolighting.com/) · jay@jieyaolighting.com. All rights reserved for new material. The existing MIT notice applies to lot.py.
