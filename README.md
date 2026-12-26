# Strong-Field QED Pair Production — Phenomenological Diagram Simulation

This component implements the programmatic definition and visual mapping of the strong-field Quantum Electrodynamics (QED) electron-positron pair production mechanism within an ultra-high vacuum environment. It models the two-step interaction cascade triggered by an incoming ultra-relativistic electron colliding with an intense focused exawatt laser field.

## 📊 Visual Output

The script renders a publication-quality scientific layout enclosed within a simulated ultra-high vacuum chamber boundary, showcasing the following tracking elements:

* **Nonlinear Compton Scattering Stage:** Visualizes the incoming ultra-relativistic electron ($\gamma \approx 5000$), its multi-photon absorption from the oscillating laser pulse envelope, the deflection of the scattered electron, and the high-energy gamma photon emission ($\gamma_{\mathrm{high-energy}}$).
* **Nonlinear Breit-Wheeler Stage:** Tracks the interaction of the generated gamma photon with the laser field ($\chi_\gamma \sim 1$), culminating in the vertex that triggers the creation and divergence of the outgoing electron-positron ($e^- / e^+$) pair.

## 🛠️ Technical Details & Specifications

* **Mathematical Foundations:** Simulates a focused laser pulse envelope using Gaussian-damped harmonic oscillations ($E_{\mathrm{focus}} \sim 2 \times 10^{-3} E_S$) and maps the critical interaction coordinates ($x = 4.5$ for Compton and $x = 7.5$ for Breit-Wheeler) under strong-field regimes ($\chi_e \sim 1$).
* **Core Dependencies:** `numpy`, `matplotlib` (utilizing `matplotlib.patches` for geometric vertex and vacuum chamber layout definitions).
* **Execution Paradigm:** Employs static vector graphics mapping with precise local transformations to accurately render multiphoton arc transitions, particle wave packets, and vector fields.

## 🚀 Quick Start

1. Ensure you have the dependencies installed:
 ```bash
 pip install numpy matplotlib
 ```

2. Run the computational script:
 ```bash
 python nonlinear_qed_pair_production_mapping.py
 ```

## ⚖️ Legal Notice & Institutional Disclaimer

### Copyright & Intellectual Property
**Second Edition: Expanded and Revised**
© 2026, Javier Hidalgo Fernández. All rights reserved.
**ISBN:** 979-81-5319-284-0 
**D.L.:** CO 2406-2026

Without the written authorization of the copyright holder, the reproduction of this work, in whole or in part, is strictly prohibited. This explicitly includes the extraction, isolation, translation, or reuse for commercial purposes of the all-original Python source code scripts, and technical illustrations.

### Institutional Disclaimer & Academic Independence Statement
This academic work is an independent development that builds upon the public solution to the “Week 15: Maximal gravity” problem authored by David Morin (Department of Physics, Harvard University) on December 23, 2002. The simulations and adaptations to the electric field presented herein were designed, coded, and executed independently using Python, without the intervention of the original author.  This publication is an independent academic endeavor and is not affiliated with, sponsored by, or endorsed by David Morin or Harvard University.

### Digital Registry & Indexing
This volume and its associated technical supplements are officially registered in the **Safe Creative** international copyright registry under the verification tracking code: `2612208007842`. 

In strict compliance with global Open Science paradigms, the preliminary research manuscripts, source datasets, and executable computational models linked to this monograph are permanently archived and indexed for scholarly review across international scientific repositories, including **Zenodo (CERN)** and the **ResearchGate Scientific Network**.

* **Zenodo (CERN):** *https://zenodo.org/search?q=metadata.creators.person_or_org.name%3A%22Hidalgo%20Fern%C3%A1ndez%2C%20Javier%22&l=list&p=1&s=10&sort=bestmatch*

* **ResearchGate:**
*https://www.researchgate.net/profile/Javier-Hidalgo-Fernandez-2*

## 📄 Open-Source Code License

The computational Python source code contained in this repository is distributed openly under the **Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License (CC BY-NC-ND 4.0)**.

Under the explicit legal provisions of this Creative Commons framework:
* **Attribution (BY):** You must give appropriate credit, provide a link to the license, and indicate if changes were made.
* **Non-Commercial (NC):** You may not use this material or the underlying source code for commercial purposes, commercial distributions, or direct financial gain.
* **No-Derivatives (ND):** If you remix, transform, or build upon the material, you may not distribute the modified material or derivative source code.
