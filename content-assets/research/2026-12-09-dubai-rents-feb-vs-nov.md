# Dubai rents - February vs November 2026 (last month before the war vs latest)

9 Dec 2026. Content agent, from two Dubai Land Department rent-contract exports Calum downloaded (registered 1-27 Feb 2026: 92,234 rows; registered 1-29 Nov 2026: 95,944 rows). UNSTAMPED - Market to check method. Raw files not in the repo (20 MB each).

Method: one property per contract; 12-month leases (330-400 days); flats and studios for apartments (annual rent AED 12k-2m, 15-600 sq m); villas (AED 40k-5m, 60-3,000 sq m). Median = middle lease. Month = registration month, not start month. Not a same-unit comparison - mix of buildings can move a median. Script alongside: dubai-rents-feb-nov-2026-method.py.

## Citywide
| | Feb leases | Feb median | Nov leases | Nov median | Change |
|---|---|---|---|---|---|
| Apartments, new | 19,260 | 75,000 | 23,347 | 69,999 | -6.7% (per sq m -7.3%) |
| Apartments, renewed | 29,197 | 58,800 | 27,337 | 60,000 | +2.0% |
| Villas, new | 1,784 | 185,000 | 2,149 | 170,000 | -8.1% (per sq m -5.2%) |
| Villas, renewed | 2,042 | 168,000 | 2,322 | 170,000 | +1.2% |

## Apartments, new leases, by size (bedrooms are blank in the register)
15-45 sq m: 47,000 to 43,000 (-8.5%). 45-75: 68,000 to 60,000 (-11.8%). 75-115: 85,000 to 80,000 (-5.9%). 115-170: 122,000 to 120,000 (-1.6%). 170+: 205,000 to 180,000 (-12.2%).

## Apartments, new leases, by area (median annual rent AED)
Business Bay 107,000 to 85,000 (-21%). JVC 75,000 to 63,000 (-16%). Al Jaddaf 83,000 to 70,000 (-16%). JLT 93,400 to 79,000 (-15%). Sobha Hartland / Meydan 82,000 to 70,000 (-15%). Dubai Marina 131,125 to 114,841 (-12%). Dubai South 57,000 to 50,000 (-12%). Damac Hills 60,000 to 53,500 (-11%). Downtown 182,500 to 165,000 (-10%). Creek Harbour 125,000 to 113,000 (-10%). Dubai Hills 115,000 to 103,000 (-10%). Production City 70,000 to 64,000 (-9%). Silicon Oasis 60,000 to 55,000 (-8%). Arjan 65,000 to 65,000 (0%). International City 38,000 to 40,100 (+6%).
30 of the 37 areas with 150+ new leases in both months are cheaper per sq m; they hold 88% of those leases.

## Villas, new leases, by area
Dubai Hills 347,500 to 260,000 (-25%; only 58 and 93 leases). JLT / Jumeirah Islands 390,000 to 312,500 (-20%; 27 and 40). Dubai South 150,000 to 127,000 (-15%). JVC 200,000 to 170,000 (-15%). The Springs / Meadows 230,000 to 200,000 (-13%). Damac Hills 160,000 to 141,053 (-12%). Villanova 180,000 to 162,000 (-10%). Damac Hills 2 100,000 to 100,000 (0%). The Valley 140,000 to 140,000 (0%).
17 of the 19 areas with 25+ new leases in both months are cheaper per sq m.

## Reading
- New tenants pay less; people renewing pay slightly more.
- Villas fell a little more than apartments on the median.
- Cheapest areas held; mid and prime fell most.
- Published research for comparison: fam Properties new apartment leases -9.1% Aug-Oct vs 2025; same building and unit -15.3% vs January.


## By community (same names as Jake Nazer's chart) - added 9 Dec 07:50
Apartments, new leases. 'Same size' = change measured inside size bands (15-45, 45-75, 75-115, 115-170, 170+ sq m) and weighted, so a shift toward smaller or bigger flats does not move it. This is the figure on the studio screen 16-rents-apartments.jpg.

| Community | Feb leases | Nov leases | Feb median | Nov median | Median change | Same-size change |
|---|---|---|---|---|---|---|
| JVT | 163 | 404 | 75,000 | 65,000 | -13.3% | -7.7% |
| Dubai Sports City | 316 | 429 | 60,000 | 53,000 | -11.7% | -9.9% |
| Jumeirah Lakes Towers | 325 | 414 | 93,400 | 79,000 | -15.4% | -10.3% |
| Sobha Hartland | 175 | 191 | 110,000 | 100,000 | -9.1% | -10.9% |
| Town Square | 162 | 192 | 72,000 | 64,231 | -10.8% | -11.1% |
| DAMAC Hills | 193 | 235 | 70,000 | 50,000 | -28.6% | -12.1% |
| Dubai Marina | 752 | 910 | 131,125 | 114,841 | -12.4% | -14.4% |
| Dubai South | 273 | 316 | 57,000 | 50,000 | -12.3% | -14.4% |
| JVC | 1484 | 1854 | 75,000 | 63,000 | -16.0% | -15.2% |
| City Walk | 76 | 87 | 215,000 | 175,000 | -18.6% | -15.3% |
| Downtown Dubai | 1118 | 1308 | 182,500 | 165,000 | -9.6% | -15.3% |
| Dubai Hills | 227 | 407 | 115,000 | 103,000 | -10.4% | -16.0% |
| Al Furjan | 129 | 165 | 75,000 | 66,000 | -12.0% | -16.5% |
| Business Bay | 1085 | 1505 | 107,000 | 85,000 | -20.6% | -16.6% |
| The Greens | 128 | 163 | 120,000 | 95,000 | -20.8% | -17.2% |
| Meydan | 398 | 542 | 70,000 | 55,000 | -21.4% | -19.5% |
| Creek Harbour | 1102 | 1807 | 125,000 | 113,000 | -9.6% | -20.2% |
| Palm Jumeirah | 139 | 164 | 235,000 | 170,000 | -27.7% | -20.4% |

Not possible from the register: JGE (shares an area with Production City), JBR and Bluewaters (inside Dubai Marina's area), DIFC, Al Barari, Jumeirah Bay; MJL and DAMAC Hills 2 apartments have too few leases.

Villas, new leases (median change): Dubai Sports City 11% (82/54 leases); DAMAC Hills 2 0% (235/256 leases); DAMAC Hills -2% (46/46 leases); Town Square -6% (66/54 leases); Al Furjan -7% (21/24 leases); JVC -15% (61/54 leases); Dubai South -15% (80/72 leases); Jumeirah Lakes Towers -20% (27/40 leases); Meydan -24% (24/20 leases); Dubai Hills -25% (58/93 leases).

CORRECTION to the area labels above: Al Hebiah Fifth is Remraam / DAMAC Lagoons, not DAMAC Hills. DAMAC Hills is Al Hebiah Third (villas 210,000 to 205,000, -2%). Wadi Al Safa 7 is Arabian Ranches 2 / Serena, not Arabian Ranches 3.


## Villas by community, same-size adjusted - added 9 Dec 08:05 (studio screen 17-rents-villas.jpg)
Size bands 60-170, 170-230, 230-300, 300-400, 400+ sq m; a band counts when both months have 6+ leases. Shown on the screen only where both months have 25+ leases and the bands cover 70%+ of them.

| Community | Feb leases | Nov leases | Median change | Same-size change | Coverage |
|---|---|---|---|---|---|
| Meydan | 24 | 20 | -23.8% | 6.4% | 36% |
| The Valley | 59 | 66 | 0.0% | -1.2% | 77% |
| DAMAC Hills 2 | 235 | 256 | 0.0% | -2.4% | 98% |
| Mudon | 68 | 57 | -4.1% | -3.8% | 96% |
| Town Square | 66 | 54 | -6.2% | -4.3% | 94% |
| Arabian Ranches 2 & Serena | 62 | 66 | -1.5% | -4.6% | 91% |
| DAMAC Hills | 46 | 46 | -2.4% | -5.4% | 74% |
| Dubai Sports City | 82 | 54 | 10.9% | -7.8% | 99% |
| Villanova & Arabian Ranches 3 | 166 | 229 | -10.0% | -8.9% | 100% |
| Dubai Hills | 58 | 93 | -25.2% | -9.6% | 100% |
| Al Furjan | 21 | 24 | -7.1% | -10.7% | 67% |
| The Springs & Meadows | 68 | 115 | -13.0% | -10.8% | 97% |
| DAMAC Lagoons | 32 | 136 | -11.8% | -12.5% | 77% |
| Dubai South | 80 | 72 | -15.3% | -13.7% | 97% |
| Arabian Ranches | 30 | 39 | -15.0% | -17.4% | 74% |
| JVC | 61 | 54 | -15.0% | -17.6% | 86% |
| Jumeirah Islands | 27 | 40 | -19.9% | -21.2% | 97% |

WARNING: the plain median overstated two areas because the mix of villa sizes changed between months. Dubai Hills is -25% on the plain median but -10% like for like; Meydan is -24% plain and not usable (44 leases, 40% coverage). Use the same-size column on camera. Meydan and Al Furjan villas are left off the screen.


## Villa screen 17 rebuilt 9 Dec 08:10 - four thin areas added at Calum's request
Bands need 4+ leases a month here (6+ elsewhere). Marked * and hatched on the screen.

| Community | Feb leases | Nov leases | Plain median | Same-size change | Coverage |
|---|---|---|---|---|---|
| Meydan | 24 | 20 | -23.8% | +3.3% | 55% |
| Palm Jumeirah | 12 | 14 | -30.8% | 0.0% | 88% |
| JVT | 15 | 22 | +1.7% | -7.7% | 86% |
| Al Furjan | 21 | 24 | -7.1% | -10.1% | 91% |

Palm: the 400+ sq m band is 12 leases in Feb and 11 in Nov, median 1.5m AED both months. The -31% plain median comes from three smaller homes (327-339 sq m) appearing in November. Meydan: +3% rests on 13 Feb and 11 Nov leases. Not for firm claims on camera.
