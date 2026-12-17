# ECON0055 Research Project – Progressive Auditing under AI-Driven Research Productivity Growth

**When does auditing productive researchers more closely improve scientific reliability and welfare at a fixed audit budget?**

## Overview

Two researchers each publish eight papers. One has cut back on verification. The other verifies carefully but works twice as fast. How should an institution allocate scarce audits when it observes publication counts alone?

This repository contains the mathematical derivations, Python analysis and numerical results for my UCL Economics of Science research project.

## Model structure

Researchers choose between high verification ($V$) and low verification ($R$). The two productivity groups are equally large.

| Productivity | Papers under V | Papers under R |
|---|---:|---:|
| Low | 4 | 8 |
| High | 8 | 16 |

Each paper faces an audit probability that depends on its author's publication count $n$.

$$
p(n)=\min\{1,\lambda n^\gamma\}, \qquad \sum_i n_i p(n_i)=K.
$$

The institution adjusts $\lambda$ to keep expected audits fixed. Increasing $\gamma$ shifts scrutiny towards prolific researchers. The [derivations](model.md) explain why this can change behaviour even when everyone publishes eight papers.

## Numerical results

Starting from 10,000 combinations of the two groups’ initial verification choices, the model gives the following outcomes.

| Audit rule | Exponent | Reach high verification | Reach low verification |
|---|---:|---:|---:|
| Uniform | 0 | 10.24% | 89.76% |
| Moderate | 2 | 91.72% | 8.28% |
| Strong | 4 | 100% | 0% |

![Equilibrium outcomes by initial low-verification shares under three audit rules](results/image2.png)

Moderate targeting expands the high-verification basin by **81.48 percentage points**. Yet among the 100 starts where more than 90% of each group rush, both uniform and moderate auditing fail to restore high verification. These percentages describe equally weighted model starting points.

## Comparative statics and welfare

With fixed audit capacity, **8%** productivity growth eliminates strict recovery incentives at universal rushing for every finite exponent. Uniform audits can maintain careful verification up to the **21.44%** growth threshold.

![Uniform coverage as productivity rises and minimum capacity at pooling](results/image1.png)

At baseline, switching from universal rushing to universal verification prevents about 2.39 undetected errors per researcher while sacrificing 3.31 valid papers. With equally valuable valid papers, welfare improves when each surviving error costs more than approximately **1.3834** valid papers.

![Welfare thresholds by relative paper value and AI productivity](results/image3.png)

## Empirical calibration and limitations

The [parameter table](parameters.csv) separates empirical proxies, normalisations and illustrative choices. The [evidence notes](evidence.md) document the sources and sensitivity checks. Detection and false-positive rates come from a validation exercise on readable statistical tests. Generalising to scientific validity, other fields or different audit procedures requires additional evidence.

## Reproduce the analysis

Tested with Python 3.12.16. From the repository directory, run these commands in a virtual environment.

```bash
python -m pip install -r requirements.txt
python analysis.py
```

The script regenerates [results](results/) without downloading any data. It checks the analytical uniform boundary, the three baseline counts and agreement across integration step sizes. Running it replaces the generated outputs. The parameter CSV documents the benchmark. Model constants are defined in the Python files.

| File | Contents |
|---|---|
| [analysis.py](analysis.py) | Entry point for all calculations and figures |
| [model.py](model.py) | Payoffs, capped audit allocation, dynamics and welfare |
| [checks.py](checks.py) | Alternative audit assumptions and numerical thresholds |
| [plots.py](plots.py) | Figures 1–3 |
| [Results](results/results.txt) and [checks](results/checks.txt) | Numerical output and robustness tests |

## Author

Dylan Jagiwala  
University College London · Philosophy and Economics  
ECON0055 · Economics of Science
