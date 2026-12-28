# Analyst picks for 2026-12-29 SGT, run Tue Dec 29 06:11 SGT (snapshot 2026-12-28 20:17 UTC: US = Mon Dec 28 at 3:15pm ET, ~45 min
# before the close; SGX = Mon Dec 28 close).
# Fields: sym, thesis, catalyst, risk, (low, base, high) % expected move, conviction, setup
# Horizons: long = 12 months, swing = ~4 weeks, intraday = next session (US Tue Dec 29; SGX Tue Dec 29), ipo = 6 months.
# Mon Dec 28 US close (AP; Yahoo Finance): S&P 500 -0.16% to 7,418.97; Nasdaq -0.38% to 25,090.63; Dow -0.11% to 50,481.92;
#   Russell 2000 -0.34% to 2,692.19; VIX ~15.4. 10-yr ~5.04%. WTI ~$80 (-0.9%); Brent -0.8% to $87.53 (Coinpaper).
#   The US struck a naval shipyard in Havana, aimed at Cuba's drone and missile program (White House); Trump said no more strikes
#   are planned unless Cuba retaliates. Airlines and cruise lines fell early.
#   Sunday Dec 27: Trump said he will NOT sign the Export Controls Modernization Act but will let it become law without his signature
#   (ABC News); China threatened retaliation, reportedly weighing rare-earth curbs. Rare-earth stocks rose (USAR, MP).
#   DoD is removing CXMT from its 1260H list; Micron and SK Hynix fell on it (Yahoo). Bitcoin ~-1.8%.
# SGX Mon Dec 28: STI +0.04% to 4,827.81 (MT Newswires; Business Times via Longbridge). Seatrium -2.1% (worst STI name); DBS +0.3%,
#   UOB +0.1%, OCBC flat; Hong Leong Asia +2.7% on its first day in the iEdge Next 50; UltraGreen.ai -4.9% on its exit.
# Our feed's biggest moves Monday: TRex Bio +12.3%, Moderna -7.4% (no confirmed reason found; still ~+700% this year), ASML +3.9%,
#   Lam +3.3% (no news found); AXT -4.2%, AeroVironment -3.7%, Coinbase -3.6%, SMCI -3.6%, Circle -3.4%, Robinhood -3.3%.
# SGX volume ratios in today's feed read 5-15x across nearly every name, which looks like a feed artefact, so we don't cite them.
# Next: FOMC minutes Wed Dec 30; US and SGX closed Fri Jan 1.
P = {}

# ---------- AI & chips ----------
P[('long','ai','US')] = [
 ('TSM', "Makes almost every leading AI chip, whoever designs it. ~$347 (-0.3% Monday), 29% off its high at about 15x forward earnings; analysts see ~70% upside. Little direct China exposure in the export bill.",
  "Q4 results Jan 14", "Taiwan geopolitics; export law pressures allies", (-24,13,36), 'High', 'Core holding'),
 ('AVGO', "Broadcom ~$402 (+0.9%); revenue +97%, 17% off its high, about 13x forward earnings. Custom chips for US clouds, not China.",
  "Custom-chip ramps (OpenAI, Anthropic, Meta); Q1 results (Mar 3)", "Very overbought (RSI 87); AI hardware selling", (-25,10,37), 'High', 'Leader, stretched'),
 ('MU', "Micron ~$743 (-2.2%), about 4x forward earnings; revenue +366% and HBM sold out for 2027. Fell as the Pentagon drops China's CXMT from its blacklist, a possible new rival. -7.8% in five days.",
  "HBM supply deals; buyback", "Memory pricing turns; CXMT gains access", (-45,10,50), 'Medium', 'Cycle leader, more risk'),
 ('NVDA', "Nvidia ~$142 (+0.2%), 41% off its high at about 9x forward earnings. The export bill now becomes law without Trump's signature, so China sales of top chips stay barred; probe and S&P downgrade remain.",
  "CES (Jan); Q4 results Feb 24", "China retaliation; probe findings", (-36,12,48), 'Medium', 'Cheap leader under a cloud'),
 ('ASML', "Only maker of the most advanced chip-printing machines; +3.9% to ~$1,396, 30% off its high. The new law pushes the Netherlands to tighten China sales.",
  "Q4 orders Jan 27", "Lost China orders; machine delays", (-25,8,30), 'Medium', 'Quality, policy risk'),
]
P[('long','ai','SGX')] = [
 ('V03.SI', "Venture S$14.45 (-0.7% Monday), 23% off its high; net cash, low swings. Analysts see ~30% upside.",
  "FY results (Feb 25)", "Slow revenue growth (+7%)", (-12,10,24), 'High', 'Steady value'),
 ('5DD.SI', "Micro-Mechanics +1.3% to S$2.35: revenue +45%, 39% off its high.",
  "Q1 FY27 results; chip recovery", "Small and thinly traded", (-24,10,36), 'Medium', 'Growth at a discount'),
 ('558.SI', "UMS +0.6% to S$1.68; revenue +61%, 43% off its high. Parts for chip-equipment makers, which the US law targets in China.",
  "Chip-equipment spending outlook", "China sales curbs on US equipment", (-32,9,42), 'Medium', 'Equipment supplier'),
 ('E28.SI', "Frencken +0.6% to S$1.65; modules for chip and medical equipment, 53% off its high.",
  "Equipment recovery", "Flat revenue", (-26,9,36), 'Medium', 'Recovery'),
 ('AWX.SI', "AEM +1.1% to S$4.65; RSI 29, 58% off its high. Analyst targets look stale after the Jefferies cut.",
  "Court filings; FY results (Feb)", "Cohu lawsuit; share loss to Advantest", (-45,4,48), 'Speculative', 'Downgraded, legal overhang'),
]
P[('swing','ai','US')] = [
 ('TSM', "TSMC ~$347 (RSI 53), flat over the month; results Jan 14 are the next test.", "Q4 results Jan 14", "China retaliation headlines", (-11,3.5,12), 'Medium', 'Pullback in leader'),
 ('ASML', "+3.9% Monday (RSI 56), leading a chip-equipment bounce (Lam +3.3%, Applied +1.9%); no news found.", "Q4 orders Jan 27", "Bounce fades; China curbs", (-12,3,13), 'Medium', 'Rebound'),
 ('MU', "Micron -7.8% in five days to ~$743 (RSI 58) at about 4x forward earnings.", "HBM news; dip buyers", "CXMT headlines; memory selling", (-16,3.5,18), 'Medium', 'Pullback in uptrend'),
 ('NVDA', "+0.2% Monday (RSI 60); held up as the bill became a done deal.", "CES (Jan)", "China countermeasures; probe headlines", (-15,3,16), 'Medium', 'Rebound, headline risk'),
 ('AVGO', "Broadcom +33% in a month; RSI 87 is very stretched.", "Target raises", "Overbought; sector selling", (-12,1,10), 'Medium', 'Relative strength, stretched'),
]
P[('swing','ai','SGX')] = [
 ('V03.SI', "Venture -0.7% (RSI 60); low swings.", "Defensive bid", "Profit-taking", (-5,2,7), 'High', 'Defensive'),
 ('5DD.SI', "Micro-Mechanics +1.3% (RSI 48).", "Results; chip recovery", "Thin trading", (-8,2.5,10), 'Medium', 'Range'),
 ('558.SI', "UMS +0.6% (RSI 48).", "Chip rebound", "China curbs", (-11,2.5,11), 'Medium', 'Pullback'),
 ('E28.SI', "Frencken +0.6% (RSI 50).", "Chip rebound", "Flat revenue", (-9,2,10), 'Medium', 'Base building'),
 ('AWX.SI', "AEM +1.1% (RSI 29), -21% in a month.", "Washout bounce", "More downgrades; lawsuit", (-15,2,16), 'Speculative', 'Oversold'),
]
P[('intraday','ai','US')] = [
 ('ASML', "+3.9% Monday; chip equipment bounced.", "Follow-through", "Bounce fades", (-3,0.1,3), 'Medium', 'Momentum'),
 ('NVDA', "+0.2%; shrugged off the bill news.", "Dip buying", "China countermeasure headlines", (-4,0.1,4), 'Medium', 'Range'),
 ('TSM', "-0.3% (RSI 53); less China exposure than US chip designers.", "Dip buying", "Export headlines", (-3,0.2,3), 'Medium', 'Range'),
 ('LRCX', "Lam +3.3% to ~$185, still 57% off its high.", "Follow-through", "China revenue curbs", (-4,0.1,4), 'Medium', 'Bounce'),
 ('MU', "-2.2% on the CXMT blacklist news.", "Dip buyers", "More CXMT headlines", (-4,0,4), 'Medium', 'Pullback'),
]
P[('intraday','ai','SGX')] = [
 ('V03.SI', "-0.7%; low swings.", "Next session (Tue)", "Small range", (-2,0.1,2), 'Medium', 'Defensive'),
 ('5DD.SI', "+1.3%.", "Next session", "Thin trading", (-3,0,3), 'Medium', 'Range'),
 ('558.SI', "+0.6%.", "Next session: follows US equipment names", "China curbs", (-3,0.1,3), 'Medium', 'Range'),
 ('E28.SI', "+0.6%.", "Next session", "Small range", (-3,0.1,3), 'Medium', 'Range'),
 ('AWX.SI', "+1.1%; RSI 29.", "Next session: bounce try", "Lawsuit headlines", (-5,0,5), 'Speculative', 'Oversold'),
]

# ---------- Health ----------
P[('long','hc','US')] = [
 ('LLY', "Obesity-drug leader: revenue +39%, 7% off its high; flat Monday at ~$1,349, RSI 25.",
  "Orforglipron launch; Q4 results (Feb 3)", "Drug-price policy; new rivals", (-16,8,25), 'High', 'Defensive growth'),
 ('VRTX', "Vertex ~$524 (-0.3%): steady growth (+12%), 7% off its high, low swings; about 26x forward earnings.",
  "Pain-drug launch; kidney data", "Valuation", (-14,8,22), 'Medium', 'Steady growth'),
 ('MRK', "Merck ~$138 (-0.3%), about 16x forward earnings, 12% off its high; analysts see ~17% upside.",
  "Keytruda subcutaneous rollout; melanoma vaccine review", "Keytruda patent cliff (2028)", (-14,7,19), 'Medium', 'Value'),
 ('GILD', "Gilead +1.6% to ~$166 after last week's FDA approval; about 16x forward earnings.",
  "Myeloma cell-therapy launch; Q4 results (Feb 9)", "Slow uptake; drug-price policy", (-14,7,21), 'Medium', 'New approval'),
 ('MDGL', "Madrigal ~$452 (-0.8%): liver drug Rezdiffra growing fast (revenue +50%); 25% off its high, ~53% analyst upside.",
  "Script data; EU rollout", "Competition from GLP-1 drugs", (-24,14,45), 'Medium', 'Growth'),
]
P[('long','hc','SGX')] = [
 ('Q0F.SI', "IHH runs hospitals across Asia; flat at S$2.30, 25% off its high. Analysts see ~37% upside.", "Q4 results (Feb 25)", "Currency swings", (-12,10,24), 'Medium', 'Regional leader'),
 ('C2PU.SI', "Parkway Life REIT +0.5% to S$4.07: hospital leases, 5% off its high, lowest swings in the group.", "Dividend; rent reviews", "US 10-yr above 5%", (-10,6,15), 'Medium', 'Defensive income'),
 ('H02.SI', "Haw Par (Tiger Balm) about 10x earnings with a large cash and investment pile; S$12.44 (-0.6%), 32% off its high.", "Results (Feb 25)", "Revenue down 8%", (-12,7,17), 'Medium', 'Value'),
 ('BSL.SI', "Raffles Medical flat at S$0.845; 21% off its high.", "Results (Feb 22)", "Shrinking revenue (-7%)", (-10,7,17), 'Medium', 'Recovery'),
 ('AP4.SI', "Riverstone -0.7% to S$0.73 (RSI 39); new CEO since Dec 1.", "New CEO's plans", "Glove price competition", (-15,8,22), 'Medium', 'Value'),
]
P[('swing','hc','US')] = [
 ('LLY', "Defensive leader, 7% off its high; RSI 25.", "Orforglipron news", "Money returns to chips", (-8,3,10), 'High', 'Oversold quality'),
 ('GILD', "+1.6% Monday, +6% in five days; holding the approval gap.", "Launch news", "Gap fades", (-7,3,9), 'Medium', 'News momentum'),
 ('JNJ', "J&J +1% (RSI 36), 9% off its high; low swings.", "Q4 results Jan 26", "Talc litigation", (-6,2.5,7), 'Medium', 'Oversold defensive'),
 ('ABBV', "AbbVie +0.3% (RSI 57), 2% off its high; new obesity licence.", "Deal details", "Drug-price policy", (-7,3,9), 'Medium', 'Defensive'),
 ('INSM', "Sanofi agreed to pay $175 cash; the stock is ~$170.2, a 2.8% gap. Close expected H1 2027.", "Deal approvals", "Deal breaks (falls back toward ~$120)", (-30,1.5,5), 'Medium', 'Merger arbitrage'),
]
P[('intraday','hc','US')] = [
 ('LLY', "Flat; low swings (1.2% a day), RSI 25.", "Defensive bid", "Small range", (-2,0.2,2), 'High', 'Oversold bounce'),
 ('INSM', "Trades under the $175 cash offer.", "Spread narrows", "Deal risk", (-1,0.1,1), 'High', 'Merger arbitrage'),
 ('GILD', "+1.6%.", "Follow-through", "Small range", (-2,0.1,2), 'Medium', 'Momentum'),
 ('MRNA', "Moderna -7.4% to ~$232 with no confirmed reason found; ~+700% this year; the average analyst target sits ~27% below the price.", "Bounce try", "Profit-taking continues", (-6,-0.5,5), 'Speculative', 'Breakdown, avoid chasing'),
 ('JNJ', "+1% (RSI 36).", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'Medium', 'Oversold defensive'),
]
P[('swing','hc','SGX')] = [
 ('Q0F.SI', "IHH flat (RSI 46), +5.5% in five days.", "Results", "Ringgit swings", (-6,3,9), 'Medium', 'Rebound'),
 ('C2PU.SI', "Parkway Life REIT (RSI 61).", "Defensive bid", "Rates", (-4,2,6), 'Medium', 'Defensive'),
 ('H02.SI', "Haw Par (RSI 42); cash-rich.", "Support", "Low growth", (-5,2,6), 'Medium', 'Value'),
 ('BSL.SI', "Raffles Medical flat (RSI 63).", "Support", "Low growth", (-5,2,6), 'Medium', 'Range'),
 ('QC7.SI', "Q&M Dental +4.5% to S$0.465 (RSI 77), +12% in five days; no news found.", "Momentum", "Thin, small stock; overbought", (-9,1,10), 'Speculative', 'Momentum spike'),
]
P[('intraday','hc','SGX')] = [
 ('Q0F.SI', "Flat.", "Next session (Tue)", "Small range", (-2,0.1,2), 'Medium', 'Range'),
 ('C2PU.SI', "+0.5%.", "Next session", "Rate worries (US 10-yr 5%)", (-1.5,0,1.5), 'Medium', 'Defensive'),
 ('BSL.SI', "Flat.", "Next session", "Small range", (-1.5,0.1,1.5), 'Medium', 'Range'),
 ('AP4.SI', "-0.7%.", "Next session", "Small range", (-2,0.1,2), 'Medium', 'Range'),
 ('H02.SI', "-0.6%.", "Next session", "Small range", (-1.5,0,1.5), 'Medium', 'Range'),
]

# ---------- Finance ----------
P[('long','fin','US')] = [
 ('JPM', "Best-run US bank, about 12x forward earnings, 15% off its high (RSI 46); analysts see ~19% upside. Flat Monday.", "Q4 results Jan 14", "10-yr above 5%; more Fed hikes", (-16,8,22), 'High', 'Core holding'),
 ('V', "Visa: steady growth (+13%), at a record (flat Monday). No chip, crypto or China exposure.", "Holiday spending", "Card-fee regulation", (-12,6,18), 'High', 'Defensive growth'),
 ('GS', "About 11x forward earnings, 29% off its high; -0.3% Monday. Leads the big tech IPOs and deals.",
  "Q4 results Jan 19; deal fees", "Market swings hit deals", (-24,9,28), 'Medium', 'Cyclical value'),
 ('SE', "Sea: revenue +43%, $1B buyback; -1% Monday, +14% in a month but still 47% off its high. ~69% analyst upside.",
  "Q4 results (Mar 2)", "Credit costs at Monee; competition", (-30,15,50), 'Medium', 'Oversold growth'),
 ('NU', "Nubank -1.5% Monday: revenue +34%, 30% off its high, about 13x forward earnings.", "Q4 results (Feb 24)", "Brazil credit; strong dollar", (-30,13,45), 'Medium', 'Growth at a discount'),
]
P[('long','fin','SGX')] = [
 ('D05.SI', "DBS S$61.25 (+0.2%); RSI 26, 22% off its high, ~25% analyst upside. Selling was about missed results and deposit costs, not credit.",
  "Q4 results (Feb 15); 81-cent quarterly dividend", "Margins keep shrinking; slower loans", (-12,9,18), 'High', 'Income leader on sale'),
 ('O39.SI', "OCBC S$24.81 (-0.2%; RSI 28); the only local bank to beat in Q3.",
  "Q4 results (Feb 26)", "Margin squeeze", (-11,8,16), 'Medium', 'Income'),
 ('U11.SI', "UOB -0.2% to S$34.08, 24% off its high; cut margin guidance.", "Fee recovery", "More credit provisions", (-12,7,17), 'Medium', 'Oversold income'),
 ('S68.SI', "SGX flat at S$20.45, 20% off its high; volatile markets lift its volumes.", "Monthly volume data", "Valuation (25x earnings)", (-12,8,18), 'Medium', 'Volatility winner'),
 ('AIY.SI', "iFAST +1.1% to S$7.45: fintech platform, revenue +23%, 32% off its high; ~53% analyst upside.", "HK pension business", "Market-driven volumes", (-18,13,36), 'Medium', 'Growth'),
]
P[('swing','fin','US')] = [
 ('V', "Visa flat at a record (RSI 61), +4.4% in five days.", "Holiday spending data", "Broad selling", (-7,2.5,7), 'High', 'Steady'),
 ('MA', "Mastercard -0.3%, just under its record (RSI 55).", "Holiday spending data", "Broad selling", (-7,2.5,7), 'High', 'Steady'),
 ('JPM', "RSI 46; bank results start Jan 14.", "Results run-up", "Rates above 5%", (-9,3,9), 'Medium', 'Rebound into results'),
 ('GS', "RSI 56 into results.", "Results Jan 19", "Risk-off returns", (-10,3,11), 'Medium', 'Rebound'),
 ('SCHW', "Schwab -0.4%: higher rates lift its interest income; RSI 62, low swings.", "Monthly client metrics", "Market swings", (-8,3,9), 'Medium', 'Rate winner'),
]
P[('swing','fin','SGX')] = [
 ('D05.SI', "DBS RSI 26, +3.3% in five days.", "Oversold bounce; dividend support", "Margin worries", (-6,3.5,8), 'High', 'Oversold income'),
 ('O39.SI', "OCBC RSI 28.", "Oversold bounce", "Margin squeeze", (-6,3,8), 'Medium', 'Oversold rebound'),
 ('U11.SI', "UOB RSI 35.", "Rebound", "Further downgrades", (-6,3,8), 'Medium', 'Oversold rebound'),
 ('AIY.SI', "iFAST +1.1%, +5.4% in five days (RSI 64).", "Momentum", "Market-driven volumes", (-8,3,12), 'Medium', 'Rebound'),
 ('S68.SI', "SGX flat (RSI 48).", "Volume data", "Valuation", (-6,3,9), 'Medium', 'Pullback'),
]
P[('intraday','fin','US')] = [
 ('V', "Flat; low swings.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'High', 'Defensive'),
 ('MA', "-0.3%, near its record.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'High', 'Defensive'),
 ('JPM', "Flat; RSI 46.", "Results run-up", "Rates above 5%", (-2,0.1,2), 'Medium', 'Range'),
 ('APO', "Apollo +0.8%, the best big US finance name Monday; 23% off its high.", "Follow-through", "Private-credit worries", (-2.5,0.1,2.5), 'Medium', 'Rebound'),
 ('COIN', "Coinbase -3.6% to ~$98 as Bitcoin fell ~2%; gave back part of last week's +9.5%.", "Crypto bounce", "Bitcoin keeps sliding (-45% this year)", (-5,0,5), 'Speculative', 'Pullback'),
]
P[('intraday','fin','SGX')] = [
 ('D05.SI', "+0.2% (RSI 26).", "Next session (Tue)", "Selling resumes", (-2,0.1,2), 'High', 'Bounce'),
 ('O39.SI', "-0.2%.", "Next session", "Margin worries", (-2,0.1,2), 'Medium', 'Range'),
 ('U11.SI', "-0.2%.", "Next session", "Margin worries", (-2,0.1,2), 'Medium', 'Range'),
 ('AIY.SI', "+1.1%.", "Next session", "Risk-off", (-3,0.1,3), 'Medium', 'Momentum'),
 ('S68.SI', "Flat.", "Next session", "Small range", (-2,0.1,2), 'Medium', 'Range'),
]

# IPO tab (6-month view), all markets
P[('ipo','all','US')] = [
 ('SPCX', "SpaceX ~$154 (-0.7% Monday), 14% above its $135 IPO price (RSI 83); held up after its main lock-up ended Dec 8.",
  "Starship progress; Colossus 3 data centre; orbital data-centre plans", "Valuation (56x); heavy capex; overbought", (-35,8,40), 'Medium', 'Mega-cap IPO'),
 ('CHYM', "Chime (IPO $27) ~$33.6 (-1.3%), 24% above its IPO price, 9% off its high. No chip exposure.",
  "Member growth; Q4 results (Feb 24)", "Fintech credit cycle", (-20,7,25), 'Medium', 'Post-IPO uptrend'),
 ('ASBH', "American Savings Bank (IPO $16) +1.3% to $18.43; low swings for a new stock, about 10x forward earnings.",
  "Q4 results", "Bank-sector selling", (-14,5,15), 'Medium', 'Steady post-IPO'),
 ('OIG', "Orion180 Insurance (IPO $12) +0.6% to $10.47: revenue +58%, about 14x forward earnings.",
  "Q4 results", "Catastrophe losses; small float", (-25,12,38), 'Medium', 'Below IPO price'),
 ('LYCA', "Lycia Therapeutics (IPO $18) -1.8% to $45.97, 2% off its high and +46% in a month; ~22% analyst upside left.",
  "Pipeline updates", "Spike reverses; small float", (-45,0,40), 'Speculative', 'Parabolic'),
]

# ---------- Power & grid (data-center power) ----------
P[('long','pwr','US')] = [
 ('GEV', "GE Vernova ~$812 (-0.2%): gas turbines and grid gear sold out for years, revenue +27%. 31% off its high; ~35% analyst upside.", "Q4 results Jan 27", "AI-funding doubts; valuation (31x)", (-28,11,38), 'High', 'Quality at a discount'),
 ('VST', "Vistra ~$148 (-0.8%), +5.5% in five days after its nuclear-study news. About 15x forward earnings, 18% off its high.",
  "Amazon/X-Energy project details; power deals", "Project is only a study; RSI 70", (-25,10,33), 'High', 'Value with a catalyst'),
 ('CEG', "Constellation ~$275 (-2.0%); beat Q3 and raised guidance. 25% off its high.", "New long-term power deals", "Data-centre politics; PJM rules", (-22,9,28), 'Medium', 'Beat and raise'),
 ('PWR', "Quanta builds the grid: revenue +57%, 15% off its high; +0.2% Monday. Less tied to any one AI customer.", "Utility capex plans", "Valuation (31x)", (-25,8,30), 'Medium', 'Grid builder'),
 ('ETN', "Eaton flat at ~$335: electrical gear for data centres and utilities, 27% off its high; ~30% analyst upside.", "Q4 results Feb 2", "Data-centre orders slowing", (-22,10,28), 'Medium', 'Quality at a discount'),
]
P[('long','pwr','SGX')] = [
 ('U96.SI', "Sembcorp -0.9% to S$6.39 after the JPMorgan upgrade run; about 10x earnings, but RSI 80 and only ~6% below analyst targets.", "New contracts", "Overbought; little upside to targets", (-12,5,15), 'High', 'Upgraded value'),
 ('BN4.SI', "Keppel -0.3% to S$8.73: power, data centres and asset management; 34% off its high.", "M1 deal terms; asset sales", "Execution", (-14,10,25), 'Medium', 'Value'),
 ('DCRU.SI', "Digital Core REIT flat at US$0.445: US data-centre REIT, cheap on earnings; RSI 75.", "Leasing news", "US 10-yr above 5%", (-18,9,26), 'Medium', 'Deep value'),
 ('AJBU.SI', "Keppel DC REIT flat at S$2.07: data-centre rents, 13% off its high.", "Dividend", "Rates", (-10,7,17), 'Medium', 'Income'),
 ('544.SI', "CSE Global +0.6% to S$0.815 on its first day out of the iEdge Next 50; electrification and data-centre work, 54% off its high.", "New orders", "Small and volatile", (-30,10,45), 'Speculative', 'Recovery'),
]
P[('swing','pwr','US')] = [
 ('VST', "Vistra +5.5% in five days (RSI 70).", "Project details", "Overbought", (-12,3,14), 'Medium', 'News momentum'),
 ('GEV', "-0.2% Monday (RSI 66); +14% in a month, 31% off its high.", "Q4 results Jan 27", "Rally fades", (-13,3.5,14), 'Medium', 'Trend'),
 ('TLN', "Talen +0.5% to a record $441 (RSI 80), +25% in a month.", "Power deals", "Overbought; ~5% below analyst targets", (-12,2,12), 'Medium', 'Momentum, stretched'),
 ('NRG', "NRG -1.4%, +17% in a month (RSI 67).", "Power deals", "Power prices", (-13,3,14), 'Medium', 'Trend'),
 ('NEE', "NextEra +0.3%: lowest swings in the group; RSI 39.", "Defensive rotation", "Rates above 5%", (-6,2,7), 'Medium', 'Oversold defensive'),
]
P[('swing','pwr','SGX')] = [
 ('BN4.SI', "Keppel -0.3% (RSI 63).", "Deal details; asset sales", "Execution", (-7,3,10), 'Medium', 'Rebound'),
 ('AJBU.SI', "Keppel DC REIT flat (RSI 60).", "Dividend support", "Rates", (-5,2,6), 'Medium', 'Range'),
 ('DCRU.SI', "Digital Core REIT +4.7% in five days (RSI 75).", "Support", "US rates; overbought", (-9,1.5,8), 'Medium', 'Trend'),
 ('544.SI', "CSE Global +8% in five days, held up through its index exit.", "New orders", "Thin trading", (-15,2,14), 'Speculative', 'Base building'),
 ('U96.SI', "Sembcorp -0.9% (RSI 80) after the upgrade run.", "Contract news", "Profit-taking", (-6,0.5,6), 'Medium', 'Overbought'),
]
P[('intraday','pwr','US')] = [
 ('TLN', "+0.5% to a record.", "Momentum", "Profit-taking", (-3,0.1,3), 'Medium', 'Trend'),
 ('VRT', "Vertiv +0.4% (RSI 57), 50% off its high.", "Dip buying", "AI hardware selling", (-4,0.1,4), 'Medium', 'Range'),
 ('NEE', "+0.3%; low swings (RSI 39).", "Defensive bid", "Rates", (-1.5,0.1,1.5), 'Medium', 'Defensive'),
 ('GEV', "-0.2%.", "Dip buying", "AI hardware selling", (-3,0.1,3), 'Medium', 'Range'),
 ('VST', "-0.8% after +5.5% in five days.", "Dip buying", "Profit-taking", (-3,0.1,3), 'Medium', 'Holding gains'),
]
P[('intraday','pwr','SGX')] = [
 ('BN4.SI', "-0.3%.", "Next session (Tue)", "Small range", (-2,0.1,2), 'Medium', 'Range'),
 ('AJBU.SI', "Flat.", "Next session", "Rate worries for REITs", (-1.2,0,1.2), 'Medium', 'Range'),
 ('U96.SI', "-0.9%; RSI 80.", "Next session", "Overbought", (-2,0,2), 'Medium', 'Cooling'),
 ('DCRU.SI', "Flat; RSI 75.", "Next session", "Thin trading", (-2.5,0,2.5), 'Medium', 'Range'),
 ('544.SI', "+0.6% on its index-exit day.", "Next session", "Thin trading", (-4,0,4), 'Speculative', 'Range'),
]

# ---------- Defence & industrials ----------
P[('long','def','US')] = [
 ('GE', "GE Aerospace ~$360 (-0.2%): jet-engine services boom, revenue +16%, 6% off its high.", "Q4 results Jan 21", "Valuation (39x)", (-16,10,26), 'High', 'Quality'),
 ('RTX', "RTX ~$211 (-0.3%): missiles and engines, revenue +11%, steady; 7% off its high. Mideast and Cuba tension keep air-defence demand high.", "Q4 results Jan 26", "Engine issues; tensions ease", (-12,9,23), 'High', 'Core defence'),
 ('HWM', "Howmet ~$250 (-0.1%): jet-engine parts, revenue +29%; 15% off its high, +18% in a month.", "Aerospace build rates", "Valuation (38x)", (-20,11,30), 'Medium', 'Growth at a discount'),
 ('LHX', "L3Harris: space and missile sensors, 28% off its high; -0.4% Monday, +3.6% in five days.", "Golden Dome contracts", "Budget fights", (-15,11,28), 'Medium', 'Value'),
 ('AVAV', "AeroVironment -3.7% but +43% in a month after a beat and raise (backlog $2.0B); still 67% off its high.", "Drone and counter-drone orders", "Volatile (8% daily swings)", (-32,10,42), 'Speculative', 'Turnaround confirmed'),
]
P[('long','def','SGX')] = [
 ('S63.SI', "ST Engineering -0.1% to S$9.28: record S$37.7B order book, revenue +11%; 19% off its high.", "Contract wins; FY results (Feb 26)", "Valuation (24x)", (-12,12,26), 'High', 'Quality on a dip'),
 ('BS6.SI', "Yangzijiang Shipbuilding +0.2% to S$4.53, about 7.6x earnings, revenue +36%; RSI 72, 14% off its high.", "New ship orders", "US port fees on Chinese ships", (-18,12,30), 'Medium', 'Value with momentum'),
 ('S59.SI', "SIA Engineering +0.4% to S$2.85: aircraft maintenance, 23% off its high.", "Air travel", "Revenue falling (-11%)", (-10,10,24), 'Medium', 'Recovery'),
 ('C52.SI', "ComfortDelGro +1.7% to S$1.23, about 14x earnings.", "Overseas contracts", "Slow growth", (-10,7,16), 'Medium', 'Steady'),
 ('H22.SI', "Hong Leong Asia +2.7% to S$1.89 on its first day in the iEdge Next 50: engines and building materials at about 7.7x earnings, 51% off its high.", "Results (Feb); index buying", "China demand", (-28,14,50), 'Speculative', 'Deep value'),
]
P[('swing','def','US')] = [
 ('RTX', "RTX +4.5% in five days (RSI 63), low swings.", "Air-defence orders", "Money rotates to tech", (-6,2,7), 'Medium', 'Steady'),
 ('GD', "General Dynamics flat, 4% off its high (RSI 59).", "Defence budget; jet deliveries", "Money rotates to tech", (-6,2.5,8), 'Medium', 'Trend'),
 ('NOC', "Northrop +3.8% in five days (RSI 54).", "Golden Dome; B-21", "Budget fights", (-7,2.5,8), 'Medium', 'Rotation into defence'),
 ('HWM', "Howmet +18% in a month (RSI 70).", "Aerospace build rates", "Profit-taking", (-9,2.5,10), 'Medium', 'Momentum'),
 ('KTOS', "Kratos -1.9% (RSI 67), 75% off its high; ~115% analyst upside.", "Drone contracts", "Dilution", (-18,4,20), 'Speculative', 'Rebound'),
]
P[('swing','def','SGX')] = [
 ('S63.SI', "ST Engineering flat (RSI 65).", "Contract wins", "Holder selling", (-6,3.5,10), 'Medium', 'Trend'),
 ('BS6.SI', "Yangzijiang +0.2% (RSI 72).", "Orders", "Profit-taking; trade fees", (-8,2.5,10), 'Medium', 'Momentum'),
 ('H22.SI', "Hong Leong Asia +2.7%, +6.7% in five days on its index add (RSI 68).", "Index buying", "Gives back after inclusion", (-12,3,14), 'Speculative', 'Index add'),
 ('S59.SI', "SIA Engineering +0.4% (RSI 68).", "Air travel", "Slow growth", (-6,2.5,7), 'Medium', 'Recovery'),
 ('C52.SI', "ComfortDelGro +1.7% (RSI 48).", "Rebound", "Slow growth", (-6,2,6), 'Medium', 'Range'),
]
P[('intraday','def','US')] = [
 ('LMT', "Lockheed +0.1%, +4.1% in five days; Cuba strike keeps defence in focus.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'Medium', 'Defensive'),
 ('RTX', "-0.3%; low swings.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'High', 'Defensive'),
 ('GD', "Flat; low swings.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'Medium', 'Defensive'),
 ('GE', "-0.2%.", "Dip buying", "Small range", (-2,0.1,2), 'Medium', 'Range'),
 ('AXON', "Axon -1.7% after +26% in a month.", "Dip buying", "Profit-taking", (-4,0,4), 'Speculative', 'Cooling'),
]
P[('intraday','def','SGX')] = [
 ('S63.SI', "-0.1%.", "Next session (Tue)", "Small range", (-2,0.1,2), 'Medium', 'Range'),
 ('BS6.SI', "+0.2%.", "Next session", "Profit-taking", (-2.5,0,2.5), 'Medium', 'Momentum'),
 ('H22.SI', "+2.7% on its index-add day.", "Next session", "Sell-the-news", (-3,0,3), 'Speculative', 'Index add'),
 ('S59.SI', "+0.4%.", "Next session", "Small range", (-1.5,0.1,1.5), 'Medium', 'Range'),
 ('C52.SI', "+1.7%.", "Next session", "Small range", (-2,0,2), 'Medium', 'Range'),
]

# ---------- Energy (oil and gas) ----------
P[('long','nrg','US')] = [
 ('XOM', "Exxon ~$161 (+0.6%), about 13x forward earnings, 14% off its high; +4.5% in five days.", "Buybacks; Q4 results Jan 29", "Oil falls back if Mideast and Cuba risk eases", (-17,7,20), 'High', 'Core energy'),
 ('CVX', "Chevron +1.5% to ~$213 after the Cuba strike: revenue +35%, 10% off its high.", "Hess integration; buybacks", "Oil falls back", (-18,7,22), 'Medium', 'Core energy'),
 ('LNG', "Cheniere: US gas exports on long contracts, so less tied to crude; -0.4% Monday, 5% off its high.", "New export capacity", "Gas price swings", (-15,7,20), 'Medium', 'Steady'),
 ('EOG', "EOG +0.3%: about 9x forward earnings, revenue +43%, 11% off its high.", "Buybacks", "Oil price drop", (-20,6,22), 'Medium', 'Value'),
 ('FANG', "Diamondback +0.2%: low-cost Permian producer at about 8.5x forward earnings; ~33% analyst upside.", "Buybacks", "Oil price drop", (-24,8,30), 'Speculative', 'Value, oil-sensitive'),
]
P[('long','nrg','SGX')] = [
 ('BN4.SI', "Keppel: energy infrastructure, data centres and asset management; 34% off its high, -0.3% Monday.", "Asset sales; M1 deal terms", "Execution", (-13,10,22), 'Medium', 'Value'),
 ('5E2.SI', "Seatrium -2.1% to S$1.40, the worst STI name Monday, after an +11% run; still 44% off its high. S$12.2B order book and ongoing buybacks.", "New orders; offshore wind work", "No-news run keeps fading; contract delays", (-24,8,30), 'Speculative', 'Recovery attempt'),
 ('RE4.SI', "Geo Energy flat at S$0.47 on its first day in the iEdge Next 50. About 7.4x forward earnings.", "Firm coal prices", "Indonesian policy risk; volatile", (-35,6,40), 'Speculative', 'Index add'),
 ('5LY.SI', "Marco Polo Marine S$0.101 (-1%) after a profit warning.", "FY results", "Profit falling; thin trading", (-30,3,30), 'Speculative', 'Broken growth'),
 ('5WH.SI', "Rex International flat at S$0.044; -77% from its high. No setup.", "None", "Further losses", (-32,-6,20), 'Speculative', 'Avoid'),
]
P[('swing','nrg','US')] = [
 ('CVX', "Chevron +1.5%, +6.2% in five days (RSI 51).", "Oil bid on Cuba and Mideast risk", "Oil falls back", (-8,2.5,9), 'Medium', 'Oil momentum'),
 ('OXY', "Occidental +0.9% (RSI 44), 20% off its high; ~31% analyst upside.", "Oil bid", "Oil falls back", (-9,2.5,10), 'Medium', 'Rebound'),
 ('SLB', "SLB +0.4%, +5.4% in five days (RSI 49).", "Oil bid", "Oil falls back", (-9,3,10), 'Medium', 'Rebound'),
 ('COP', "ConocoPhillips +0.8% (RSI 52).", "Oil bid", "Oil falls back", (-9,2.5,9), 'Medium', 'Oil momentum'),
 ('XOM', "Exxon +0.6% (RSI 49).", "Oil bid", "Oil falls back", (-7,2.5,7), 'Medium', 'Quality'),
]
P[('intraday','nrg','US')] = [
 ('CVX', "+1.5%, best of the big oil names.", "Follow-through", "Oil eases", (-2,0.1,2), 'Medium', 'Momentum'),
 ('OXY', "+0.9%.", "Oil bid", "Oil eases", (-2.5,0.1,2.5), 'Medium', 'Momentum'),
 ('COP', "+0.8%.", "Oil bid", "Oil eases", (-2.5,0.1,2.5), 'Medium', 'Momentum'),
 ('XOM', "+0.6%.", "Oil bid", "Oil eases", (-2,0.1,2), 'Medium', 'Range'),
 ('PSX', "Phillips 66 +0.7%: refiner, revenue +46%.", "Refining margins", "Small range", (-2,0.1,2), 'Medium', 'Range'),
]
P[('swing','nrg','SGX')] = [
 ('RE4.SI', "Geo Energy flat on its index-add day.", "Index buying", "Gives back after inclusion", (-15,2,18), 'Speculative', 'Index add'),
 ('5E2.SI', "Seatrium -2.1% (RSI 66) after an +11% run.", "Orders; buybacks", "No-news run fades", (-12,1.5,13), 'Speculative', 'Pullback after breakout'),
 ('BN4.SI', "Keppel -0.3% (RSI 63).", "Deal details", "Execution", (-7,3,10), 'Medium', 'Rebound'),
 ('5LY.SI', "Marco Polo Marine -1% (RSI 52).", "Results detail", "More selling", (-15,2,15), 'Speculative', 'Post-warning'),
 ('5WH.SI', "Rex International: penny stock in a downtrend.", "None", "Further losses", (-12,-2,8), 'Speculative', 'Avoid'),
]
P[('intraday','nrg','SGX')] = [
 ('5E2.SI', "-2.1%, worst STI name Monday.", "Next session (Tue): bounce try", "Profit-taking continues", (-5,0,5), 'Speculative', 'Pullback'),
 ('RE4.SI', "Flat on its index-add day.", "Next session", "Sell-the-news", (-6,0,6), 'Speculative', 'Index add'),
 ('BN4.SI', "-0.3%.", "Next session", "Small range", (-2,0.1,2), 'Medium', 'Range'),
 ('5LY.SI', "-1%.", "Next session", "Thin trading", (-5,0,5), 'Speculative', 'Range'),
 ('5WH.SI', "Flat; penny stock in a downtrend.", "None", "Further losses", (-5,-1,4), 'Speculative', 'Avoid'),
]

IPO_LIST = [
 # sym, name, ipo_date, ipo_price, sector, status
 ('ANT','Anthropic (Nasdaq: ANT; priced $83 vs $70-78 range; +10.9% Dec 23 to $152.91 after Jefferies top-pick call, per Motley Fool; next ~303M-share lock-up release Jan 5; not in our price feed)','2026-11-19',83.00,'ai','Listed'),
 ('LIS','LIS Technologies (Nasdaq; priced Dec 17 at $6, mid-range, ~$19M; +17.2% day one; +25% on Dec 24 after an NRC filing exemption, per StockTitan; not in our price feed)','2026-12-17',6.00,'pwr','Listed'),
 ('FFM','Fairmount Biotech Opportunities (stock-only SPAC; 7.5M shares at $10, ~$75M; Jefferies; trading from Dec 18 per IPOScoop)','2026-12-18',10.00,'hc','Listed'),
 ('LARSU','Laris Growth Acquisition (SPAC; 15M units at $10, ~$150M; BTIG; trading from Dec 18 per IPOScoop)','2026-12-18',10.00,'fin','Listed'),
 ('FFGG','FF Global Holdings (Nasdaq; $4-6; range set Dec 23 per StreetAlpha; no date)','2026-12-23',None,'fin','Filed'),
 ('YHTE','Primagrove ($4-6, 6.3M shares, ~$31.5M; MarketBeat dated Dec 21; pricing not confirmed)','2026-12-21',None,'fin','Expected'),
 ('KACQ.U','Kartoon Studios Acquisition (SPAC; NYSE; 11.5M units at $10, ~$115M, dated Dec 16 on MarketBeat; pricing not confirmed)','2026-12-16',10.00,'fin','Expected'),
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
 ('LYCA','Lycia Therapeutics (-1.8% Dec 28, 2% off its high)','2026-10-23',18.00,'hc','Listed'),
 ('CTY','City Therapeutics (+3.1% Dec 28 after -24% in five days)','2026-10-16',18.00,'hc','Listed'),
 ('AMRO','Amaero','2026-10-15',4.25,'ai','Listed'),
 ('IAM','Iambic Therapeutics (-12% in five days)','2026-10-15',16.00,'hc','Listed'),
 ('RTSN','Retension Pharmaceuticals','2026-10-09',12.00,'hc','Listed'),
 ('TRXB','TRex Bio (+12.3% Dec 28, no news found; +126% in a month)','2026-10-09',14.00,'hc','Listed'),
 ('ACCV','Accelevation Holdings (+54% in a month; RSI 87)','2026-09-30',18.00,'ai','Listed'),
 ('ADRX','ADARx Pharmaceuticals (-3.7% Dec 28)','2026-09-25',17.00,'hc','Listed'),
 ('ETRA','Electra Therapeutics (-11.5% in five days)','2026-09-18',15.00,'hc','Listed'),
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

# Dec 29 run: x.com can't be fetched. trackserenity.com shows posts to Dec 28 16:57 (its 'Updated' stamp reads Dec 28 09:12 UTC, so
# timing is uncertain); serenitystock.com shows nothing after Dec 18. Summaries are our own words; tickers are the tracker's tags. Dates are UTC.
X_POSTS = [
 ('2026-12-28','CVX XOM MTZ NCLH', "Via tracker (trackserenity): a 'thought exercise, not advice' on which listed companies could gain if US pressure leads to regime change in Cuba; tags include Chevron, Exxon, MasTec and Norwegian Cruise. Earlier posts read the Havana strike as part of a wider regime-change push and note Trump's threat of a bigger strike if Cuba responds."),
 ('2026-12-27','COHR SIVE STM', "Via tracker (trackserenity): says Western laser supply is tight through 2028 and a filing shows CW laser chips in short supply, which he sees as bullish for merchant laser makers such as Sivers."),
 ('2026-12-25','KLIN', "Via tracker (trackserenity): flags a take-private offer for Klingelnberg at CHF 12.50, far below its 2018 IPO price, and links it to humanoid-robot gear suppliers; calls the price disappointing."),
 ('2026-12-23','NVDA QCOM', "Via tracker (trackserenity): argues MediaTek was Nvidia's route into edge AI, which could pressure Qualcomm in robotics and edge markets; says he owns neither."),
 ('2026-12-23','AXTI COHR LITE', "Via tracker (trackserenity): restates the indium-phosphide substrate bottleneck behind AXT and says the congressional chip bill and possible Chinese countermeasures add supply risk for COHR and LITE."),
 ('2026-12-23','AGLT', "Via tracker (trackserenity): notes Agility Robotics is up 171% in a month and calls it his favourite US humanoid name; thinks humanoids only now became a 2027 theme."),
 ('2026-12-23','AXTI', "Via tracker (trackserenity): answers critics about drawdowns by pointing to large year-to-date gains in Sivers, IQE, AXT and Soitec."),
 ('2026-12-22','NVDA', "Via tracker (trackserenity): says Ibiden's substrate capacity is reportedly near sold out to about 2035, and argues upstream supply chains matter more than total AI capex."),
 ('2026-12-22','SIVE', "Via tracker (trackserenity): highlights a first $5.8M order for about 1M lasers from Sivers and sees laser demand growing to over 4B units a year by 2031."),
 ('2026-12-22','AMZN', "Via tracker (trackserenity): makes a case for Riber's chip-growth reactors, linked to STMicro's expansion tied to Amazon supply deals."),
 ('2026-12-19','HSAI', "Via tracker: points to Robosense's +309% robotics-lidar growth and Hesai's +51% as a read-through for robot demand; prefers Western lidar names."),
]

EVENTS = [
 ('2026-12-24','Macro','Half-day: S&P +0.7% to 7,430.93, Nasdaq +0.6%, Dow +0.9% to 50,539.15', "US-China trade truce extended to Jul 10, 2027 (Bessent, Greer; China confirmed). Sources: Company Chronicle, StockTitan."),
 ('2026-12-24','SGX','Half-day: STI +0.4% to 4,825.70, up ~2.4% on the week (Business Today)', "Fourth straight gain."),
 ('2026-12-25','Macro','Christmas: US, UK, European and SGX markets closed', ""),
 ('2026-12-27','AI','Trump says he will not sign the chip-export bill but will let it become law', "Says the Export Controls Modernization Act \"does serious damage\" to US-China relations (ABC News; Yahoo). It bars licences for top chips such as Nvidia Blackwell to China, needs 15 days' notice to Congress for H200-class sales, and limits Chinese access through cloud providers. China threatened retaliation, reportedly rare-earth curbs."),
 ('2026-12-28','Macro','S&P -0.16% to 7,418.97, Nasdaq -0.38% to 25,090.63, Dow -0.11% to 50,481.92, Russell -0.34%', "US struck a naval shipyard in Havana aimed at Cuba's drone and missile program; Trump says more strikes only if Cuba retaliates. Airlines and cruise lines fell early. VIX ~15.4, 10-yr ~5.04%, Brent -0.8% to $87.53, Bitcoin ~-2%. Sources: AP, Yahoo Finance, Coinpaper."),
 ('2026-12-28','AI','Chips mixed: equipment up, memory down', "Our feed: ASML +3.9%, Lam +3.3%, Applied +1.9%; Micron -2.2% as the Pentagon moves to drop China's CXMT from its 1260H list (Yahoo); AXT -4.2%. Rare-earth stocks rose (USA Rare Earth, MP)."),
 ('2026-12-28','Health','Moderna -7.4% to ~$232', "No confirmed reason found; still ~+700% this year (Yahoo)."),
 ('2026-12-28','SGX','STI +0.04% to 4,827.81 (MT Newswires; Business Times)', "DBS +0.3%, UOB +0.1%, OCBC flat; Seatrium -2.1% (worst STI name). iEdge Next 50 changes took effect: Hong Leong Asia +2.7%, UltraGreen.ai -4.9%."),
 ('2026-12-30','Macro','FOMC minutes (December meeting)', ""),
 ('2027-01-01','Macro',"New Year's Day: US and SGX markets closed", ""),
 ('2027-01-05','IPO','Anthropic: next ~303M-share lock-up release', ""),
 ('2027-01-08','Macro','US December jobs report', ""),
 ('2027-01-10','Macro',"China's suspension of its Oct 2025 rare-earth export controls runs to this date", "The trade truce itself runs to Jul 10, 2027; watch for any Chinese response to the export law."),
 ('2027-01-14','AI','TSMC Q4 results; JPMorgan, Citi, Wells Fargo, Morgan Stanley, BlackRock results', ""),
 ('2027-01-27','Macro','Fed meeting', "Markets priced ~80% odds of another 25bp hike (Newsquawk, mid-December)."),
]
