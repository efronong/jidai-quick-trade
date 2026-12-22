# Analyst picks for 2026-12-23 SGT, run Wed Dec 23 06:15 SGT (snapshot 2026-12-22 22:09 UTC: SGX = Tue Dec 22 close (16:55 SGT);
# US = Tue Dec 22 at 3:55pm ET, five minutes before the close).
# Fields: sym, thesis, catalyst, risk, (low, base, high) % expected move, conviction, setup
# Horizons: long = 12 months, swing = ~4 weeks, intraday = rest of session (US) / next session (SGX), ipo = 6 months.
# Tue Dec 22 US close (AP via BNN Bloomberg; The Company Chronicle): S&P 500 -0.42% to 7,318.07 (four-day win streak ends);
#   Nasdaq -1.08% to 24,745.98; Dow -0.04% to 49,781.23; Russell 2000 -0.7%; Philadelphia chip index -4.57% to 9,662.63.
#   Cause: the House passed the chip-export bill 331-0 on Dec 21 after the Senate; it now goes to President Trump (signing timing unclear, per Invezz).
#   It tightens tracking of advanced chips, limits Chinese access to US computing abroad and presses the Netherlands and Japan to curb
#   equipment sales to China. China's commerce ministry warned of countermeasures.
#   Nvidia -4.6% to ~$134.9: Congress probing chips reaching China; S&P Global cut its credit rating (Chronicle: to AA-, negative outlook).
#   AXT -15% (makes its wafers in China; retaliation risk), Coherent -12%, Tower -9%, Marvell -7.6%, AMD -5.8%, AMAT -5.6%, Micron -3.3%,
#   Broadcom -2.7%; Cadence -13.9%, Synopsys -10.7%. ASML -3.2% in Amsterdam. Seoul -2.2% (Samsung, SK Hynix -3%+).
#   Gilead +3.8% on FDA accelerated approval of its myeloma cell therapy with Arcellx; Legend Biotech -14% on that rival approval.
#   Brent +3.6% to $93.90 (AP); ConocoPhillips +2.2%, energy ETF +1.5%. 10-yr ~5.01-5.02%. Gold ~$3,613 (-0.6%).
#   AP: Fed officials expect to hike at least twice more next year as oil lifts inflation; consumer confidence fell more than expected.
# SGX Tue Dec 22 (Longbridge / Business Times): STI +0.2% to 4,784.02; banks slightly lower (DBS S$60.50); AEM -4.4%, the worst Next 50 stock.
# Next: US final Q3 GDP and jobless claims Wed Dec 23; US early close Thu Dec 24; US and SGX shut Fri Dec 25.
P = {}

# ---------- AI & chips ----------
P[('long','ai','US')] = [
 ('TSM', "Makes almost every leading AI chip, whoever designs it. ~$347 (-3% Tuesday), 28% off its high, about 15x forward earnings; analysts see ~70% upside. Little direct China exposure in the new bill.",
  "Q4 results Jan 14", "Taiwan geopolitics; export bill pressures allies", (-24,13,36), 'High', 'Core holding'),
 ('AVGO', "Broadcom ~$389, held up best of the big chip names Tuesday (-2.7%); revenue +97%, 19% off its high. Custom chips for US clouds, not China.",
  "Custom-chip ramps (OpenAI, Anthropic, Meta); Q1 results (Mar 3)", "Customer funding stress; AI hardware selling", (-25,12,40), 'High', 'Leader, results confirmed'),
 ('MU', "Micron ~$774 (-3.3%), about 4x forward earnings; revenue +366% and HBM sold out for 2027. The export bill adds to the NAND licence worry it flagged.",
  "HBM supply deals; buyback", "Memory pricing turns; export rules", (-45,10,50), 'Medium', 'Cycle leader, more risk'),
 ('NVDA', "Nvidia ~$134.9 (-4.6%), 44% off its high at about 8x forward earnings. New headwinds: the export bill, a congressional probe and an S&P credit downgrade.",
  "CES (Jan); Q4 results Feb 24", "Bill signed into law; probe findings", (-38,13,50), 'Medium', 'Cheap leader under a cloud'),
 ('ASML', "Only maker of the most advanced chip-printing machines; ~$1,350 (-4.2%), 32% off its high. The bill pushes the Netherlands to tighten China sales.",
  "Q4 orders Jan 27", "Lost China orders; machine delays", (-24,9,32), 'Medium', 'Quality, policy risk'),
]
P[('long','ai','SGX')] = [
 ('V03.SI', "Venture S$14.54 (-1.1% Tuesday), 22% off its high; net cash, low swings. Analysts see ~29% upside.",
  "FY results (Feb 25)", "Slow revenue growth (+7%)", (-12,10,24), 'High', 'Steady value'),
 ('5DD.SI', "Micro-Mechanics S$2.36, flat Tuesday: revenue +45%, 39% off its high.",
  "Q1 FY27 results; chip recovery", "Small and thinly traded", (-24,10,36), 'Medium', 'Growth at a discount'),
 ('558.SI', "UMS -3.5% to S$1.65; revenue +61%, 44% off its high. Precision parts for chip-equipment makers, which the US bill targets in China.",
  "Chip-equipment spending outlook", "US chip-equipment names fell 5-6% overnight", (-32,10,44), 'Medium', 'Equipment supplier'),
 ('E28.SI', "Frencken -2.4% to S$1.62; modules for chip and medical equipment, 54% off its high.",
  "Equipment recovery", "Flat revenue", (-26,9,36), 'Medium', 'Recovery'),
 ('AWX.SI', "AEM -4.4% to S$4.77, the worst Next 50 stock Tuesday; RSI 34, 57% off its high. Analyst targets look stale after the Jefferies cut.",
  "Court filings; FY results (Feb)", "Cohu lawsuit; share loss to Advantest", (-45,5,50), 'Speculative', 'Downgraded, legal overhang'),
]
P[('swing','ai','US')] = [
 ('AVGO', "Fell least of the big chip names (-2.7%); RSI 67, +28% in a month.", "Target raises", "Overbought; sector selling", (-12,2.5,12), 'Medium', 'Relative strength'),
 ('PLTR', "Palantir -0.6% while chips fell 4.6%; 2% off its high (RSI 68). Software, not hardware, so the export bill matters less.",
  "Government contracts", "Valuation (80x)", (-14,3,14), 'Medium', 'Rotation within AI'),
 ('ORCL', "Oracle -2.4% (RSI 61), still 52% off its high; +17% in a month.", "Backlog conversion; funding clarity", "Cash-burn worries return", (-14,3,15), 'Medium', 'Post-results follow-through'),
 ('TSM', "TSMC -3% (RSI 42) on a 4.6% chip-index fall.", "Q4 results Jan 14", "More export news", (-11,3,12), 'Medium', 'Pullback in leader'),
 ('NVDA', "RSI 38, 44% off its high after -4.6%; much bad news now in the price.", "CES (Jan)", "Bill signed; probe headlines", (-16,3,17), 'Speculative', 'Oversold, headline risk'),
]
P[('swing','ai','SGX')] = [
 ('V03.SI', "Venture -1.1% (RSI 63); fell least among local tech.", "Defensive bid", "Profit-taking", (-5,2,7), 'High', 'Defensive'),
 ('5DD.SI', "Micro-Mechanics flat (RSI 49).", "Results; chip recovery", "Thin trading", (-8,2.5,10), 'Medium', 'Range'),
 ('558.SI', "UMS -3.5% (RSI 44).", "Chip rebound", "US equipment selling", (-11,2.5,12), 'Medium', 'Pullback'),
 ('E28.SI', "Frencken -2.4% (RSI 48).", "Chip rebound", "Flat revenue", (-9,2,10), 'Medium', 'Base building'),
 ('AWX.SI', "AEM -4.4% (RSI 34), oversold again.", "Washout bounce", "More downgrades; lawsuit", (-15,2,16), 'Speculative', 'Oversold'),
]
P[('intraday','ai','US')] = [
 ('NVDA', "-4.6% Tuesday on the export bill, probe and credit downgrade; RSI 38.", "Dip buying after GDP data", "Signing or probe headlines", (-5,0.2,5), 'Medium', 'Bounce watch'),
 ('AVGO', "-2.7%, the strongest big chip name.", "Relative strength", "Sector selling continues", (-4,0.2,4), 'Medium', 'Leader'),
 ('PLTR', "-0.6% while chips sank; near its high.", "Rotation into software", "Profit-taking", (-4,0.1,4), 'Medium', 'Relative strength'),
 ('MU', "-3.3%, about 4x forward earnings.", "Dip buying", "Memory selling continues", (-6,0.2,6), 'Medium', 'Range'),
 ('COHR', "Coherent -12.6% on 1.6x volume; China assets put it in the bill's line of fire.", "Washout bounce", "More selling", (-8,0.3,8), 'Speculative', 'Washout'),
]
P[('intraday','ai','SGX')] = [
 ('V03.SI', "-1.1%; US chips fell 4.6% overnight.", "Next session", "Follows US chips lower", (-2.5,-0.2,2), 'Medium', 'Defensive'),
 ('558.SI', "-3.5%; US equipment makers fell 5-6% overnight.", "Next session", "Follows US lower", (-4,-0.5,3.5), 'Medium', 'Weak'),
 ('E28.SI', "-2.4%.", "Next session", "Follows US lower", (-3.5,-0.3,3), 'Medium', 'Weak'),
 ('AWX.SI', "-4.4%; oversold (RSI 34).", "Next session: bounce try", "Lawsuit headlines; US selling", (-6,-0.2,6), 'Speculative', 'Oversold'),
 ('5DD.SI', "Flat on thin volume.", "Next session", "Thin trading", (-3,0,3), 'Medium', 'Range'),
]

# ---------- Health ----------
P[('long','hc','US')] = [
 ('LLY', "Obesity-drug leader: revenue +39%, 8% off its high (RSI 26). +0.5% Tuesday as money left chips.",
  "Orforglipron launch; Q4 results (Feb 3)", "Drug-price policy; new rivals", (-16,8,25), 'High', 'Defensive growth'),
 ('VRTX', "Vertex: steady growth (+12%), 8% off its high, low swings; about 26x forward earnings.",
  "Pain-drug launch; kidney data", "Valuation", (-14,8,22), 'Medium', 'Steady growth'),
 ('MRK', "Merck ~$136, about 15x forward earnings, 13% off its high (RSI 33); analysts see ~19% upside.",
  "Keytruda subcutaneous rollout", "Keytruda patent cliff (2028)", (-14,7,19), 'Medium', 'Value'),
 ('GILD', "Gilead +3.8% to ~$161.5 on FDA accelerated approval of its myeloma cell therapy with Arcellx; about 16x forward earnings.",
  "New-drug launch; Q4 results (Feb 9)", "Slow uptake; drug-price policy", (-14,8,22), 'Medium', 'New approval'),
 ('MDGL', "Madrigal: liver drug Rezdiffra growing fast (revenue +50%); 27% off its high, -4% Tuesday. ~57% analyst upside.",
  "Script data; EU rollout", "Competition from GLP-1 drugs", (-24,14,45), 'Medium', 'Growth'),
]
P[('long','hc','SGX')] = [
 ('Q0F.SI', "IHH runs hospitals across Asia; +3.2% Tuesday to S$2.23 but still oversold (RSI 24). Analysts see ~41% upside.", "Q4 results (Feb 25)", "Currency swings", (-12,10,24), 'Medium', 'Regional leader'),
 ('C2PU.SI', "Parkway Life REIT: hospital leases, 6% off its high, lowest swings in the group.", "Dividend; rent reviews", "US 10-yr above 5%", (-10,6,15), 'Medium', 'Defensive income'),
 ('H02.SI', "Haw Par (Tiger Balm) about 10x earnings with a large cash and investment pile; +1.1% Tuesday, 31% off its high.", "Results (Feb 25)", "Revenue down 8%", (-12,7,17), 'Medium', 'Value'),
 ('BSL.SI', "Raffles Medical +0.6%; 22% off its high.", "Results (Feb 22)", "Shrinking revenue (-7%)", (-10,7,17), 'Medium', 'Recovery'),
 ('AP4.SI', "Riverstone -1.4% (RSI 34); new CEO since Dec 1.", "New CEO's plans", "Glove price competition", (-15,8,22), 'Medium', 'Value'),
]
P[('swing','hc','US')] = [
 ('LLY', "Defensive leader, 8% off its high (RSI 26); money is leaving chips.", "Orforglipron news", "Rotation stays in cyclicals", (-8,3,10), 'High', 'Defensive pullback'),
 ('GILD', "+3.8% on 1.2x volume after the FDA approval.", "Launch news", "Gap fades", (-7,3,9), 'Medium', 'News momentum'),
 ('REGN', "Regeneron 3% off a record (RSI 61), +12% in a month.", "Pipeline news", "At the average analyst target", (-9,2,9), 'Medium', 'Relative strength'),
 ('ABBV', "AbbVie (RSI 53), 4% off its high; new obesity licence.", "Deal details", "Drug-price policy", (-7,3,9), 'Medium', 'Defensive'),
 ('INSM', "Sanofi agreed to pay $175 cash; the stock is ~$170.1, a 2.9% gap. Close expected H1 2027.", "Deal approvals", "Deal breaks (falls back toward ~$120)", (-30,1.5,5), 'Medium', 'Merger arbitrage'),
]
P[('intraday','hc','US')] = [
 ('LLY', "Low swings (1.4% a day); +0.5% Tuesday.", "Defensive bid", "Small range", (-2.5,0.2,2.5), 'High', 'Defensive'),
 ('INSM', "Trades under the $175 cash offer.", "Spread narrows", "Deal risk", (-1,0.1,1), 'High', 'Merger arbitrage'),
 ('GILD', "+3.8% on the FDA approval.", "Follow-through", "Gap fade", (-2.5,0.2,2.5), 'Medium', 'News momentum'),
 ('ABBV', "+0.3%; low swings.", "Defensive bid", "Small range", (-2,0.1,2), 'Medium', 'Defensive'),
 ('VKTX', "Viking -0.5%, steadying after last week's -30% (RSI 39).", "Bounce", "More selling as buyout bets unwind", (-8,0,8), 'Speculative', 'Washout'),
]
P[('swing','hc','SGX')] = [
 ('Q0F.SI', "IHH +3.2% (RSI 24) off a long slide.", "Results", "Ringgit swings", (-6,3,9), 'Medium', 'Oversold bounce'),
 ('C2PU.SI', "Parkway Life REIT (RSI 56).", "Defensive bid", "Rates", (-4,2,6), 'Medium', 'Defensive'),
 ('H02.SI', "Haw Par +1.1% (RSI 46); cash-rich.", "Support", "Low growth", (-5,2,6), 'Medium', 'Value'),
 ('BSL.SI', "Raffles Medical (RSI 56).", "Support", "Low growth", (-5,2,6), 'Medium', 'Range'),
 ('QC7.SI', "Q&M Dental +4.7% on 4.3x volume (RSI 69); no news found.", "Momentum", "Thin, small stock", (-8,2,10), 'Speculative', 'Volume spike'),
]
P[('intraday','hc','SGX')] = [
 ('Q0F.SI', "+3.2%; still oversold.", "Next session", "Gives back", (-2,0.2,2), 'Medium', 'Bounce'),
 ('C2PU.SI', "+0.3%.", "Next session", "Rate worries (US 10-yr 5%)", (-1.5,0,1.5), 'Medium', 'Defensive'),
 ('BSL.SI', "+0.6%.", "Next session", "Small range", (-1.5,0.1,1.5), 'Medium', 'Range'),
 ('H02.SI', "+1.1%.", "Next session", "Small range", (-1.5,0,1.5), 'Medium', 'Range'),
 ('QC7.SI', "+4.7% on heavy volume.", "Next session", "Spike fades", (-4,-0.2,4), 'Speculative', 'Volume spike'),
]

# ---------- Finance ----------
P[('long','fin','US')] = [
 ('JPM', "Best-run US bank, about 12x forward earnings, 16% off its high (RSI 34); analysts see ~20% upside. +0.5% Tuesday.", "Q4 results Jan 14", "10-yr above 5%; more Fed hikes", (-16,8,22), 'High', 'Core holding'),
 ('V', "Visa: steady growth (+13%), at its high (+1.4% Tuesday). No chip, crypto or China exposure.", "Holiday spending", "Card-fee regulation", (-12,6,18), 'High', 'Defensive growth'),
 ('GS', "About 11x forward earnings, 30% off its high. Leads the big tech IPOs and deals.",
  "Q4 results Jan 19; deal fees", "Market swings hit deals", (-24,9,28), 'Medium', 'Cyclical value'),
 ('SE', "Sea: revenue +43%, $1B buyback; +22% in a month (RSI 65) but still 47% off its high. ~69% analyst upside.",
  "Q4 results (Mar 2)", "Credit costs at Monee; competition", (-30,15,50), 'Medium', 'Oversold growth'),
 ('NU', "Nubank +1.9% Tuesday: revenue +34%, 30% off its high, about 12x forward earnings.", "Q4 results (Feb 24)", "Brazil credit; strong dollar", (-30,13,45), 'Medium', 'Growth at a discount'),
]
P[('long','fin','SGX')] = [
 ('D05.SI', "DBS S$60.57, flat Tuesday; RSI 18, 23% off its high, ~27% analyst upside. Selling was about missed results and deposit costs, not credit.",
  "Q4 results (Feb 15); 81-cent quarterly dividend", "Margins keep shrinking; slower loans", (-12,9,18), 'High', 'Income leader on sale'),
 ('O39.SI', "OCBC S$24.59 (RSI 26); the only local bank to beat in Q3.",
  "Q4 results (Feb 26)", "Margin squeeze", (-11,8,16), 'Medium', 'Income'),
 ('U11.SI', "UOB -0.5% to S$33.84, 25% off its high; cut margin guidance.", "Fee recovery", "More credit provisions", (-12,7,17), 'Medium', 'Oversold income'),
 ('S68.SI', "SGX S$20.24, 21% off its high; volatile markets lift its volumes.", "Monthly volume data", "Valuation (24x earnings)", (-12,8,18), 'Medium', 'Volatility winner'),
 ('AIY.SI', "iFAST: fintech platform, revenue +23%, 34% off its high; ~58% analyst upside.", "HK pension business", "Market-driven volumes", (-18,13,36), 'Medium', 'Growth'),
]
P[('swing','fin','US')] = [
 ('MA', "Mastercard +1.7% Tuesday, 1% off its high (RSI 49).", "Holiday spending data", "Broad selling", (-7,2.5,7), 'High', 'Steady'),
 ('V', "Visa +1.4%, at its high (RSI 55).", "Holiday spending data", "Broad selling", (-7,2.5,7), 'High', 'Steady'),
 ('JPM', "RSI 34; bank results start Jan 14.", "Oversold bounce", "Rates above 5%", (-9,3,9), 'Medium', 'Oversold quality'),
 ('GS', "RSI 39 into results.", "Results Jan 19", "Risk-off returns", (-10,3,11), 'Medium', 'Rebound'),
 ('SCHW', "Schwab +0.8%: higher rates lift its interest income; RSI 56, low swings.", "Monthly client metrics", "Market swings", (-8,3,9), 'Medium', 'Rate winner'),
]
P[('swing','fin','SGX')] = [
 ('D05.SI', "DBS RSI 18, holding S$60.", "Oversold bounce; dividend support", "Margin worries", (-6,3.5,8), 'High', 'Oversold income'),
 ('O39.SI', "OCBC RSI 26.", "Oversold bounce", "Margin squeeze", (-6,3,8), 'Medium', 'Oversold rebound'),
 ('U11.SI', "UOB RSI 31.", "Rebound", "Further downgrades", (-6,3,8), 'Medium', 'Oversold rebound'),
 ('S68.SI', "SGX (RSI 46).", "Volume data", "Valuation", (-6,3,9), 'Medium', 'Pullback'),
 ('AIY.SI', "iFAST (RSI 43).", "Rebound", "Market-driven volumes", (-8,3,12), 'Medium', 'Oversold growth'),
]
P[('intraday','fin','US')] = [
 ('V', "+1.4%; low swings.", "Defensive bid", "Small range", (-2,0.1,2), 'High', 'Defensive'),
 ('MA', "+1.7% to near its high.", "Defensive bid", "Small range", (-2,0.1,2), 'High', 'Defensive'),
 ('JPM', "+0.5%; RSI 34.", "Bounce continues", "Rates above 5%", (-2.5,0.2,2.5), 'Medium', 'Bounce'),
 ('HOOD', "Robinhood +0.4%, +18% in five days.", "Follow-through", "Crypto weakness", (-6,0,6), 'Speculative', 'Momentum'),
 ('NU', "+1.9%, +16% in a month.", "Momentum", "Brazil swings", (-4,0.1,4), 'Medium', 'Trend'),
]
P[('intraday','fin','SGX')] = [
 ('D05.SI', "Flat (RSI 18).", "Next session", "Selling resumes", (-2,0.1,2), 'High', 'Range'),
 ('O39.SI', "-0.3%.", "Next session", "Margin worries", (-2,0.1,2), 'Medium', 'Range'),
 ('U11.SI', "-0.5%.", "Next session", "Margin worries", (-2,0.1,2), 'Medium', 'Range'),
 ('S68.SI', "-0.1%.", "Next session", "Small range", (-2,0.1,2), 'Medium', 'Range'),
 ('AIY.SI', "+0.1%.", "Next session", "Risk-off", (-3,0,3), 'Medium', 'Range'),
]

# IPO tab (6-month view), all markets
P[('ipo','all','US')] = [
 ('SPCX', "SpaceX ~$150, 11% above its $135 IPO price, -1% Tuesday (RSI 62); held up after its main lock-up ended Dec 8.",
  "Starship progress; Colossus 3 data centre; orbital data-centre plans", "Valuation (45x); heavy capex; AI funding scare", (-35,9,42), 'Medium', 'Mega-cap IPO'),
 ('CHYM', "Chime (IPO $27) ~$33, 23% above its IPO price, 9% off its high (RSI 41). No chip exposure.",
  "Member growth; Q4 results (Feb 24)", "Fintech credit cycle", (-20,7,25), 'Medium', 'Post-IPO uptrend'),
 ('ASBH', "American Savings Bank (IPO $16) at $17.81 (RSI 33); low swings for a new stock, about 10x forward earnings.",
  "Q4 results", "Bank-sector selling", (-14,5,15), 'Medium', 'Steady post-IPO'),
 ('OIG', "Orion180 Insurance (IPO $12) -5.5% Tuesday to $10.20 on 1.9x volume: revenue +58%, about 14x forward earnings.",
  "Q4 results", "Catastrophe losses; small float", (-25,12,38), 'Medium', 'Below IPO price'),
 ('IAM', "Iambic Therapeutics (IPO $16) -13.6% Tuesday to $20.35; still +55% in a month and 27% above its IPO price. 10% daily swings.",
  "Pipeline updates", "Spike keeps reversing; small float", (-45,-2,40), 'Speculative', 'Parabolic, unwinding'),
]

# ---------- Power & grid (data-center power) ----------
P[('long','pwr','US')] = [
 ('GEV', "GE Vernova ~$800 (-2.7%): gas turbines and grid gear sold out for years, revenue +27%. 32% off its high; ~37% analyst upside.", "Q4 results Jan 27", "AI-funding doubts; valuation (30x)", (-28,11,38), 'High', 'Quality at a discount'),
 ('VST', "Vistra ~$148 (-0.5%) held most of Monday's nuclear-study jump. About 15x forward earnings, 18% off its high.",
  "Amazon/X-Energy project details; power deals", "Project is only a study; power prices", (-25,11,34), 'High', 'Value with a catalyst'),
 ('CEG', "Constellation ~$280 (-0.3%), +16% in five days; beat Q3 and raised guidance. 24% off its high.", "New long-term power deals", "Data-centre politics; PJM rules", (-22,9,28), 'Medium', 'Beat and raise'),
 ('PWR', "Quanta builds the grid: revenue +57%, 16% off its high; -0.8% Tuesday. Less tied to any one AI customer.", "Utility capex plans", "Valuation (30x)", (-25,8,30), 'Medium', 'Grid builder'),
 ('ETN', "Eaton: electrical gear for data centres and utilities, 28% off its high; ~33% analyst upside.", "Q4 results Feb 2", "Data-centre orders slowing", (-22,10,28), 'Medium', 'Quality at a discount'),
]
P[('long','pwr','SGX')] = [
 ('U96.SI', "Sembcorp S$6.42 (+0.6%) after a run on the JPMorgan upgrade; about 10x earnings, but RSI 89 and only ~5% below analyst targets.", "New contracts", "Overbought; little upside to targets", (-12,5,15), 'High', 'Upgraded value'),
 ('BN4.SI', "Keppel S$8.71 (+0.5%): power, data centres and asset management; 34% off its high.", "M1 deal terms; asset sales", "Execution", (-14,10,25), 'Medium', 'Value'),
 ('DCRU.SI', "Digital Core REIT +3.5% to US$0.445: US data-centre REIT, cheap on earnings; RSI 74.", "Leasing news", "US 10-yr above 5%", (-18,9,26), 'Medium', 'Deep value'),
 ('AJBU.SI', "Keppel DC REIT +1% to S$2.06: data-centre rents, 14% off its high.", "Dividend", "Rates", (-10,7,17), 'Medium', 'Income'),
 ('544.SI', "CSE Global S$0.80 (-0.6%); electrification and data-centre work, 55% off its high. Leaves the iEdge Next 50 on Dec 28.", "New orders", "Index-exit selling; small and volatile", (-30,10,45), 'Speculative', 'Recovery'),
]
P[('swing','pwr','US')] = [
 ('VST', "Vistra held Monday's gain (RSI 64).", "Project details", "Gap fades", (-12,4,15), 'Medium', 'News momentum'),
 ('NRG', "NRG +23% in a month (RSI 60).", "Power deals", "Power prices", (-13,4,15), 'Medium', 'Trend'),
 ('CEG', "+16% in five days (RSI 59).", "Power deals", "Data-centre politics", (-12,3,13), 'Medium', 'Rebound'),
 ('GEV', "-2.7% with AI hardware (RSI 47); 32% off its high.", "AI-power rebound", "Rally fades", (-13,3,14), 'Medium', 'Pullback'),
 ('NEE', "NextEra +1%: lowest swings in the group; RSI 32.", "Defensive rotation", "Rates above 5%", (-6,2,7), 'Medium', 'Oversold defensive'),
]
P[('swing','pwr','SGX')] = [
 ('BN4.SI', "Keppel +0.5% (RSI 58).", "Deal details; asset sales", "Execution", (-7,3,10), 'Medium', 'Rebound'),
 ('AJBU.SI', "Keppel DC REIT +1% (RSI 59).", "Dividend support", "Rates", (-5,2,6), 'Medium', 'Range'),
 ('DCRU.SI', "Digital Core REIT +3.5% (RSI 74).", "Support", "US rates", (-9,2,8), 'Medium', 'Trend'),
 ('U96.SI', "Sembcorp RSI 89 after the upgrade run.", "Contract news", "Profit-taking", (-6,0.5,6), 'Medium', 'Overbought'),
 ('544.SI', "CSE Global -0.6%; index exit Dec 28.", "New orders", "Index-exit selling", (-15,1,14), 'Speculative', 'Base building'),
]
P[('intraday','pwr','US')] = [
 ('VST', "-0.5% after Monday's +6.5%.", "Follow-through", "Gap fade", (-4,0.1,4), 'Medium', 'Holding gains'),
 ('CEG', "-0.3%; held up while AI hardware fell.", "Dip buying", "AI power selling", (-4,0.1,4), 'Medium', 'Range'),
 ('NEE', "+1%; low swings (RSI 32).", "Defensive bid", "Rates", (-1.5,0.1,1.5), 'Medium', 'Defensive'),
 ('GEV', "-2.7% with chips.", "Dip buying", "AI hardware selling", (-4,0.1,4), 'Medium', 'Range'),
 ('VRT', "Vertiv -6.9% on 1x volume; 52% off its high.", "Bounce", "AI hardware selling", (-6,0,6), 'Speculative', 'Bounce watch'),
]
P[('intraday','pwr','SGX')] = [
 ('U96.SI', "+0.6%; RSI 89.", "Next session", "Overbought", (-2,0,2), 'Medium', 'Momentum'),
 ('BN4.SI', "+0.5%.", "Next session", "Trend down", (-2,0.1,2), 'Medium', 'Range'),
 ('AJBU.SI', "+1%.", "Next session", "Rate worries for REITs", (-1.2,0,1.2), 'Medium', 'Range'),
 ('DCRU.SI', "+3.5%.", "Next session", "Thin trading", (-2.5,0,2.5), 'Medium', 'Momentum'),
 ('544.SI', "-0.6%; leaving the Next 50.", "Next session", "Index selling", (-4,-0.3,4), 'Speculative', 'Range'),
]

# ---------- Defence & industrials ----------
P[('long','def','US')] = [
 ('GE', "GE Aerospace: jet-engine services boom, revenue +16%, 9% off its high; -0.4% Tuesday.", "Q4 results Jan 21", "Valuation (37x)", (-16,10,26), 'High', 'Quality'),
 ('RTX', "RTX: missiles and engines, revenue +11%, steady; 8% off its high, +0.7% Tuesday. Mideast attacks keep air-defence demand high.", "Q4 results Jan 26", "Engine issues; Mideast easing", (-12,9,23), 'High', 'Core defence'),
 ('HWM', "Howmet: jet-engine parts, revenue +29%; 17% off its high, +17% in a month.", "Aerospace build rates", "Valuation (37x)", (-20,11,30), 'Medium', 'Growth at a discount'),
 ('LHX', "L3Harris: space and missile sensors, 27% off its high; +0.9% Tuesday on 1.3x volume.", "Golden Dome contracts", "Budget fights", (-15,11,28), 'Medium', 'Value'),
 ('AVAV', "AeroVironment -2.7% Tuesday but +61% in a month after a beat and raise (backlog $2.0B); still 65% off its high.", "Drone and counter-drone orders", "Overbought (RSI 69); volatile", (-32,10,42), 'Speculative', 'Turnaround confirmed'),
]
P[('long','def','SGX')] = [
 ('S63.SI', "ST Engineering +0.9% to S$9.26: record S$37.7B order book, revenue +11%; 19% off its high.", "Contract wins; FY results (Feb 26)", "Valuation (24x)", (-12,12,26), 'High', 'Quality on a dip'),
 ('BS6.SI', "Yangzijiang Shipbuilding about 7.5x earnings, revenue +36%; RSI 70, 15% off its high.", "New ship orders", "US port fees on Chinese ships", (-18,12,30), 'Medium', 'Value with momentum'),
 ('S59.SI', "SIA Engineering +1.4%: aircraft maintenance, 24% off its high.", "Air travel", "Revenue falling (-11%)", (-10,10,24), 'Medium', 'Recovery'),
 ('C52.SI', "ComfortDelGro about 13.5x earnings, +0.8% Tuesday.", "Overseas contracts", "Slow growth", (-10,7,16), 'Medium', 'Steady'),
 ('H22.SI', "Hong Leong Asia: engines and building materials at about 7x earnings, 53% off its high; +1.1%.", "Results (Feb)", "China demand", (-28,14,50), 'Speculative', 'Deep value'),
]
P[('swing','def','US')] = [
 ('RTX', "RTX (RSI 55), low swings.", "Air-defence orders", "Money rotates to tech", (-6,2,7), 'Medium', 'Steady'),
 ('GD', "General Dynamics +0.9%, 5% off its high (RSI 56).", "Defence budget; jet deliveries", "Money rotates to tech", (-6,2.5,8), 'Medium', 'Trend'),
 ('NOC', "Northrop +1.9% on 1.2x volume (RSI 55).", "Golden Dome; B-21", "Budget fights", (-7,2.5,8), 'Medium', 'Rotation into defence'),
 ('HWM', "Howmet +17% in a month (RSI 64).", "Aerospace build rates", "Profit-taking", (-9,3,10), 'Medium', 'Momentum'),
 ('KTOS', "Kratos -1% (RSI 63), 74% off its high; ~106% analyst upside.", "Drone contracts", "Dilution", (-18,4,20), 'Speculative', 'Rebound'),
]
P[('swing','def','SGX')] = [
 ('S63.SI', "ST Engineering +0.9% (RSI 65).", "Contract wins", "Holder selling", (-6,3.5,10), 'Medium', 'Trend'),
 ('BS6.SI', "Yangzijiang +0.2% (RSI 70).", "Orders", "Profit-taking; trade fees", (-8,2.5,10), 'Medium', 'Momentum'),
 ('S59.SI', "SIA Engineering +1.4% (RSI 63).", "Air travel", "Slow growth", (-6,2.5,7), 'Medium', 'Recovery'),
 ('C52.SI', "ComfortDelGro +0.8% (RSI 52).", "Rebound", "Slow growth", (-6,2,6), 'Medium', 'Range'),
 ('H22.SI', "Hong Leong Asia +1.1% (RSI 50).", "Bounce", "China demand", (-12,3,14), 'Speculative', 'Base building'),
]
P[('intraday','def','US')] = [
 ('NOC', "+1.9% Tuesday on 1.2x volume.", "Defensive bid", "Small range", (-2,0.1,2), 'Medium', 'Momentum'),
 ('RTX', "+0.7%; low swings.", "Defensive bid", "Small range", (-2,0.1,2), 'High', 'Defensive'),
 ('LHX', "+0.9% on 1.3x volume.", "Follow-through", "Small range", (-2,0.1,2), 'Medium', 'Momentum'),
 ('GD', "+0.9%; low swings.", "Defensive bid", "Small range", (-2,0.1,2), 'Medium', 'Defensive'),
 ('AXON', "Axon -3.1% after +48% in a month (RSI 74).", "Dip buying", "Profit-taking", (-5,-0.2,5), 'Speculative', 'Overbought'),
]
P[('intraday','def','SGX')] = [
 ('S63.SI', "+0.9%.", "Next session", "Small range", (-2,0.1,2), 'Medium', 'Momentum'),
 ('S59.SI', "+1.4%.", "Next session", "Small range", (-1.5,0.1,1.5), 'Medium', 'Range'),
 ('BS6.SI', "+0.2%.", "Next session", "Profit-taking", (-2.5,0,2.5), 'Medium', 'Momentum'),
 ('C52.SI', "+0.8%.", "Next session", "Small range", (-2,0,2), 'Medium', 'Range'),
 ('H22.SI', "+1.1%.", "Next session", "Thin trading", (-3,0,3), 'Speculative', 'Range'),
]

# ---------- Energy (oil and gas) ----------
P[('long','nrg','US')] = [
 ('XOM', "Exxon ~$159 (+1.8%), about 13x forward earnings; Brent jumped 3.6% to ~$94 Tuesday (AP).", "Buybacks", "Oil falls back if Mideast risk eases", (-17,7,20), 'High', 'Core energy'),
 ('CVX', "Chevron ~$208 (+2%): revenue +35%, 12% off its high.", "Hess integration; buybacks", "Oil falls back", (-18,7,22), 'Medium', 'Core energy'),
 ('LNG', "Cheniere: US gas exports on long contracts, so less tied to crude; -1.2% Tuesday after its S&P 500 debut. 6% off its high.", "New export capacity", "Gas price swings; post-inclusion fade", (-15,7,20), 'Medium', 'Steady'),
 ('EOG', "EOG +2%: about 9x forward earnings, revenue +43%, 12% off its high.", "Buybacks", "Oil price drop", (-20,6,22), 'Medium', 'Value'),
 ('FANG', "Diamondback +1.1%: low-cost Permian producer at about 8x forward earnings; ~34% analyst upside.", "Buybacks", "Oil price drop", (-24,8,30), 'Speculative', 'Value, oil-sensitive'),
]
P[('long','nrg','SGX')] = [
 ('BN4.SI', "Keppel: energy infrastructure, data centres and asset management; 34% off its high, +0.5% Tuesday.", "Asset sales; M1 deal terms", "Execution", (-13,10,22), 'Medium', 'Value'),
 ('5E2.SI', "Seatrium +0.8% to S$1.34 (RSI 64), 46% off its high. JPMorgan upgraded to Neutral (Dec 8).", "New orders; offshore wind work", "Contract delays", (-24,8,30), 'Speculative', 'Recovery attempt'),
 ('RE4.SI', "Geo Energy -2.1% to S$0.465; joins the iEdge Next 50 on Dec 28. About 7.5x forward earnings.", "Index buying; firm coal prices", "Indonesian policy risk; volatile", (-35,6,40), 'Speculative', 'Index add'),
 ('5LY.SI', "Marco Polo Marine S$0.102 (+1%) after a profit warning.", "FY results", "Profit falling; thin trading", (-30,3,30), 'Speculative', 'Broken growth'),
 ('5WH.SI', "Rex International +4.7% on 3.4x volume to S$0.045, but still -77% from its high. No setup.", "None", "Further losses", (-32,-6,20), 'Speculative', 'Avoid'),
]
P[('swing','nrg','US')] = [
 ('OXY', "Occidental +2.7% (RSI 35); Brent ~$94.", "Oil bid", "Oil falls back", (-9,3,10), 'Medium', 'Oil momentum'),
 ('COP', "ConocoPhillips +2.2% (RSI 41).", "Oil bid", "Oil falls back", (-9,2.5,9), 'Medium', 'Oil momentum'),
 ('SLB', "SLB +1.1%, +11% in five days (RSI 38); ~34% analyst upside.", "Oil above $85", "Oil falls back", (-9,3,10), 'Medium', 'Oversold bounce'),
 ('XOM', "Exxon +1.8% (RSI 43).", "Oil bid", "Oil falls back", (-7,2.5,7), 'Medium', 'Quality'),
 ('PSX', "Phillips 66: refiner, revenue +46%; RSI 49.", "Refining margins", "Demand slowdown", (-9,3,11), 'Medium', 'Refiner'),
]
P[('intraday','nrg','US')] = [
 ('OXY', "+2.7% Tuesday with Brent +3.6%.", "Oil bid", "Oil reverses", (-3,0.1,3), 'Medium', 'Momentum'),
 ('COP', "+2.2% on 1.1x volume.", "Oil bid", "Oil reverses", (-2.5,0.1,2.5), 'Medium', 'Momentum'),
 ('CVX', "+2%.", "Oil bid", "Oil reverses", (-2.5,0.1,2.5), 'Medium', 'Momentum'),
 ('XOM', "+1.8%.", "Oil bid", "Oil reverses", (-2.5,0.1,2.5), 'Medium', 'Momentum'),
 ('HAL', "+1%, +12.5% in five days (RSI 40).", "Bounce", "Oil reverses", (-5,0.1,5), 'Speculative', 'Bounce'),
]
P[('swing','nrg','SGX')] = [
 ('RE4.SI', "Geo Energy -2.1%; Next 50 inclusion Dec 28.", "Index buying", "Gives back after inclusion", (-15,3,18), 'Speculative', 'Index add'),
 ('BN4.SI', "Keppel +0.5% (RSI 58).", "Deal details", "Execution", (-7,3,10), 'Medium', 'Rebound'),
 ('5E2.SI', "Seatrium +0.8% (RSI 64); oil up 3.6% overnight.", "Orders", "More selling", (-12,4,14), 'Speculative', 'Rebound'),
 ('5LY.SI', "Marco Polo Marine +1% (RSI 55).", "Results detail", "More selling", (-15,2,15), 'Speculative', 'Post-warning'),
 ('5WH.SI', "Rex International: penny stock, no setup despite Tuesday's volume spike.", "None", "Further losses", (-12,-2,8), 'Speculative', 'Avoid'),
]
P[('intraday','nrg','SGX')] = [
 ('5E2.SI', "+0.8%; Brent +3.6% overnight.", "Next session", "Selling resumes", (-4,0.3,4), 'Speculative', 'Oil bid'),
 ('RE4.SI', "-2.1%; index add Dec 28.", "Next session", "Profit-taking", (-6,0,6), 'Speculative', 'Index add'),
 ('BN4.SI', "+0.5%.", "Next session", "Trend down", (-2,0.1,2), 'Medium', 'Range'),
 ('5LY.SI', "+1%.", "Next session", "Thin trading", (-5,0,5), 'Speculative', 'Range'),
 ('5WH.SI', "+4.7% on heavy volume; penny stock in a downtrend.", "None", "Spike fades", (-5,-1,4), 'Speculative', 'Avoid'),
]

IPO_LIST = [
 # sym, name, ipo_date, ipo_price, sector, status
 ('ANT','Anthropic (Nasdaq: ANT; priced $83 vs $70-78 range, +17.1% day one; joined the Nasdaq-100 Dec 21; next ~303M-share lock-up release Jan 5; not in our price feed)','2026-11-19',83.00,'ai','Listed'),
 ('LIS','LIS Technologies (Nasdaq; priced Dec 17 at $6, mid-range, ~$19M; +17.2% day one per StreetAlpha; not in our price feed)','2026-12-17',6.00,'pwr','Listed'),
 ('FFM','Fairmount Biotech Opportunities (stock-only SPAC; 7.5M shares at $10, ~$75M; Jefferies; trading from Dec 18 per IPOScoop)','2026-12-18',10.00,'hc','Listed'),
 ('LARSU','Laris Growth Acquisition (SPAC; 15M units at $10, ~$150M; BTIG; trading from Dec 18 per IPOScoop)','2026-12-18',10.00,'fin','Listed'),
 ('YHTE','Primagrove ($4-6, 6.3M shares, ~$31.5M; MarketBeat dated Dec 21; not on StreetAlpha Dec 22; pricing not confirmed)','2026-12-21',None,'fin','Expected'),
 ('KACQ.U','Kartoon Studios Acquisition (SPAC; NYSE; 11.5M units at $10, ~$115M, dated Dec 16 on MarketBeat; pricing not confirmed)','2026-12-16',10.00,'fin','Expected'),
 ('RGNA','RegenLab USA (Nasdaq; 2.5M shares at $6-8; ~$18M; StoneX; dropped from MarketBeat and IPOScoop calendars)','2026-12-14',None,'hc','Expected'),
 ('SOUD','Hacker Interstellar (NYSE; $10.50-11.50; range set Dec 10 per StreetAlpha; no date)','2026-12-10',None,'ai','Filed'),
 ('LSTM','Libertystream Infrastructure Partners (Nasdaq; 2.9M shares at $6-8, ~$20M; Lake Street; range set Dec 8; no date)','2026-12-08',None,'pwr','Filed'),
 ('KATX','KAT Construction Services (NYSE American; 3.0M shares at $5-7, ~$18M; range set Dec 2 per StreetAlpha; no date)','2026-12-02',None,'def','Filed'),
 ('ALZZ','ALGOBIZZ (Nasdaq; $4-6; range set Nov 25 per StreetAlpha; no date)','2026-11-25',None,'ai','Filed'),
 ('VME','VME Companies (Nasdaq; 4.0M shares at $4-5, ~$18M; Kingswood; range set Nov 10 per StreetAlpha; no date)','2026-11-10',None,'def','Filed'),
 ('TRCX','Tracx Logis (terms filed: $18-22, 1.0M shares, ~$20M, Nasdaq; MarketBeat date Dec 7; not confirmed priced)','2026-12-07',None,'ai','Filed'),
 ('RACV','Research Alliance Corp. V (SPAC; $10; Leerink; +3% day one, $10.42 on Dec 9)','2026-12-02',10.00,'hc','Listed'),
 ('FBLL','Football Manager SPAC (units at $10; ~$80M; Nasdaq; flat day one)','2026-12-04',10.00,'fin','Listed'),
 ('SBE','SB Energy (AI infrastructure; ~$5B on Nasdaq; filed, no terms; can launch any time per Renaissance)','2026-12-15',None,'pwr','Filed'),
 ('AGKO','Aggreko (power for AI infrastructure; ~$1.5B on NYSE; filed, no terms)','2026-12-15',None,'pwr','Filed'),
 ('WELA','Wella (beauty; ~$500M on NYSE; filed, no terms)','2026-12-15',None,'hc','Filed'),
 ('TFP','TFP Group (specialty insurance MGA; ~$350M on NYSE; filed, no terms)','2026-12-15',None,'fin','Filed'),
 ('MDRN','Modern Mining Technology (NYSE American; filed Dec 15-22 per StreetAlpha; no terms)','2026-12-22',None,'nrg','Filed'),
 ('BLSR','BluGlass (Nasdaq; laser maker; filed Dec 15-22 per StreetAlpha; no terms)','2026-12-22',None,'ai','Filed'),
 ('DODC','DayOne Data Centers (delayed on AI-buildout concerns; reportedly looking to early 2027 per Renaissance)','2027-01-15',None,'ai','Postponed'),
 ('NSCL','Nscale (IPO delayed to 2027 per Reuters; West Virginia build paused Dec 10, restart aimed for Q1 2027)','2027-01-15',None,'ai','Postponed'),
 ('ABGC','American Barrick Gold (Barrick gold carve-out; ~$6B on NYSE; refreshed financials week of Dec 7, not launched)','2026-12-01',None,'nrg','Filed'),
 ('CORE','Core Specialty (specialty P&C insurer; ~$250M on NYSE; not launched)','2026-12-01',None,'fin','Filed'),
 ('RZRA','Rezera ($11-13 range, 16.7M shares, ~$200M; Jefferies/TD Cowen; postponed Nov 13; StreetAlpha still lists it as expected)','2026-11-12',None,'hc','Postponed'),
 ('VVVV','vVardis (dental tech; NYSE; priced below range, -8% on day one)','2026-11-13',18.00,'hc','Listed'),
 ('WWB','Windward Bio (Nasdaq; priced at midpoint, +68% on day one)','2026-11-13',17.00,'hc','Listed'),
 ('AGLT','Agility Robotics (merger listing with Churchill Capital XI; holders approved Nov 2; close not confirmed)','2026-11-05',None,'ai','Expected'),
 ('LYCA','Lycia Therapeutics','2026-10-23',18.00,'hc','Listed'),
 ('CTY','City Therapeutics','2026-10-16',18.00,'hc','Listed'),
 ('AMRO','Amaero','2026-10-15',4.25,'ai','Listed'),
 ('IAM','Iambic Therapeutics (-13.6% Dec 22)','2026-10-15',16.00,'hc','Listed'),
 ('RTSN','Retension Pharmaceuticals','2026-10-09',12.00,'hc','Listed'),
 ('TRXB','TRex Bio','2026-10-09',14.00,'hc','Listed'),
 ('ACCV','Accelevation Holdings','2026-09-30',18.00,'ai','Listed'),
 ('ADRX','ADARx Pharmaceuticals','2026-09-25',17.00,'hc','Listed'),
 ('ETRA','Electra Therapeutics (-11.4% Dec 22)','2026-09-18',15.00,'hc','Listed'),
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

# Dec 23 run: x.com can't be fetched (robots). trackserenity.com still shows "Updated Dec 6". No post newer than Dec 19 found by search.
# One new item: a Dec 16 post found as a search-result title (date from the post ID). Earlier items are from previous runs.
# Summaries are our own words; tickers are the trackers' tags.
X_POSTS = [
 ('2026-12-19','HSAI', "Via tracker (LunarCrush): points to Robosense's +309% robotics-lidar growth and Hesai's +51% as a read-through for robot demand; a second post says the 'physical AI' era has arrived, citing a Chinese humanoid robot doing backflips."),
 ('2026-12-17','RMBS', "Via tracker (LunarCrush): shares a 'QC exposure' basket of chip and memory names: Rambus plus Taiwan's Nuvoton, eMemory and Winbond."),
 ('2026-12-16','MRVL LITE', "Via search snippet: says OmniVision buying Casela, plus a multi-billion Amazon supply deal, shows the most strategic AI companies sit upstream in lasers; sees a vertical-integration wave after Marvell and Lumentum."),
 ('2026-12-16','GOOGL', "Via tracker (LunarCrush): notes Google's new cybersecurity-focused model and expects more domain-specific frontier models."),
 ('2026-12-16','NVDA', "Via tracker (LunarCrush): calls the market depressing as Nvidia sold off with everything else (the day before its +12% rebound)."),
 ('2026-12-16','AMZN', "Via tracker (LunarCrush): names Amazon his favourite Mag 7 stock because AI and physical AI can cut its operating costs."),
 ('2026-12-14','AGLT IAM', "Via tracker: says the rough market is punishing big order announcements, while Agility Robotics and Iambic have held up."),
 ('2026-12-14','AAOI NVDA LITE COHR', "Via tracker: criticises AAOI's repeated at-the-market share sales and points to how NVDA, LITE and COHR financed growth instead."),
 ('2026-12-14','AXTI COHR AAOI', "Via tracker: argues AXT's substrate demand and pricing can keep rising into 2028; puts it near 14x annualised Q4 earnings."),
 ('2026-12-14','LITE COHR MRVL', "Via tracker: makes the case for Sivers' laser capacity while lasers stay the bottleneck."),
 ('2026-12-12','GOOGL AMZN', "Via tracker: cites Musk on superintelligence by 2028 and expects an era of compute and component shortages."),
 ('2026-12-06','AXTI COHR LITE NVDA', "Via tracker (trackserenity): argues US chip policy is too focused on Nvidia GPUs and should target allied chokepoints, not blanket curbs that hurt US optical supply chains. Relevant to this week's export bill, which hit AXT and Coherent hardest."),
]

EVENTS = [
 ('2026-12-21','Macro','S&P +0.7% to 7,349.16 (fourth straight gain), Dow +0.5%, Nasdaq +0.5%', "10-yr 5.01%. Brent $90.61 as Iran stepped up attacks and Houthis targeted a Saudi port. House passed the chip-export bill 331-0."),
 ('2026-12-21','Power','Vistra +6.5% on a nuclear study at Shippingport, PA that could supply Amazon', "X-Energy +9.3%."),
 ('2026-12-21','Health','Viking Therapeutics -28% after AbbVie licenses a rival obesity drug from Raynovent (~$2.2B)', "Takeover hopes for Viking fade."),
 ('2026-12-21','SGX','STI up about 49 points (Business Today headline)', "DBS +2.1% back above S$60; CSE Global +6.6%, UMS +4.9%."),
 ('2026-12-22','Macro','S&P -0.42% to 7,318.07, Nasdaq -1.08%, Dow -0.04%; chip index -4.6%', "Win streak ends. Brent +3.6% to ~$94. 10-yr ~5.01%. Fed officials expect at least two more hikes next year (AP); consumer confidence fell more than expected."),
 ('2026-12-22','AI','Chip stocks slide as the export bill heads to the President', "Nvidia -4.6% (congressional probe; S&P credit downgrade), AXT -15%, Coherent -12%, Tower -9%, Marvell -7.6%, AMD -5.8%; Cadence -13.9%. China warned of countermeasures."),
 ('2026-12-22','Health','Gilead +3.8% on FDA accelerated approval of its myeloma cell therapy with Arcellx', "Rival Legend Biotech -14%."),
 ('2026-12-22','SGX','STI +0.2% to 4,784.02 (Business Times via Longbridge)', "Banks slightly lower (DBS S$60.50); AEM -4.4%, worst in the Next 50; turnover S$1.2B."),
 ('2026-12-23','Macro','US final Q3 GDP, jobless claims; PCE and durable goods expected', "8:30am ET = 9:30pm SGT."),
 ('2026-12-24','Macro','US early close (1pm ET) for Christmas Eve; Tokyo CPI', ""),
 ('2026-12-25','Macro','Christmas: US, UK, European and SGX markets closed', ""),
 ('2026-12-28','SGX','iEdge Singapore Next 50 changes take effect', "Geo Energy, Bumitama Agri and Hutchison Port Holdings Trust in; CSE Global, UltraGreen.ai and Top Glove out."),
 ('2027-01-05','IPO','Anthropic: next ~303M-share lock-up release', ""),
 ('2027-01-14','AI','TSMC Q4 results; JPMorgan, Citi, Wells Fargo, Morgan Stanley, BlackRock results', ""),
 ('2027-01-27','Macro','Fed meeting', "Markets priced ~80% odds of another 25bp hike (Newsquawk, last week)."),
]
