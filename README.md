# Pollutant Diffusion in a Water Pipe

A small NumPy simulation showing how a pollutant spreads through stagnant
water after a leak at the beginning of a straight pipe. The model uses an
explicit finite-difference update across five equally spaced pipe positions.

## Scenario

![Leaking water pipe scenario](docs/images/leaking-water-pipe-scenario.png)

| Parameter | Value |
| --- | ---: |
| Pipe length | 20 m |
| Initial leak concentration | 80 ppm |
| Initial concentration elsewhere | 0 ppm |
| Diffusion rate | 0.20 |
| Simulation duration | 8 s |
| Sampling interval | 2 s |

## How the Simulation Works

[![Professional flowchart of the pollutant diffusion simulation](docs/images/pollutant-diffusion-flowchart.png)](docs/images/pollutant-diffusion-flowchart.png)

## Requirements

- Python 3
- NumPy

## Run Locally

```powershell
git clone <repository-url>
cd water-treatment_simulation_py
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install numpy
python pollutant_diffusion.py
```

## Simulation Output

Rows represent sample times from 0 to 8 seconds. Columns represent positions
at 0, 5, 10, 15, and 20 meters.

```text
[[80.     0.     0.     0.     0.   ]
 [80.    16.     0.     0.     0.   ]
 [80.    25.6    3.2    0.     0.   ]
 [80.    32.     7.04   0.64   0.   ]
 [80.    36.608 10.752  1.792  0.   ]]
```

![Pollutant concentration by pipe position and sample time](docs/images/pollutant-diffusion-chart.png)

The fixed 80 ppm leak boundary feeds pollutant into neighboring positions.
Over time, the concentration increases farther along the pipe while remaining
highest near the source.

## Project Structure

```text
.
├── pollutant_diffusion.py
├── docs/
│   ├── diagrams/
│   └── images/
└── README.md
```
