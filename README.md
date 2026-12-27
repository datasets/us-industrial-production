US industrial output in November 2026 was just below its September 2018 peak. After growing about twentyfold between 1919 and 2018, the output of America's factories, mines and utilities has been level for eight years, apart from the 2020 slump. This dataset gives the Federal Reserve's industrial production index, for all industry and for manufacturing, every month since 1919, and how much of its capacity industry was using, since 1967 (manufacturing since 1948).

## What stands out

- **The Great Depression cut industrial output by more than half**: the index fell 54% from July 1929 to July 1932.
- **Since the post-war years, the two biggest falls were 17% each**: from December 2007 to June 2009, and from February to April 2020, when the pandemic shut factories. Earlier, output fell by about a third three times besides the Depression: in 1920-21, in 1937-38 and as war production wound down in 1944-46.
- **Industry is running below its long-run average**: factories, mines and utilities together used 76.7% of their capacity in November 2026, against an average of 79.4% from 1972 to 2025. Factories alone used 77.1%, against 78.2%.

## Data

- `data/us-industrial-production.csv`: one row per month from January 1919: the industrial production index for all industry (seasonally adjusted and not) and for manufacturing (2022 = 100), and capacity utilization for all industry (from 1967) and manufacturing (from 1948), in per cent.

Industrial production measures the real output of manufacturing, mining and electric and gas utilities. Capacity utilization is output as a share of the most that plants could sustainably produce. The Federal Reserve revises recent months with each release and the whole series in annual revisions.

## Source and licence

Board of Governors of the Federal Reserve System, [G.17 Industrial Production and Capacity Utilization](https://www.federalreserve.gov/releases/g17/current/default.htm), release of 16 December 2026 (series IP.B50001.S, IP.B50001.N, IP.B00004.S, CAPUTL.B50001.S, CAPUTL.B00004.S). The Board's [website policies](https://www.federalreserve.gov/disclaimer.htm) say its data are in the public domain and may be copied and distributed without permission; please cite the Board as the source.

## Upkeep

Frozen snapshot of the 16 December 2026 release, retrieved 19 December 2026. It reads the XML file on the G.17 release page. To rebuild from a saved package, run `python3 scripts/build.py path/to/FRB_G17.zip` (standard library only).
