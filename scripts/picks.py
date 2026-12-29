# Analyst picks for 2026-12-30 SGT, run Wed Dec 30 06:11 SGT (snapshot 2026-12-29 21:52 UTC: US = Tue Dec 29 close;
# SGX = Tue Dec 29 close).
# Fields: sym, thesis, catalyst, risk, (low, base, high) % expected move, conviction, setup
# Horizons: long = 12 months, swing = ~4 weeks, intraday = next session (US Wed Dec 30; SGX Wed Dec 30), ipo = 6 months.
# Tue Dec 29 US close (StockTitan, citing AP/Yahoo): S&P 500 -0.34% (second straight loss; 50-day average fell below the 200-day,
#   a 'death cross', first since Apr 2025), Nasdaq -0.61%, Dow -0.05%. SMH chip fund -1.7%. 10-yr ~5.07% (from 5.04%); a weak
#   7-yr auction (bid-to-cover 2.30, lowest since Dec 2021). Yahoo intraday: VIX ~15.8, WTI ~$79, Brent near $88, Bitcoin ~-1.4%.
#   Micron -4.5%: Wells Fargo cut its target to $860 from $1,400 (Invezz says it also downgraded to Equal Weight); Morgan Stanley
#   $1,000, Argus and TD Cowen $1,200, Freedom $1,250 (Invezz, FX Leaders). TrendForce sees Q1 DRAM contract prices up only 3-8%
#   (Yahoo/GuruFocus), and the Pentagon is dropping CXMT from its China-military list. Export law becomes law Friday Jan 1.
#   Moderna +6.9%: the Federal Circuit ruled it immune from Arbutus/Genevant claims on government-bought doses, sparing up to
#   $1.3B in further settlement payments (Yahoo/Investing.com, Axios). Alphabet -1.6% after disclosing a code theft from a
#   Gemini test environment. Two tankers were struck near Oman on Monday (StockTitan). Fed hike odds for Jan 27 ~82% (Yahoo).
# SGX Tue Dec 29: STI +1.28% to 4,889.53, all 30 STI names up (Trading Economics; Longbridge). DBS +1.4%, OCBC +1.3%, UOB +1.2%,
#   Keppel +1.6%, SGX +1.9%; Longbridge has Seatrium +2.1% as the top STI gainer (our feed: +1.4%).
# Our feed's biggest moves Tuesday: Moderna +6.9%; City Therapeutics -9.6%, Electra -7.0%, Aehr -6.5%, Astera Labs -5.4%,
#   TRex Bio -5.0%, Micron -4.5%, Upstart -4.4%, Chime -4.1%, Credo -4.0%, Arm -3.9%. Refiners led energy (Phillips 66 +3.1%,
#   Marathon +3.1%).
# Next: FOMC minutes Wed Dec 30, 2pm ET; export law takes effect Jan 1; US and SGX closed Fri Jan 1.
P = {}

# ---------- AI & chips ----------
P[('long','ai','US')] = [
 ('TSM', "Makes almost every leading AI chip, whoever designs it. ~$343 (-1.6% Tuesday), 30% off its high at about 15x forward earnings; analysts see ~73% upside. Little direct China exposure in the export law.",
  "Q4 results Jan 14", "Taiwan geopolitics; export law pressures allies", (-24,13,36), 'High', 'Core holding'),
 ('AVGO', "Broadcom ~$398 (-1.5%); revenue +97%, 17% off its high, about 13x forward earnings. Custom chips for US clouds, not China; optical price hikes help its networking chips.",
  "Custom-chip ramps (OpenAI, Anthropic, Meta); Q1 results (Mar 3)", "Very overbought (RSI 84); AI hardware selling", (-25,10,37), 'High', 'Leader, stretched'),
 ('NVDA', "Nvidia ~$140 (-1.2%), 41% off its high at about 8x forward earnings. The export law takes effect Jan 1, so top-chip sales to China stay barred; that is mostly priced in.",
  "CES (Jan); Q4 results Feb 24", "China retaliation; probe findings", (-36,12,48), 'Medium', 'Cheap leader under a cloud'),
 ('ASML', "Only maker of the most advanced chip-printing machines; -1.8% to ~$1,376, 31% off its high. The new law pushes the Netherlands to tighten China sales.",
  "Q4 orders Jan 27", "Lost China orders; machine delays", (-25,8,30), 'Medium', 'Quality, policy risk'),
 ('MU', "Micron -4.5% to ~$712, -11% in five days, after Wells Fargo cut its target to $860 and TrendForce saw slower DRAM price gains. Still about 4x forward earnings with HBM sold out for 2027; feed targets lag the cuts.",
  "HBM supply deals; Q2 results (Mar 24)", "Memory pricing turns; CXMT gains share", (-45,6,45), 'Medium', 'Cycle leader, targets falling'),
]
P[('long','ai','SGX')] = [
 ('V03.SI', "Venture +1.9% to S$14.75, 21% off its high; net cash, low swings. Analysts see ~27% upside.",
  "FY results (Feb 25)", "Slow revenue growth (+7%)", (-12,10,24), 'High', 'Steady value'),
 ('5DD.SI', "Micro-Mechanics +3.4% to S$2.43: revenue +45%, 37% off its high.",
  "Q1 FY27 results; chip recovery", "Small and thinly traded", (-24,10,36), 'Medium', 'Growth at a discount'),
 ('558.SI', "UMS +2.4% to S$1.72; revenue +61%, 42% off its high. Parts for chip-equipment makers, which the US law targets in China.",
  "Chip-equipment spending outlook", "China sales curbs on US equipment", (-32,9,42), 'Medium', 'Equipment supplier'),
 ('E28.SI', "Frencken +2.4% to S$1.71; modules for chip and medical equipment, 52% off its high.",
  "Equipment recovery", "Flat revenue", (-26,9,36), 'Medium', 'Recovery'),
 ('AWX.SI', "AEM +2.6% to S$4.78; RSI 32, 57% off its high. Analyst targets look stale after the Jefferies cut.",
  "Court filings; FY results (Feb)", "Cohu lawsuit; share loss to Advantest", (-45,4,48), 'Speculative', 'Downgraded, legal overhang'),
]
P[('swing','ai','US')] = [
 ('TSM', "TSMC -1.6% to ~$343 (RSI 52); results Jan 14 are the next test.", "Q4 results Jan 14", "China retaliation headlines", (-11,3.5,12), 'Medium', 'Pullback in leader'),
 ('NVDA', "-1.2% (RSI 59); down only 1% in five days while chips fell.", "CES (Jan)", "China countermeasures; probe headlines", (-15,3,16), 'Medium', 'Relative strength'),
 ('ASML', "-1.8% (RSI 54) after Monday's +3.9%.", "Q4 orders Jan 27", "China curbs", (-12,2.5,13), 'Medium', 'Range'),
 ('AVGO', "Broadcom +27% in a month; RSI 84 is very stretched.", "Optical price hikes; target raises", "Overbought; sector selling", (-12,1,10), 'Medium', 'Relative strength, stretched'),
 ('COHR', "Coherent -12.8% in five days to ~$248 (RSI 56); laser supply is tight and optics prices are rising.", "Transceiver price hikes", "Optics selling continues", (-16,3.5,18), 'Speculative', 'Pullback in theme'),
]
P[('swing','ai','SGX')] = [
 ('V03.SI', "Venture +1.9% (RSI 65); low swings.", "Defensive bid", "Profit-taking", (-5,2,7), 'High', 'Defensive'),
 ('5DD.SI', "Micro-Mechanics +3.4% (RSI 51).", "Results; chip recovery", "Thin trading", (-8,2.5,10), 'Medium', 'Range'),
 ('558.SI', "UMS +2.4% (RSI 49).", "Chip rebound", "China curbs", (-11,2.5,11), 'Medium', 'Pullback'),
 ('E28.SI', "Frencken +2.4% (RSI 54).", "Chip rebound", "Flat revenue", (-10,2,10), 'Medium', 'Range'),
 ('MZH.SI', "Nanofilm +3.6% to S$0.73, 56% off its high.", "Rebound", "Small and thin", (-12,2,12), 'Speculative', 'Rebound'),
]
P[('intraday','ai','US')] = [
 ('NVDA', "-1.2%; held up better than the chip group.", "Dip buying", "China countermeasure headlines", (-4,0.1,4), 'Medium', 'Range'),
 ('TSM', "-1.6% (RSI 52).", "Dip buying", "Export headlines", (-3,0.1,3), 'Medium', 'Range'),
 ('PLTR', "Palantir +0.8% to ~$209, at its high (RSI 72).", "Momentum", "Profit-taking", (-3,0.1,3), 'Medium', 'Trend'),
 ('MU', "-4.5%, seventh straight down day, on target cuts.", "Bounce try", "More target cuts", (-5,0,5), 'Speculative', 'Oversold slide'),
 ('ASML', "-1.8%.", "Dip buying", "China curbs", (-3,0.1,3), 'Medium', 'Range'),
]
P[('intraday','ai','SGX')] = [
 ('V03.SI', "+1.9%; low swings.", "Next session (Wed)", "Small range", (-2,0.1,2), 'Medium', 'Defensive'),
 ('5DD.SI', "+3.4%.", "Next session", "Thin trading; gives back", (-3,0,3), 'Medium', 'Range'),
 ('558.SI', "+2.4%.", "Next session: follows US equipment names (down Tuesday)", "China curbs", (-3,-0.2,3), 'Medium', 'Range'),
 ('E28.SI', "+2.4%.", "Next session", "Small range", (-3,0,3), 'Medium', 'Range'),
 ('AWX.SI', "+2.6%; RSI 32.", "Next session: bounce try", "Lawsuit headlines", (-5,0,5), 'Speculative', 'Oversold'),
]

# ---------- Health ----------
P[('long','hc','US')] = [
 ('LLY', "Obesity-drug leader: revenue +39%, 7% off its high; +0.3% Tuesday to ~$1,351, RSI 28.",
  "Orforglipron launch; Q4 results (Feb 3)", "Drug-price policy; new rivals", (-16,8,25), 'High', 'Defensive growth'),
 ('VRTX', "Vertex ~$522 (-0.1%): steady growth (+12%), 8% off its high, low swings; about 26x forward earnings.",
  "Pain-drug launch; kidney data", "Valuation", (-14,8,22), 'Medium', 'Steady growth'),
 ('MRK', "Merck ~$138 (-0.1%), about 16x forward earnings, 12% off its high; analysts see ~17% upside.",
  "Keytruda subcutaneous rollout; melanoma vaccine review", "Keytruda patent cliff (2028)", (-14,7,19), 'Medium', 'Value'),
 ('GILD', "Gilead +0.2% to ~$166, +6.6% in five days after its FDA approval; about 16x forward earnings.",
  "Myeloma cell-therapy launch; Q4 results (Feb 9)", "Slow uptake; drug-price policy", (-14,7,21), 'Medium', 'New approval'),
 ('MDGL', "Madrigal ~$445 (-1.7%): liver drug Rezdiffra growing fast (revenue +50%); 25% off its high, ~56% analyst upside.",
  "Script data; EU rollout", "Competition from GLP-1 drugs", (-24,14,45), 'Medium', 'Growth'),
]
P[('long','hc','SGX')] = [
 ('Q0F.SI', "IHH runs hospitals across Asia; flat at S$2.30, 25% off its high. Analysts see ~37% upside.", "Q4 results (Feb 25)", "Currency swings", (-12,10,24), 'Medium', 'Regional leader'),
 ('C2PU.SI', "Parkway Life REIT +0.2% to S$4.09: hospital leases, 4% off its high, lowest swings in the group.", "Dividend; rent reviews", "US 10-yr above 5%", (-10,6,15), 'Medium', 'Defensive income'),
 ('H02.SI', "Haw Par (Tiger Balm) about 10x earnings with a large cash and investment pile; +1.1% to S$12.60, 31% off its high.", "Results (Feb 25)", "Revenue down 8%", (-12,7,17), 'Medium', 'Value'),
 ('BSL.SI', "Raffles Medical +1.8% to S$0.855; 20% off its high.", "Results (Feb 22)", "Shrinking revenue (-7%)", (-10,7,17), 'Medium', 'Recovery'),
 ('AP4.SI', "Riverstone +2.1% to S$0.745 (RSI 47); new CEO since Dec 1.", "New CEO's plans", "Glove price competition", (-15,8,22), 'Medium', 'Value'),
]
P[('swing','hc','US')] = [
 ('LLY', "Defensive leader, 7% off its high; RSI 28.", "Orforglipron news", "Money returns to chips", (-8,3,10), 'High', 'Oversold quality'),
 ('GILD', "+6.6% in five days; holding the approval gap.", "Launch news", "Gap fades", (-7,3,9), 'Medium', 'News momentum'),
 ('JNJ', "J&J +0.3% (RSI 35), 9% off its high; low swings.", "Q4 results Jan 26", "Talc litigation", (-6,2.5,7), 'Medium', 'Oversold defensive'),
 ('ABBV', "AbbVie +0.6% (RSI 57), 2% off its high; new obesity licence.", "Deal details", "Drug-price policy", (-7,3,9), 'Medium', 'Defensive'),
 ('INSM', "Sanofi agreed to pay $175 cash; the stock is ~$170.3, a 2.8% gap. Close expected H1 2027.", "Deal approvals", "Deal breaks (falls back toward ~$120)", (-30,1.5,5), 'Medium', 'Merger arbitrage'),
]
P[('intraday','hc','US')] = [
 ('MRNA', "Moderna +6.9% to ~$251 after an appeals court spared it up to $1.3B in patent payments; ~+750% this year, but the average analyst target sits ~32% below.", "Follow-through", "Profit-taking; Arbutus seeks review", (-5,0.2,5), 'Speculative', 'News gap'),
 ('LLY', "+0.3%; low swings (1.2% a day), RSI 28.", "Defensive bid", "Small range", (-2,0.2,2), 'High', 'Oversold bounce'),
 ('INSM', "Trades under the $175 cash offer.", "Spread narrows", "Deal risk", (-1,0.1,1), 'High', 'Merger arbitrage'),
 ('JNJ', "+0.3% (RSI 35).", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'Medium', 'Oversold defensive'),
 ('ABBV', "+0.6%, 2% off its high.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'Medium', 'Defensive'),
]
P[('swing','hc','SGX')] = [
 ('Q0F.SI', "IHH flat (RSI 46), +6.5% in five days.", "Results", "Ringgit swings", (-6,3,9), 'Medium', 'Rebound'),
 ('C2PU.SI', "Parkway Life REIT (RSI 70).", "Defensive bid", "Rates", (-4,1.5,5), 'Medium', 'Defensive'),
 ('H02.SI', "Haw Par +1.1% (RSI 51); cash-rich.", "Support", "Low growth", (-5,2,6), 'Medium', 'Value'),
 ('AP4.SI', "Riverstone +2.1% (RSI 47).", "New CEO's plans", "Glove prices", (-7,2.5,8), 'Medium', 'Rebound'),
 ('BSL.SI', "Raffles Medical +1.8% (RSI 72).", "Support", "Low growth; overbought", (-5,1.5,5), 'Medium', 'Range'),
]
P[('intraday','hc','SGX')] = [
 ('Q0F.SI', "Flat.", "Next session (Wed)", "Small range", (-2,0.1,2), 'Medium', 'Range'),
 ('C2PU.SI', "+0.2%.", "Next session", "Rate worries (US 10-yr ~5.07%)", (-1.5,0,1.5), 'Medium', 'Defensive'),
 ('BSL.SI', "+1.8%.", "Next session", "Small range", (-1.5,0,1.5), 'Medium', 'Range'),
 ('AP4.SI', "+2.1%.", "Next session", "Small range", (-2,0,2), 'Medium', 'Range'),
 ('H02.SI', "+1.1%.", "Next session", "Small range", (-1.5,0,1.5), 'Medium', 'Range'),
]

# ---------- Finance ----------
P[('long','fin','US')] = [
 ('JPM', "Best-run US bank, about 12x forward earnings, 15% off its high (RSI 50); analysts see ~19% upside. Flat Tuesday.", "Q4 results Jan 14", "10-yr above 5%; more Fed hikes", (-16,8,22), 'High', 'Core holding'),
 ('V', "Visa: steady growth (+13%), at a record (flat Tuesday). No chip, crypto or China exposure.", "Holiday spending", "Card-fee regulation", (-12,6,18), 'High', 'Defensive growth'),
 ('GS', "About 11x forward earnings, 29% off its high; -0.5% Tuesday. Leads the big tech IPOs and deals.",
  "Q4 results Jan 19; deal fees", "Market swings hit deals", (-24,9,28), 'Medium', 'Cyclical value'),
 ('SE', "Sea: revenue +43%, $1B buyback; -2.9% Tuesday, still 48% off its high. ~74% analyst upside.",
  "Q4 results (Mar 2)", "Credit costs at Monee; competition", (-30,15,50), 'Medium', 'Oversold growth'),
 ('NU', "Nubank -1.6% Tuesday: revenue +34%, 31% off its high, about 12x forward earnings.", "Q4 results (Feb 24)", "Brazil credit; strong dollar", (-30,13,45), 'Medium', 'Growth at a discount'),
]
P[('long','fin','SGX')] = [
 ('D05.SI', "DBS +1.4% to S$62.16; RSI 33, 21% off its high, ~23% analyst upside. Selling was about missed results and deposit costs, not credit.",
  "Q4 results (Feb 15); 81-cent quarterly dividend", "Margins keep shrinking; slower loans", (-12,9,18), 'High', 'Income leader on sale'),
 ('O39.SI', "OCBC +1.3% to S$25.16 (RSI 35); the only local bank to beat in Q3.",
  "Q4 results (Feb 26)", "Margin squeeze", (-11,8,16), 'Medium', 'Income'),
 ('U11.SI', "UOB +1.2% to S$34.56, 23% off its high; cut margin guidance.", "Fee recovery", "More credit provisions", (-12,7,17), 'Medium', 'Oversold income'),
 ('S68.SI', "SGX +1.8% to S$20.82, 19% off its high; volatile markets lift its volumes.", "Monthly volume data", "Valuation (25x earnings)", (-12,8,18), 'Medium', 'Volatility winner'),
 ('AIY.SI', "iFAST +3.1% to S$7.66: fintech platform, revenue +23%, 30% off its high; ~49% analyst upside.", "HK pension business", "Market-driven volumes", (-18,13,36), 'Medium', 'Growth'),
]
P[('swing','fin','US')] = [
 ('V', "Visa flat at a record (RSI 58), +3.3% in five days.", "Holiday spending data", "Broad selling", (-7,2.5,7), 'High', 'Steady'),
 ('MA', "Mastercard +0.2%, at its record (RSI 53).", "Holiday spending data", "Broad selling", (-7,2.5,7), 'High', 'Steady'),
 ('JPM', "RSI 50; bank results start Jan 14.", "Results run-up", "Rates above 5%", (-9,3,9), 'Medium', 'Rebound into results'),
 ('GS', "RSI 53 into results.", "Results Jan 19", "Risk-off returns", (-10,3,11), 'Medium', 'Rebound'),
 ('SCHW', "Schwab -0.3%: higher rates lift its interest income; RSI 53, low swings.", "Monthly client metrics", "Market swings", (-8,3,9), 'Medium', 'Rate winner'),
]
P[('swing','fin','SGX')] = [
 ('D05.SI', "DBS +1.4% (RSI 33) as every STI name rose.", "Oversold bounce; dividend support", "Margin worries", (-6,3.5,8), 'High', 'Oversold income'),
 ('O39.SI', "OCBC +1.3% (RSI 35).", "Oversold bounce", "Margin squeeze", (-6,3,8), 'Medium', 'Oversold rebound'),
 ('U11.SI', "UOB +1.2% (RSI 43).", "Rebound", "Further downgrades", (-6,3,8), 'Medium', 'Oversold rebound'),
 ('AIY.SI', "iFAST +3.1%, +6.7% in five days (RSI 69).", "Momentum", "Market-driven volumes; overbought", (-8,2.5,11), 'Medium', 'Momentum'),
 ('S68.SI', "SGX +1.8% (RSI 48).", "Volume data", "Valuation", (-6,3,9), 'Medium', 'Rebound'),
]
P[('intraday','fin','US')] = [
 ('V', "Flat at a record; low swings.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'High', 'Defensive'),
 ('MA', "+0.2% to a record.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'High', 'Defensive'),
 ('JPM', "Flat; RSI 50.", "Results run-up", "Rates above 5%", (-2,0.1,2), 'Medium', 'Range'),
 ('BLK', "BlackRock -0.2%; results Jan 14.", "Results run-up", "Market swings", (-2,0.1,2), 'Medium', 'Range'),
 ('COIN', "Coinbase -1.7% to ~$96 as Bitcoin slid again (~-1.4%).", "Crypto bounce", "Bitcoin keeps sliding", (-5,0,5), 'Speculative', 'Pullback'),
]
P[('intraday','fin','SGX')] = [
 ('D05.SI', "+1.4% (RSI 33).", "Next session (Wed)", "Gives back after a broad rally", (-2,0,2), 'High', 'Bounce'),
 ('O39.SI', "+1.3%.", "Next session", "Margin worries", (-2,0,2), 'Medium', 'Range'),
 ('U11.SI', "+1.2%.", "Next session", "Margin worries", (-2,0,2), 'Medium', 'Range'),
 ('AIY.SI', "+3.1%.", "Next session", "Profit-taking", (-3,0,3), 'Medium', 'Momentum'),
 ('S68.SI', "+1.8%.", "Next session", "Small range", (-2,0,2), 'Medium', 'Range'),
]

# IPO tab (6-month view), all markets
P[('ipo','all','US')] = [
 ('SPCX', "SpaceX ~$155 (flat Tuesday), 14% above its $135 IPO price (RSI 80); filed with the FCC for a 605-satellite moon network (Yahoo).",
  "Starship progress; Colossus 3 data centre; orbital data-centre plans", "Valuation (58x); heavy capex; overbought", (-35,8,40), 'Medium', 'Mega-cap IPO'),
 ('ASBH', "American Savings Bank (IPO $16) flat at $18.27; low swings for a new stock, about 10x forward earnings.",
  "Q4 results", "Bank-sector selling", (-14,5,15), 'Medium', 'Steady post-IPO'),
 ('CHYM', "Chime (IPO $27) -4.1% to ~$32.3 (RSI 29), still 20% above its IPO price; no news found. No chip exposure.",
  "Member growth; Q4 results (Feb 24)", "Fintech credit cycle", (-22,7,25), 'Medium', 'Oversold post-IPO'),
 ('OIG', "Orion180 Insurance (IPO $12) -0.8% to $10.44: revenue +58%, about 14x forward earnings.",
  "Q4 results", "Catastrophe losses; small float", (-25,12,38), 'Medium', 'Below IPO price'),
 ('LYCA', "Lycia Therapeutics (IPO $18) flat at $46.03, 2% off its high and +43% in a month; ~22% analyst upside left.",
  "Pipeline updates", "Spike reverses; small float", (-45,0,40), 'Speculative', 'Parabolic'),
]

# ---------- Power & grid (data-center power) ----------
P[('long','pwr','US')] = [
 ('GEV', "GE Vernova ~$809 (-0.8%): gas turbines and grid gear sold out for years, revenue +27%. 31% off its high; ~36% analyst upside.", "Q4 results Jan 27", "AI-funding doubts; valuation (31x)", (-28,11,38), 'High', 'Quality at a discount'),
 ('VST', "Vistra ~$147 (-0.8%) after its nuclear-study news. About 15x forward earnings, 19% off its high.",
  "Amazon/X-Energy project details; power deals", "Project is only a study; RSI 68", (-25,10,33), 'High', 'Value with a catalyst'),
 ('CEG', "Constellation +1.4% to ~$279, +17% in a month; beat Q3 and raised guidance. 24% off its high.", "New long-term power deals", "Data-centre politics; PJM rules; RSI 72", (-22,9,28), 'Medium', 'Beat and raise'),
 ('PWR', "Quanta builds the grid: revenue +57%, 15% off its high; flat Tuesday. Less tied to any one AI customer.", "Utility capex plans", "Valuation (31x)", (-25,8,30), 'Medium', 'Grid builder'),
 ('ETN', "Eaton -0.9% to ~$333: electrical gear for data centres and utilities, 28% off its high; ~31% analyst upside.", "Q4 results Feb 2", "Data-centre orders slowing", (-22,10,28), 'Medium', 'Quality at a discount'),
]
P[('long','pwr','SGX')] = [
 ('U96.SI', "Sembcorp +0.9% to S$6.47 after the JPMorgan upgrade run; about 10x earnings, but RSI 84 and only ~5% below analyst targets.", "New contracts", "Overbought; little upside to targets", (-12,5,15), 'High', 'Upgraded value'),
 ('BN4.SI', "Keppel +1.5% to S$8.87: power, data centres and asset management; 33% off its high.", "M1 deal terms; asset sales", "Execution", (-14,10,25), 'Medium', 'Value'),
 ('DCRU.SI', "Digital Core REIT -1.1% to US$0.445: US data-centre REIT, cheap on earnings; RSI 69.", "Leasing news", "US 10-yr above 5%", (-18,9,26), 'Medium', 'Deep value'),
 ('AJBU.SI', "Keppel DC REIT +1% to S$2.09: data-centre rents, 13% off its high.", "Dividend", "Rates", (-10,7,17), 'Medium', 'Income'),
 ('544.SI', "CSE Global +4.9% to S$0.86, +6.8% in five days; electrification and data-centre work, 52% off its high.", "New orders", "Small and volatile", (-30,10,45), 'Speculative', 'Recovery'),
]
P[('swing','pwr','US')] = [
 ('CEG', "Constellation +1.4% (RSI 72), +17% in a month.", "Power deals", "Overbought", (-12,3,13), 'Medium', 'Trend'),
 ('GEV', "-0.8% (RSI 64); +10% in a month, 31% off its high.", "Q4 results Jan 27", "Rally fades", (-13,3.5,14), 'Medium', 'Trend'),
 ('VST', "Vistra -0.8% (RSI 68), +20% in a month.", "Project details", "Overbought", (-12,3,14), 'Medium', 'News momentum'),
 ('TLN', "Talen +0.2% to a record ~$445 (RSI 83), +24% in a month.", "Power deals", "Overbought; ~4% below analyst targets", (-12,1.5,12), 'Medium', 'Momentum, stretched'),
 ('NEE', "NextEra flat: lowest swings in the group; RSI 45.", "Defensive rotation", "Rates above 5%", (-6,2,7), 'Medium', 'Defensive'),
]
P[('swing','pwr','SGX')] = [
 ('BN4.SI', "Keppel +1.5% (RSI 68).", "Deal details; asset sales", "Execution", (-7,3,10), 'Medium', 'Trend'),
 ('AJBU.SI', "Keppel DC REIT +1% (RSI 71).", "Dividend support", "Rates", (-5,1.5,6), 'Medium', 'Range'),
 ('544.SI', "CSE Global +4.9%, +6.8% in five days.", "New orders", "Thin trading", (-15,2,14), 'Speculative', 'Breakout try'),
 ('DCRU.SI', "Digital Core REIT -1.1% (RSI 69).", "Support", "US rates", (-9,1.5,8), 'Medium', 'Trend'),
 ('U96.SI', "Sembcorp +0.9% (RSI 84) after the upgrade run.", "Contract news", "Profit-taking", (-6,0.5,6), 'Medium', 'Overbought'),
]
P[('intraday','pwr','US')] = [
 ('CEG', "+1.4%, best of the big power names.", "Follow-through", "Profit-taking", (-3,0.1,3), 'Medium', 'Momentum'),
 ('TLN', "+0.2% to a record.", "Momentum", "Profit-taking", (-3,0.1,3), 'Medium', 'Trend'),
 ('NEE', "Flat; low swings (RSI 45).", "Defensive bid", "Rates", (-1.5,0.1,1.5), 'Medium', 'Defensive'),
 ('GEV', "-0.8%.", "Dip buying", "AI hardware selling", (-3,0.1,3), 'Medium', 'Range'),
 ('PWR', "Quanta flat.", "Dip buying", "AI hardware selling", (-3,0.1,3), 'Medium', 'Range'),
]
P[('intraday','pwr','SGX')] = [
 ('BN4.SI', "+1.5%.", "Next session (Wed)", "Small range", (-2,0,2), 'Medium', 'Range'),
 ('AJBU.SI', "+1%.", "Next session", "Rate worries for REITs", (-1.2,0,1.2), 'Medium', 'Range'),
 ('U96.SI', "+0.9%; RSI 84.", "Next session", "Overbought", (-2,0,2), 'Medium', 'Cooling'),
 ('DCRU.SI', "-1.1%; RSI 69.", "Next session", "Thin trading", (-2.5,0,2.5), 'Medium', 'Range'),
 ('544.SI', "+4.9%.", "Next session", "Thin trading; gives back", (-4,0,4), 'Speculative', 'Momentum'),
]

# ---------- Defence & industrials ----------
P[('long','def','US')] = [
 ('GE', "GE Aerospace ~$354 (-1.3%): jet-engine services boom, revenue +16%, 7% off its high.", "Q4 results Jan 21", "Valuation (38x)", (-16,10,26), 'High', 'Quality'),
 ('RTX', "RTX ~$209 (-0.6%): missiles and engines, revenue +11%, steady; 7% off its high. Mideast and Cuba tension keep air-defence demand high.", "Q4 results Jan 26", "Engine issues; tensions ease", (-12,9,23), 'High', 'Core defence'),
 ('HWM', "Howmet ~$248 (-0.5%): jet-engine parts, revenue +29%; 15% off its high, +14% in a month.", "Aerospace build rates", "Valuation (38x)", (-20,11,30), 'Medium', 'Growth at a discount'),
 ('LHX', "L3Harris: space and missile sensors, 28% off its high; +0.2% Tuesday (RSI 67).", "Golden Dome contracts", "Budget fights", (-15,11,28), 'Medium', 'Value'),
 ('AVAV', "AeroVironment -1.9%, -10.5% in five days, but +34% in a month after a beat and raise (backlog $2.0B); still 67% off its high.", "Drone and counter-drone orders", "Volatile (8% daily swings)", (-32,10,42), 'Speculative', 'Turnaround confirmed'),
]
P[('long','def','SGX')] = [
 ('S63.SI', "ST Engineering +1.2% to S$9.40: record S$37.7B order book, revenue +11%; 18% off its high.", "Contract wins; FY results (Feb 26)", "Valuation (24x)", (-12,12,26), 'High', 'Quality on a dip'),
 ('BS6.SI', "Yangzijiang Shipbuilding +1.8% to S$4.60, about 7.8x earnings, revenue +36%; RSI 67, 13% off its high.", "New ship orders", "US port fees on Chinese ships", (-18,12,30), 'Medium', 'Value with momentum'),
 ('S59.SI', "SIA Engineering +0.7% to S$2.87: aircraft maintenance, 23% off its high.", "Air travel", "Revenue falling (-11%)", (-10,10,24), 'Medium', 'Recovery'),
 ('C52.SI', "ComfortDelGro +0.8% to S$1.24, about 14x earnings.", "Overseas contracts", "Slow growth", (-10,7,16), 'Medium', 'Steady'),
 ('H22.SI', "Hong Leong Asia +2.7% to S$1.94, +8.3% in five days since its iEdge Next 50 add: engines and building materials at about 7.9x earnings, 50% off its high.", "Results (Feb); index buying", "China demand", (-28,14,50), 'Speculative', 'Deep value'),
]
P[('swing','def','US')] = [
 ('RTX', "RTX +1.7% in five days (RSI 59), low swings.", "Air-defence orders", "Money rotates to tech", (-6,2,7), 'Medium', 'Steady'),
 ('GD', "General Dynamics flat, 4% off its high (RSI 54).", "Defence budget; jet deliveries", "Money rotates to tech", (-6,2.5,8), 'Medium', 'Trend'),
 ('NOC', "Northrop +0.5%, +2.8% in five days (RSI 55).", "Golden Dome; B-21", "Budget fights", (-7,2.5,8), 'Medium', 'Rotation into defence'),
 ('HII', "Huntington Ingalls +1.1% (RSI 65), 29% off its high; Navy shipbuilder.", "Shipbuilding budget", "Yard delays", (-8,2.5,9), 'Medium', 'Rebound'),
 ('HWM', "Howmet +14% in a month (RSI 67).", "Aerospace build rates", "Profit-taking", (-9,2.5,10), 'Medium', 'Momentum'),
]
P[('swing','def','SGX')] = [
 ('S63.SI', "ST Engineering +1.2% (RSI 65).", "Contract wins", "Holder selling", (-6,3.5,10), 'Medium', 'Trend'),
 ('BS6.SI', "Yangzijiang +1.8% (RSI 67).", "Orders", "Profit-taking; trade fees", (-8,2.5,10), 'Medium', 'Momentum'),
 ('H22.SI', "Hong Leong Asia +8.3% in five days on its index add (RSI 71).", "Index buying", "Gives back after inclusion", (-12,2,14), 'Speculative', 'Index add'),
 ('S59.SI', "SIA Engineering +0.7% (RSI 74).", "Air travel", "Slow growth; overbought", (-6,2,7), 'Medium', 'Recovery'),
 ('C52.SI', "ComfortDelGro +0.8% (RSI 50).", "Rebound", "Slow growth", (-6,2,6), 'Medium', 'Range'),
]
P[('intraday','def','US')] = [
 ('LMT', "Lockheed +0.6%, +2.9% in five days; Cuba keeps defence in focus.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'Medium', 'Defensive'),
 ('HII', "+1.1%, best of the defence primes.", "Follow-through", "Small range", (-2,0.1,2), 'Medium', 'Momentum'),
 ('GD', "Flat; low swings.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'Medium', 'Defensive'),
 ('RTX', "-0.6%; low swings.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'High', 'Defensive'),
 ('NOC', "+0.5%.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'Medium', 'Defensive'),
]
P[('intraday','def','SGX')] = [
 ('S63.SI', "+1.2%.", "Next session (Wed)", "Small range", (-2,0,2), 'Medium', 'Range'),
 ('BS6.SI', "+1.8%.", "Next session", "Profit-taking", (-2.5,0,2.5), 'Medium', 'Momentum'),
 ('H22.SI', "+2.7%.", "Next session", "Sell-the-news", (-3,0,3), 'Speculative', 'Index add'),
 ('S59.SI', "+0.7%.", "Next session", "Small range", (-1.5,0,1.5), 'Medium', 'Range'),
 ('C52.SI', "+0.8%.", "Next session", "Small range", (-2,0,2), 'Medium', 'Range'),
]

# ---------- Energy (oil and gas) ----------
P[('long','nrg','US')] = [
 ('XOM', "Exxon ~$163 (+0.9%), about 13x forward earnings, 13% off its high; +4.5% in five days.", "Buybacks; Q4 results Jan 29", "Oil falls back if Mideast and Cuba risk eases", (-17,7,20), 'High', 'Core energy'),
 ('CVX', "Chevron +0.9% to ~$215, +5.3% in five days: revenue +35%, 9% off its high.", "Hess integration; buybacks", "Oil falls back", (-18,7,22), 'Medium', 'Core energy'),
 ('LNG', "Cheniere: US gas exports on long contracts, so less tied to crude; +1.3% Tuesday, 4% off its high.", "New export capacity", "Gas price swings", (-15,7,20), 'Medium', 'Steady'),
 ('EOG', "EOG +1.4%: about 9x forward earnings, revenue +43%, 9% off its high.", "Buybacks", "Oil price drop", (-20,6,22), 'Medium', 'Value'),
 ('FANG', "Diamondback +0.9%: low-cost Permian producer at about 8.5x forward earnings; ~32% analyst upside.", "Buybacks", "Oil price drop", (-24,8,30), 'Speculative', 'Value, oil-sensitive'),
]
P[('long','nrg','SGX')] = [
 ('BN4.SI', "Keppel: energy infrastructure, data centres and asset management; 33% off its high, +1.5% Tuesday.", "Asset sales; M1 deal terms", "Execution", (-13,10,22), 'Medium', 'Value'),
 ('5E2.SI', "Seatrium +1.4% to S$1.42 (Longbridge: +2.1%, top STI gainer), +6.7% in five days; still 43% off its high. S$12.2B order book and ongoing buybacks.", "New orders; offshore wind work", "Contract delays", (-24,8,30), 'Speculative', 'Recovery attempt'),
 ('RE4.SI', "Geo Energy -4.3% to S$0.45, -5.3% since its iEdge Next 50 add. About 7x forward earnings.", "Firm coal prices", "Indonesian policy risk; volatile", (-35,6,40), 'Speculative', 'Index add fading'),
 ('5LY.SI', "Marco Polo Marine +4% to S$0.105 after its profit warning.", "FY results", "Profit falling; thin trading", (-30,3,30), 'Speculative', 'Broken growth'),
 ('5WH.SI', "Rex International flat at S$0.044; -77% from its high. No setup.", "None", "Further losses", (-32,-6,20), 'Speculative', 'Avoid'),
]
P[('swing','nrg','US')] = [
 ('CVX', "Chevron +0.9%, +5.3% in five days (RSI 53).", "Oil bid on Cuba and Hormuz risk", "Oil falls back", (-8,2.5,9), 'Medium', 'Oil momentum'),
 ('PSX', "Phillips 66 +3.1% to ~$262 (RSI 64): refiner, revenue +46%.", "Refining margins", "Margins ease", (-8,2,8), 'Medium', 'Momentum'),
 ('OXY', "Occidental +0.6% (RSI 46), 20% off its high; ~30% analyst upside.", "Oil bid", "Oil falls back", (-9,2.5,10), 'Medium', 'Rebound'),
 ('COP', "ConocoPhillips +1.4%, +5.5% in five days (RSI 55).", "Oil bid", "Oil falls back", (-9,2.5,9), 'Medium', 'Oil momentum'),
 ('XOM', "Exxon +0.9% (RSI 50).", "Oil bid", "Oil falls back", (-7,2.5,7), 'Medium', 'Quality'),
]
P[('intraday','nrg','US')] = [
 ('PSX', "+3.1%, refiners led energy.", "Follow-through", "Margins ease", (-2.5,0.1,2.5), 'Medium', 'Momentum'),
 ('MPC', "Marathon Petroleum +3.1%.", "Follow-through", "Margins ease", (-2.5,0.1,2.5), 'Medium', 'Momentum'),
 ('COP', "+1.4%.", "Oil bid", "Oil eases", (-2.5,0.1,2.5), 'Medium', 'Momentum'),
 ('CVX', "+0.9%.", "Oil bid", "Oil eases", (-2,0.1,2), 'Medium', 'Range'),
 ('XOM', "+0.9%.", "Oil bid", "Oil eases", (-2,0.1,2), 'Medium', 'Range'),
]
P[('swing','nrg','SGX')] = [
 ('5E2.SI', "Seatrium +1.4% (RSI 63), +6.7% in five days.", "Orders; buybacks", "Run fades", (-12,2,13), 'Speculative', 'Rebound'),
 ('BN4.SI', "Keppel +1.5% (RSI 68).", "Deal details", "Execution", (-7,3,10), 'Medium', 'Trend'),
 ('RE4.SI', "Geo Energy -4.3% as index buying faded.", "Coal prices", "More selling", (-15,1,16), 'Speculative', 'Post-index fade'),
 ('5LY.SI', "Marco Polo Marine +4% (RSI 62).", "Results detail", "More selling", (-15,2,15), 'Speculative', 'Post-warning'),
 ('5WH.SI', "Rex International: penny stock in a downtrend.", "None", "Further losses", (-12,-2,8), 'Speculative', 'Avoid'),
]
P[('intraday','nrg','SGX')] = [
 ('5E2.SI', "+1.4%.", "Next session (Wed)", "Profit-taking", (-4,0,4), 'Speculative', 'Momentum'),
 ('BN4.SI', "+1.5%.", "Next session", "Small range", (-2,0,2), 'Medium', 'Range'),
 ('RE4.SI', "-4.3%.", "Next session: bounce try", "Selling continues", (-6,0,6), 'Speculative', 'Pullback'),
 ('5LY.SI', "+4%.", "Next session", "Thin trading", (-5,0,5), 'Speculative', 'Range'),
 ('5WH.SI', "Flat; penny stock in a downtrend.", "None", "Further losses", (-5,-1,4), 'Speculative', 'Avoid'),
]

IPO_LIST = [
 # sym, name, ipo_date, ipo_price, sector, status
 # Renaissance calendar (week of Dec 28): no US IPOs scheduled this week or in the coming weeks.
 ('CTABU','ClearThink 2 Acquisition (SPAC; ~$150M; Lucid Capital Markets; filed Dec 28 per Renaissance)','2026-12-28',None,'fin','Filed'),
 ('SOTERIA','Soteria Battery Innovation Group (battery safety tech; filed for ~$18M IPO per Renaissance Dec 29; no ticker yet)','2026-12-29',None,'pwr','Filed'),
 ('FORP','Forest One Network (tech; ~$30M; Kingswood; filed Dec 23 per Renaissance)','2026-12-23',None,'ai','Filed'),
 ('RIGP','ReadySpaces (real estate; ~$100M; Siebert; filed Dec 23 per Renaissance)','2026-12-23',None,'fin','Filed'),
 ('ANT','Anthropic (Nasdaq: ANT; priced $83 vs $70-78 range; record close $155.07 Dec 18; next releases of up to ~303M shares Jan 5, then Jan 19 and Feb 2, per 24/7 Wall St.; not in our price feed)','2026-11-19',83.00,'ai','Listed'),
 ('LIS','LIS Technologies (Nasdaq; priced Dec 17 at $6, mid-range, ~$19M; +17.2% day one; +25% on Dec 24 after an NRC filing exemption, per StockTitan; not in our price feed)','2026-12-17',6.00,'pwr','Listed'),
 ('FFM','Fairmount Biotech Opportunities (stock-only SPAC; 7.5M shares at $10, ~$75M; Jefferies; trading from Dec 18 per IPOScoop)','2026-12-18',10.00,'hc','Listed'),
 ('LARSU','Laris Growth Acquisition (SPAC; 15M units at $10, ~$150M; BTIG; trading from Dec 18 per IPOScoop)','2026-12-18',10.00,'fin','Listed'),
 ('FFGG','FF Global Holdings (Nasdaq; $4-6; range set Dec 23 per StreetAlpha; no date)','2026-12-23',None,'fin','Filed'),
 ('YHTE','Primagrove ($4-6, 6.3M shares, ~$31.5M; MarketBeat dated Dec 21; pricing not confirmed)','2026-12-21',None,'fin','Expected'),
 ('KACQ.U','Kartoon Studios Acquisition (SPAC; NYSE; priced $115M IPO at $10 a unit, per Renaissance Dec 16)','2026-12-16',10.00,'fin','Listed'),
 ('RGNA','RegenLab USA (Nasdaq; 2.5M shares at $6-8; ~$18M; StoneX; dropped from MarketBeat and IPOScoop calendars)','2026-12-14',None,'hc','Expected'),
 ('JUDYU','Judys Acquisition (SPAC; ~$105M; tech, health and logistics; Arc Group Securities; filed week of Dec 7 per Renaissance)','2026-12-11',None,'fin','Filed'),
 ('MW','Tailored Brands (~$500M; refreshed filing with updated financials, per Renaissance Dec 11)','2026-12-11',None,'fin','Filed'),
 ('DDR','Artios Pharma (UK oncology biotech; filed ~$100M Nasdaq IPO; Jefferies; per Renaissance Dec 18; no terms)','2026-12-18',None,'hc','Filed'),
 ('DIAG','Diagonal Therapeutics (filed ~$100M IPO; JP Morgan; per Renaissance Dec 18; no terms)','2026-12-18',None,'hc','Filed'),
 ('SOUD','Hacker Interstellar (NYSE; $10.50-11.50; range set Dec 10 per StreetAlpha; no date)','2026-12-10',None,'ai','Filed'),
 ('LSTM','LibertyStream Infrastructure Partners (lithium extraction tech; $20M Nasdaq uplisting at a ~$95M market cap; 2.9M shares at $6-8; Lake Street; no date)','2026-12-08',None,'pwr','Filed'),
 ('KATX','KAT Construction Services (NYSE American; 3.0M shares at $5-7, ~$18M; range set Dec 2 per StreetAlpha; no date)','2026-12-02',None,'def','Filed'),
 ('ALZZ','ALGOBIZZ (Nasdaq; $4-6; range set Nov 25 per StreetAlpha; no date)','2026-11-25',None,'ai','Filed'),
 ('VME','VME Companies (Nasdaq; 4.0M shares at $4-5, ~$18M; Kingswood; range set Nov 10 per StreetAlpha; no date)','2026-11-10',None,'def','Filed'),
 ('TRCX','Tracx Logis (terms filed: $18-22, 1.0M shares, ~$20M, Nasdaq; MarketBeat date Dec 7; not confirmed priced)','2026-12-07',None,'ai','Filed'),
 ('RACV','Research Alliance Corp. V (SPAC; $10; Leerink; +3% day one, $10.42 on Dec 9)','2026-12-02',10.00,'hc','Listed'),
 ('FBLL','Football Manager SPAC (units at $10; ~$80M; Nasdaq; flat day one)','2026-12-04',10.00,'fin','Listed'),
 ('SBE','SB Energy (AI infrastructure; ~$5B on Nasdaq; filed, no terms; still on file into 2027 per Renaissance)','2026-12-15',None,'pwr','Filed'),
 ('AGKO','Aggreko (power for AI infrastructure; ~$1.5B on NYSE; filed, no terms)','2026-12-15',None,'pwr','Filed'),
 ('WELA','Wella (beauty; ~$500M on NYSE; filed, no terms)','2026-12-15',None,'hc','Filed'),
 ('TFP','TFP Group (specialty insurance MGA; ~$350M on NYSE; filed, no terms)','2026-12-15',None,'fin','Filed'),
 ('MDRN','Modern Mining Technology (NYSE American; filed Dec 15-22 per StreetAlpha; no terms)','2026-12-22',None,'nrg','Filed'),
 ('BLSR','BluGlass (Nasdaq; laser maker; filed Dec 15-22 per StreetAlpha; no terms)','2026-12-22',None,'ai','Filed'),
 ('DODC','DayOne Data Centers (delayed on AI-buildout concerns; reportedly looking to early 2027 per Renaissance)','2027-01-15',None,'ai','Postponed'),
 ('NSCL','Nscale (IPO delayed to 2027 per Reuters; West Virginia build paused Dec 10, restart aimed for Q1 2027)','2027-01-15',None,'ai','Postponed'),
 ('ABGC','American Barrick Gold (Barrick gold carve-out; ~$6B on NYSE; still on file into 2027 per Renaissance, not launched)','2026-12-01',None,'nrg','Filed'),
 ('CORE','Core Specialty (specialty P&C insurer; ~$250M on NYSE; not launched)','2026-12-01',None,'fin','Filed'),
 ('RZRA','Rezera ($11-13 range, 16.7M shares, ~$200M; Jefferies/TD Cowen; postponed Nov 13; StreetAlpha still lists it as expected)','2026-11-12',None,'hc','Postponed'),
 ('VVVV','vVardis (dental tech; NYSE; priced below range, -8% on day one)','2026-11-13',18.00,'hc','Listed'),
 ('WWB','Windward Bio (Nasdaq; priced at midpoint, +68% on day one)','2026-11-13',17.00,'hc','Listed'),
 ('AGLT','Agility Robotics (merger listing with Churchill Capital XI; holders approved Nov 2; close not confirmed)','2026-11-05',None,'ai','Expected'),
 ('LYCA','Lycia Therapeutics (flat Dec 29, 2% off its high)','2026-10-23',18.00,'hc','Listed'),
 ('CTY','City Therapeutics (-9.6% Dec 29, -15.5% in five days)','2026-10-16',18.00,'hc','Listed'),
 ('AMRO','Amaero','2026-10-15',4.25,'ai','Listed'),
 ('IAM','Iambic Therapeutics (-11% in five days)','2026-10-15',16.00,'hc','Listed'),
 ('RTSN','Retension Pharmaceuticals','2026-10-09',12.00,'hc','Listed'),
 ('TRXB','TRex Bio (-5.0% Dec 29; +108% in a month)','2026-10-09',14.00,'hc','Listed'),
 ('ACCV','Accelevation Holdings (+37% in a month; RSI 83)','2026-09-30',18.00,'ai','Listed'),
 ('ADRX','ADARx Pharmaceuticals','2026-09-25',17.00,'hc','Listed'),
 ('ETRA','Electra Therapeutics (-7.0% Dec 29, -12.9% in five days)','2026-09-18',15.00,'hc','Listed'),
 ('OIG','Orion180 Insurance Group','2026-09-18',12.00,'fin','Listed'),
 ('ASBH','American Savings Bank','2026-09-16',16.00,'fin','Listed'),
 ('SPCX','SpaceX (main lock-up ended Dec 8)','2026-06-12',135.00,'ai','Listed'),
 ('KLAR','Klarna','2025-09-10',40.00,'fin','Listed'),
 ('FIG','Figma','2025-07-31',33.00,'ai','Listed'),
 ('CHYM','Chime','2025-06-12',27.00,'fin','Listed'),
 ('CRCL','Circle','2025-06-05',31.00,'fin','Listed'),
 ('CRWV','CoreWeave','2025-03-28',40.00,'ai','Listed'),
]

SERENITY = {'NVDA','SPCX','AXTI','LITE','COHR','NBIS','MU','AVGO','AAOI','AEHR','GLW','SNDK','POET','IREN','TSEM','MRVL','AMD','ARM','INTC','TSM','CRDO','CRWV','ORCL','HOOD'}

# Dec 30 run: x.com can't be fetched. trackserenity.com day pages list posts to Dec 29 16:03 UTC (homepage 'Updated' stamp reads
# Dec 28 20:31 UTC and lags the day pages). Summaries are our own words; tickers are the tracker's tags. Dates are UTC.
X_POSTS = [
 ('2026-12-29','SIVE COHR TSEM AXTI', "Via tracker (trackserenity): asked for his runner-up optical picks, ranks Sivers first, then Coherent, then Tower; honourable mentions for AXT, Soitec and IQE. Says markets underrate photonics growth."),
 ('2026-12-29','SIVE AAOI POET STM', "Via tracker (trackserenity): calls Sivers his favourite optical stock for 2027, citing laser shortages and demand growth; says it is not advice."),
 ('2026-12-29','S', "Via tracker (trackserenity): notes Sherritt rose about 92% in one day on Cuba regime-change bets; in a reply says he holds no position, sees high risk and is only sharing thoughts."),
 ('2026-12-28','AAOI AVGO COHR LITE MRVL SIVE', "Via tracker (trackserenity): cites a Shanghai Securities News report of 800G and 1.6T optical transceiver price hikes and points to Marvell and Broadcom chips and lasers as bottlenecks."),
 ('2026-12-28','CVX XOM MTZ NCLH', "Via tracker (trackserenity): a 'thought exercise, not advice' on which listed companies could gain if US pressure leads to regime change in Cuba; tags include Chevron, Exxon, MasTec and Norwegian Cruise. Earlier posts read the Havana strike as part of a wider regime-change push."),
 ('2026-12-27','COHR SIVE STM', "Via tracker (trackserenity): says Western laser supply is tight through 2028 and a filing shows CW laser chips in short supply, which he sees as bullish for merchant laser makers such as Sivers."),
 ('2026-12-25','KLIN', "Via tracker (trackserenity): flags a take-private offer for Klingelnberg at CHF 12.50, far below its 2018 IPO price, and links it to humanoid-robot gear suppliers; calls the price disappointing."),
 ('2026-12-23','NVDA QCOM', "Via tracker (trackserenity): argues MediaTek was Nvidia's route into edge AI, which could pressure Qualcomm in robotics and edge markets; says he owns neither."),
 ('2026-12-23','AXTI COHR LITE', "Via tracker (trackserenity): restates the indium-phosphide substrate bottleneck behind AXT and says the chip-export bill and possible Chinese countermeasures add supply risk for COHR and LITE."),
 ('2026-12-22','NVDA', "Via tracker (trackserenity): says Ibiden's substrate capacity is reportedly near sold out to about 2035, and argues upstream supply chains matter more than total AI capex."),
]

EVENTS = [
 ('2026-12-28','Macro','S&P -0.16% to 7,418.97, Nasdaq -0.38% to 25,090.63, Dow -0.11% to 50,481.92, Russell -0.34%', "US struck a naval shipyard in Havana aimed at Cuba's drone and missile program; Trump says more strikes only if Cuba retaliates. Two tankers were struck near Oman (StockTitan). VIX ~15.4, 10-yr ~5.04%, Brent -0.8% to $87.53. Sources: AP, Yahoo Finance, Coinpaper."),
 ('2026-12-28','AI','Pentagon moves to drop China\'s CXMT from its 1260H list', "Micron and SK Hynix fell (Yahoo). ASML +3.9%, Lam +3.3% in our feed."),
 ('2026-12-28','SGX','STI +0.04% to 4,827.81 (MT Newswires; Business Times)', "iEdge Next 50 changes took effect: Hong Leong Asia +2.7%, UltraGreen.ai -4.9%."),
 ('2026-12-29','Macro','S&P -0.34%, Nasdaq -0.61%, Dow -0.05% (StockTitan, citing AP/Yahoo)', "Second straight loss; the S&P's 50-day average fell below its 200-day ('death cross'), first since Apr 2025. 10-yr ~5.07% after a weak 7-yr auction (bid-to-cover 2.30, lowest since Dec 2021). Yahoo intraday: VIX ~15.8, Brent near $88, Bitcoin ~-1.4%; Jan Fed hike odds ~82%."),
 ('2026-12-29','AI','Micron -4.5% on target cuts; SMH chip fund -1.7%', "Wells Fargo cut its target to $860 from $1,400 (Invezz also reports a downgrade to Equal Weight); Morgan Stanley to $1,000, Argus and TD Cowen to $1,200. TrendForce sees Q1 DRAM contract prices up only 3-8% (Yahoo/GuruFocus). Alphabet -1.6% after disclosing code was copied from a Gemini test environment."),
 ('2026-12-29','Health','Moderna +6.9% after an appeals-court patent win', "The Federal Circuit ruled Moderna immune from Arbutus/Genevant claims on government-bought COVID doses, sparing up to $1.3B in further settlement payments; Arbutus -18% (Yahoo/Investing.com; Axios; StockTitan)."),
 ('2026-12-29','SGX','STI +1.28% to 4,889.53, all 30 STI names up (Trading Economics; Longbridge)', "DBS +1.4% to S$62.17, OCBC +1.3%, UOB +1.2%, Keppel +1.6%, SGX +1.9%; Seatrium +2.1% top STI gainer (Longbridge). Gainers 377, losers 162."),
 ('2026-12-30','Macro','FOMC minutes (Dec 8-9 meeting), 2pm ET', "The Fed raised rates a quarter point to 4.00-4.25% on Dec 9; markets price ~82-85% odds of another hike Jan 27 (CoinLive via Longbridge; Yahoo)."),
 ('2027-01-01','AI','Export Controls Modernization Act takes effect', "Bars licences for top AI chips to China; China has threatened 'resolute countermeasures' (StockTitan; Invezz)."),
 ('2027-01-01','Macro',"New Year's Day: US and SGX markets closed", ""),
 ('2027-01-05','IPO','Anthropic: up to ~303M more shares can be sold', "Further releases Jan 19 and Feb 2 (24/7 Wall St.). Also Jan 5: US JOLTS job openings."),
 ('2027-01-08','Macro','US December jobs report', ""),
 ('2027-01-10','Macro',"China's suspension of its Oct 2025 rare-earth export controls runs to this date", "The trade truce itself runs to Jul 10, 2027; watch for any Chinese response to the export law."),
 ('2027-01-13','Macro','US December CPI', ""),
 ('2027-01-14','AI','TSMC Q4 results; JPMorgan, Citi, Wells Fargo, Morgan Stanley, BlackRock results', ""),
 ('2027-01-27','Macro','Fed decision (Jan 26-27 meeting)', "Markets price ~82-85% odds of a 25bp hike to 4.25-4.50%."),
]
