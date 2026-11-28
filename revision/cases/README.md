# Original and added evaluation cases

The forty requests below use the same approved activity, restaurant and hotel tables. G01–G20 are the original frozen cases; H01–H20 are separate added requests. The original requests and CSV values are unchanged. Requested seeds 11, 22 and 33 label the repeated runs.

## Original cases

Each request requires one hotel, two activities and two restaurants per day. Activities must not repeat; restaurants may repeat. The original score definitions remain unchanged. G05, G08 and G15 have activity-preference ceilings of 90%, 66.67% and 80%, respectively. A structurally valid plan can still use another unique activity while losing preference credit.

| Case | Days | Interests | Budget category |
|---|---:|---|---|
| G01 | 1 | Shopping | Low |
| G02 | 2 | Entertainment | Medium |
| G03 | 3 | Culture & History | High |
| G04 | 4 | Nature & Outdoors | Low |
| G05 | 5 | Religious | Medium |
| G06 | 1 | Sports | High |
| G07 | 2 | Landmarks & Sightseeing | Low |
| G08 | 3 | Sports | Medium |
| G09 | 4 | Shopping; Entertainment | High |
| G10 | 5 | Culture & History; Religious | Low |
| G11 | 1 | Nature & Outdoors; Sports | Medium |
| G12 | 2 | Shopping; Landmarks & Sightseeing | High |
| G13 | 3 | Entertainment; Culture & History | Low |
| G14 | 4 | Religious; Nature & Outdoors | Medium |
| G15 | 5 | Sports; Landmarks & Sightseeing | High |
| G16 | 1 | Shopping; Culture & History; Sports | Low |
| G17 | 2 | Entertainment; Religious; Nature & Outdoors | Medium |
| G18 | 3 | Shopping; Entertainment; Landmarks & Sightseeing | High |
| G19 | 4 | Culture & History; Religious; Sports | Low |
| G20 | 5 | Shopping; Entertainment; Nature & Outdoors | Medium |

[Original machine-readable requests](original.json).

## Added hard cases

Daily distance is the sum of straight-line great-circle legs along hotel → activity 1 → restaurant 1 → activity 2 → restaurant 2 → hotel. Hotel cost is the recorded median price multiplied by the stated nights. Each of the two interests needs at least as many distinct activities as there are days, counted over the whole trip. These are historical-data checks, not live road routes or booking prices.

| Case | Days | Interests | Budget category | Km per day at most | Hotel cap SAR | Nights |
|---|---:|---|---|---:|---:|---:|
| H01 | 1 | Shopping; Entertainment | Low | 25 | 350 | 1 |
| H02 | 2 | Shopping; Entertainment | Medium | 40 | 750 | 1 |
| H03 | 2 | Shopping; Entertainment | High | 50 | 1,400 | 1 |
| H04 | 3 | Shopping; Entertainment | Low | 40 | 900 | 2 |
| H05 | 1 | Culture & History; Shopping | Low | 25 | 350 | 1 |
| H06 | 2 | Culture & History; Shopping | Medium | 40 | 750 | 1 |
| H07 | 2 | Culture & History; Shopping | High | 50 | 1,400 | 1 |
| H08 | 3 | Culture & History; Shopping | Low | 40 | 900 | 2 |
| H09 | 1 | Nature & Outdoors; Entertainment | Low | 25 | 350 | 1 |
| H10 | 2 | Nature & Outdoors; Entertainment | Medium | 40 | 750 | 1 |
| H11 | 2 | Nature & Outdoors; Entertainment | High | 50 | 1,400 | 1 |
| H12 | 3 | Nature & Outdoors; Entertainment | Low | 40 | 900 | 2 |
| H13 | 1 | Religious; Shopping | Low | 25 | 350 | 1 |
| H14 | 2 | Religious; Shopping | Medium | 40 | 750 | 1 |
| H15 | 2 | Religious; Shopping | High | 50 | 1,400 | 1 |
| H16 | 3 | Religious; Shopping | Low | 40 | 900 | 2 |
| H17 | 1 | Landmarks & Sightseeing; Entertainment | Low | 25 | 350 | 1 |
| H18 | 2 | Landmarks & Sightseeing; Entertainment | Medium | 40 | 750 | 1 |
| H19 | 2 | Landmarks & Sightseeing; Entertainment | High | 50 | 1,400 | 1 |
| H20 | 3 | Landmarks & Sightseeing; Entertainment | Low | 40 | 900 | 2 |

[Added machine-readable requests](hard.json). [All forty requests](all.json).

Each added case has a [checked feasible example](feasibility_witnesses.json). The examples establish that its rules can be met; they are not the only acceptable plans and are never supplied to the planning models. Requests and checking rules were frozen before examining their model outputs. The hard cases are not used for prompt tuning. Searches for hard cases use recorded coordinates, including the 23 hotels with coordinates; original cases retain their original hotel eligibility.

P00 is a separate development request used for checking execution and output handling. It is excluded from the forty-case formal study. The repeated-seed preflight records are also separate from formal results. Full measurements, repair limits, paired analysis and evidence requirements are in [the protocol](../PROTOCOL.md).
