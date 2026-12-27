# Results log (fresh clone run)

Date: 2026-12-27

## Prototype runs

### kuwait_desalination
Rows: 248, compliant: 22, violating: 226, rate: 0.089
  Intake: n=65 viol=61 rate=0.062
  Lagoon: n=10 viol=10 rate=0.000
  Middle: n=12 viol=12 rate=0.000
  Outflow: n=82 viol=65 rate=0.207
  Parallel: n=72 viol=71 rate=0.014
  Parallel_in: n=6 viol=6 rate=0.000
  Radium: n=1 viol=1 rate=0.000
Alerts: 226

### bahrain_aluminium
Records: 656, facilities: 65
Top producers (latest year):
  Baotou Aluminum (China): 1315300 t, yoy=0.06567604355716879
  Krasnoyarsk Aluminium Smelter (Russian Federation): 1018000 t, yoy=0.002955665024630542
  Bratsk Aluminium Smelter (Russian Federation): 1008000 t, yoy=-0.0009910802775024777
  Hillside (South Africa): 715000 t, yoy=0.004213483146067416
  Tomago (Australia): 592000 t, yoy=0.003389830508474576
Anomalies (|z|>2): 3
Annual total tonnes (first/last): [(2001, 1859082.8025477708)] [(2019, 10737494.98089172)]

### monaco_f1
Result rows: 182, seasons: 9
DNF rate by season:
  2015: drivers=20 dnfs=3 rate=0.150
  2016: drivers=22 dnfs=7 rate=0.318
  2017: drivers=20 dnfs=7 rate=0.350
  2018: drivers=20 dnfs=3 rate=0.150
  2019: drivers=20 dnfs=1 rate=0.050
  2021: drivers=20 dnfs=2 rate=0.100
  2022: drivers=20 dnfs=3 rate=0.150
  2023: drivers=20 dnfs=2 rate=0.100
  2024: drivers=20 dnfs=4 rate=0.200
Top winners: [('Lewis Hamilton', 2), ('Max Verstappen', 2), ('Nico Rosberg', 1), ('Sebastian Vettel', 1), ('Daniel Ricciardo', 1)]
Grid->finish avg gain: {'count': 149, 'avg_gain': 0.9463087248322147}
Constructor reliability (top 5 by points):
  Ferrari: starts=18 finish_rate=0.833 pts=229
  Red Bull: starts=18 finish_rate=0.889 pts=225
  Mercedes: starts=18 finish_rate=0.944 pts=215
  McLaren: starts=18 finish_rate=0.778 pts=81
  Force India: starts=8 finish_rate=1.000 pts=37

## Tests
.....................                                                    [100%]
21 passed in 0.12s
