# Analyst picks for 2026-12-24 SGT, run Thu Dec 24 06:15 SGT (snapshot 2026-12-23 19:08 UTC: SGX = Wed Dec 23 close (16:55 SGT);
# US = Wed Dec 23 at 2:05pm ET, two hours before the close). No newer snapshot was saved by the price runs.
# Fields: sym, thesis, catalyst, risk, (low, base, high) % expected move, conviction, setup
# Horizons: long = 12 months, swing = ~4 weeks, intraday = rest of session (US) / next session (SGX), ipo = 6 months.
# Feed note: the US quotes' previous close is still Monday's (Dec 21), so the feed's "today" column for US names is a two-day move.
#   Wednesday-only moves below are measured from yesterday's pick prices (Tue Dec 22, 3:55pm ET).
# Wed Dec 23 US close (AP via BNN Bloomberg; Motley Fool): S&P 500 +0.8% to 7,378.44; Nasdaq +1.14% to 25,028.96; Dow +0.7% to 50,106.46.
#   Chips "held firmer a day after their steep drops" (AP). Trump showed resistance to the chip-export bill, saying it "could spark a trade war",
#   and left open whether he will sign (Motley Fool). Oil eased after Trump said he had no immediate plan to attack Iran again (Around Prague).
#   Anthropic (ANT) +10.9% to $152.91 after Jefferies named it a top pick ($165) and Wedbush's Ives raised his target to $200.
#   Around Prague cited a hot PCE reading; 10-yr ~5.03% intraday.
# SGX Wed Dec 23 (Longbridge via KuCoin; MT Newswires): STI +0.46% to 4,806.12, near the day's high; 13th close in a row below 5,000.
#   Banks rebounded (UOB +0.6%, DBS +0.6%, OCBC +0.5%). Seatrium +7.4% to S$1.45, fourth straight gain, no company announcement.
#   MT Newswires credited Trump's doubts about the chip bill for the firmer mood.
# Next: US early close Thu Dec 24 (1pm ET); US and SGX shut Fri Dec 25; iEdge Next 50 changes Dec 28.
P = {}

# ---------- AI & chips ----------
P[('long','ai','US')] = [
 ('TSM', "Makes almost every leading AI chip, whoever designs it. ~$347, flat Wednesday, 28% off its high at about 15x forward earnings; analysts see ~70% upside. Little direct China exposure in the export bill.",
  "Q4 results Jan 14", "Taiwan geopolitics; export bill pressures allies", (-24,13,36), 'High', 'Core holding'),
 ('AVGO', "Broadcom ~$396 (+1.9% Wednesday); revenue +97%, 18% off its high. Custom chips for US clouds, not China.",
  "Custom-chip ramps (OpenAI, Anthropic, Meta); Q1 results (Mar 3)", "Customer funding stress; AI hardware selling", (-25,12,40), 'High', 'Leader, results confirmed'),
 ('MU', "Micron ~$770 (-0.6%), about 4x forward earnings; revenue +366% and HBM sold out for 2027.",
  "HBM supply deals; buyback", "Memory pricing turns; export rules", (-45,10,50), 'Medium', 'Cycle leader, more risk'),
 ('NVDA', "Nvidia ~$139 (+3% Wednesday) after Trump said the export bill could spark a trade war. Still 42% off its high at about 8x forward earnings; probe and S&P downgrade remain.",
  "Signing decision; CES (Jan); Q4 results Feb 24", "Bill signed into law; probe findings", (-36,14,50), 'Medium', 'Cheap leader under a cloud'),
 ('ASML', "Only maker of the most advanced chip-printing machines; ~$1,355 (+0.4%), 32% off its high. The bill pushes the Netherlands to tighten China sales.",
  "Q4 orders Jan 27", "Lost China orders; machine delays", (-24,9,32), 'Medium', 'Quality, policy risk'),
]
P[('long','ai','SGX')] = [
 ('V03.SI', "Venture S$14.46 (-0.7% Wednesday), 22% off its high; net cash, low swings. Analysts see ~29% upside.",
  "FY results (Feb 25)", "Slow revenue growth (+7%)", (-12,10,24), 'High', 'Steady value'),
 ('5DD.SI', "Micro-Mechanics S$2.33 (-1.3%): revenue +45%, 40% off its high.",
  "Q1 FY27 results; chip recovery", "Small and thinly traded", (-24,10,36), 'Medium', 'Growth at a discount'),
 ('558.SI', "UMS +1.2% to S$1.67 on 5.8x volume; revenue +61%, 43% off its high. Parts for chip-equipment makers, which the US bill targets in China.",
  "Chip-equipment spending outlook; bill signing decision", "Bill signed; US equipment names weak", (-32,10,44), 'Medium', 'Equipment supplier'),
 ('E28.SI', "Frencken +0.6% to S$1.63; modules for chip and medical equipment, 54% off its high.",
  "Equipment recovery", "Flat revenue", (-26,9,36), 'Medium', 'Recovery'),
 ('AWX.SI', "AEM -0.8% to S$4.73 on 6.4x volume; RSI 27, 58% off its high. Analyst targets look stale after the Jefferies cut.",
  "Court filings; FY results (Feb)", "Cohu lawsuit; share loss to Advantest", (-45,5,50), 'Speculative', 'Downgraded, legal overhang'),
]
P[('swing','ai','US')] = [
 ('AVGO', "+1.9% Wednesday; RSI 70, +30% in a month.", "Target raises", "Overbought; sector selling", (-12,2.5,12), 'Medium', 'Relative strength'),
 ('PLTR', "Palantir +0.9%, 1% off its high (RSI 69). Software, so the export bill matters less.",
  "Government contracts", "Valuation (82x)", (-14,3,14), 'Medium', 'Rotation within AI'),
 ('NVDA', "+3% Wednesday off oversold levels (RSI 41); Trump's doubts about the bill help.", "Signing decision; CES (Jan)", "Bill signed; probe headlines", (-15,4,17), 'Medium', 'Rebound, headline risk'),
 ('TSM', "TSMC flat (RSI 42) after Tuesday's -3%.", "Q4 results Jan 14", "More export news", (-11,3,12), 'Medium', 'Pullback in leader'),
 ('ORCL', "Oracle +0.2% (RSI 62), still 52% off its high; +17% in a month.", "Backlog conversion; funding clarity", "Cash-burn worries return", (-14,3,15), 'Medium', 'Post-results follow-through'),
]
P[('swing','ai','SGX')] = [
 ('V03.SI', "Venture -0.7% (RSI 57); low swings.", "Defensive bid", "Profit-taking", (-5,2,7), 'High', 'Defensive'),
 ('558.SI', "UMS +1.2% on 5.8x volume (RSI 40).", "Chip rebound", "Bill signed", (-11,3,12), 'Medium', 'Pullback, buyers back'),
 ('5DD.SI', "Micro-Mechanics -1.3% (RSI 44).", "Results; chip recovery", "Thin trading", (-8,2.5,10), 'Medium', 'Range'),
 ('E28.SI', "Frencken +0.6% (RSI 40).", "Chip rebound", "Flat revenue", (-9,2,10), 'Medium', 'Base building'),
 ('AWX.SI', "AEM RSI 27 on heavy volume.", "Washout bounce", "More downgrades; lawsuit", (-15,2,16), 'Speculative', 'Oversold'),
]
P[('intraday','ai','US')] = [
 ('NVDA', "+3% Wednesday as chips steadied; half-day session Thursday.", "Follow-through on Trump's bill doubts", "Signing or probe headlines", (-4,0.2,4), 'Medium', 'Bounce'),
 ('AVGO', "+1.9%, the strongest big chip name this week.", "Relative strength", "Thin holiday trade", (-3,0.2,3), 'Medium', 'Leader'),
 ('COHR', "Coherent +2.9% after Tuesday's -12%; China assets keep it headline-driven.", "Bounce continues", "Bill headlines", (-6,0.3,6), 'Speculative', 'Washout bounce'),
 ('PLTR', "+0.9%, near its high.", "Momentum", "Profit-taking", (-3,0.1,3), 'Medium', 'Relative strength'),
 ('MU', "-0.6%, lagged the chip bounce; about 4x forward earnings.", "Catch-up", "Memory selling", (-4,0.2,4), 'Medium', 'Range'),
]
P[('intraday','ai','SGX')] = [
 ('V03.SI', "-0.7%; US chips firmed overnight.", "Next session", "Small range", (-2,0.1,2), 'Medium', 'Defensive'),
 ('558.SI', "+1.2% on 5.8x volume.", "Next session: follows US chips", "Gives back", (-3,0.3,3.5), 'Medium', 'Rebound'),
 ('E28.SI', "+0.6%.", "Next session", "Small range", (-3,0.2,3), 'Medium', 'Rebound'),
 ('AWX.SI', "-0.8% on 6.4x volume; RSI 27.", "Next session: bounce try", "Lawsuit headlines", (-5,0.2,5), 'Speculative', 'Oversold'),
 ('5DD.SI', "-1.3% on thin volume.", "Next session", "Thin trading", (-3,0,3), 'Medium', 'Range'),
]

# ---------- Health ----------
P[('long','hc','US')] = [
 ('LLY', "Obesity-drug leader: revenue +39%, 8% off its high (RSI 30); +0.7% Wednesday.",
  "Orforglipron launch; Q4 results (Feb 3)", "Drug-price policy; new rivals", (-16,8,25), 'High', 'Defensive growth'),
 ('VRTX', "Vertex +1%: steady growth (+12%), 7% off its high, low swings; about 26x forward earnings.",
  "Pain-drug launch; kidney data", "Valuation", (-14,8,22), 'Medium', 'Steady growth'),
 ('MRK', "Merck ~$138 (+1.3%), about 15x forward earnings, 12% off its high; analysts see ~17% upside.",
  "Keytruda subcutaneous rollout", "Keytruda patent cliff (2028)", (-14,7,19), 'Medium', 'Value'),
 ('GILD', "Gilead ~$162 held Tuesday's FDA-approval jump (+0.2% Wednesday); about 16x forward earnings.",
  "Myeloma cell-therapy launch; Q4 results (Feb 9)", "Slow uptake; drug-price policy", (-14,8,22), 'Medium', 'New approval'),
 ('MDGL', "Madrigal +3.3% to ~$455: liver drug Rezdiffra growing fast (revenue +50%); 25% off its high, ~52% analyst upside.",
  "Script data; EU rollout", "Competition from GLP-1 drugs", (-24,14,45), 'Medium', 'Growth'),
]
P[('long','hc','SGX')] = [
 ('Q0F.SI', "IHH runs hospitals across Asia; +0.9% to S$2.25, still oversold (RSI 31). Analysts see ~40% upside.", "Q4 results (Feb 25)", "Currency swings", (-12,10,24), 'Medium', 'Regional leader'),
 ('C2PU.SI', "Parkway Life REIT S$4.03 (+0.2%): hospital leases, 6% off its high, lowest swings in the group.", "Dividend; rent reviews", "US 10-yr above 5%", (-10,6,15), 'Medium', 'Defensive income'),
 ('H02.SI', "Haw Par (Tiger Balm) about 10x earnings with a large cash and investment pile; flat on 9.6x volume, 32% off its high.", "Results (Feb 25)", "Revenue down 8%", (-12,7,17), 'Medium', 'Value'),
 ('BSL.SI', "Raffles Medical +1.2% to S$0.84; 22% off its high.", "Results (Feb 22)", "Shrinking revenue (-7%)", (-10,7,17), 'Medium', 'Recovery'),
 ('AP4.SI', "Riverstone flat at S$0.725 (RSI 31); new CEO since Dec 1.", "New CEO's plans", "Glove price competition", (-15,8,22), 'Medium', 'Value'),
]
P[('swing','hc','US')] = [
 ('LLY', "Defensive leader, 8% off its high (RSI 30).", "Orforglipron news", "Money returns to chips", (-8,3,10), 'High', 'Defensive pullback'),
 ('GILD', "Held Tuesday's +3.8% approval gap.", "Launch news", "Gap fades", (-7,3,9), 'Medium', 'News momentum'),
 ('REGN', "Regeneron +1.1%, 2% off a record (RSI 64).", "Pipeline news", "At the average analyst target", (-9,2,9), 'Medium', 'Relative strength'),
 ('ABBV', "AbbVie +1% (RSI 58), 3% off its high; new obesity licence.", "Deal details", "Drug-price policy", (-7,3,9), 'Medium', 'Defensive'),
 ('INSM', "Sanofi agreed to pay $175 cash; the stock is ~$170.0, a 2.9% gap. Close expected H1 2027.", "Deal approvals", "Deal breaks (falls back toward ~$120)", (-30,1.5,5), 'Medium', 'Merger arbitrage'),
]
P[('intraday','hc','US')] = [
 ('LLY', "Low swings (1.4% a day); +0.7% Wednesday.", "Defensive bid", "Small range", (-2,0.2,2), 'High', 'Defensive'),
 ('INSM', "Trades under the $175 cash offer.", "Spread narrows", "Deal risk", (-1,0.1,1), 'High', 'Merger arbitrage'),
 ('MDGL', "+3.3% Wednesday.", "Follow-through", "Gives back", (-3,0.2,3), 'Medium', 'Momentum'),
 ('ABBV', "+1%; low swings.", "Defensive bid", "Small range", (-2,0.1,2), 'Medium', 'Defensive'),
 ('VKTX', "Viking +1.1%, steadying after last week's -30% (RSI 40).", "Bounce", "More selling as buyout bets unwind", (-7,0,7), 'Speculative', 'Washout'),
]
P[('swing','hc','SGX')] = [
 ('Q0F.SI', "IHH +0.9% (RSI 31) off a long slide.", "Results", "Ringgit swings", (-6,3,9), 'Medium', 'Oversold bounce'),
 ('C2PU.SI', "Parkway Life REIT (RSI 56).", "Defensive bid", "Rates", (-4,2,6), 'Medium', 'Defensive'),
 ('H02.SI', "Haw Par flat on 9.6x volume (RSI 38); cash-rich.", "Support", "Low growth", (-5,2,6), 'Medium', 'Value'),
 ('BSL.SI', "Raffles Medical +1.2% (RSI 59).", "Support", "Low growth", (-5,2,6), 'Medium', 'Range'),
 ('QC7.SI', "Q&M Dental +1.1% on 3.7x volume (RSI 70), +12% in five days; no news found.", "Momentum", "Thin, small stock", (-8,2,10), 'Speculative', 'Volume spike'),
]
P[('intraday','hc','SGX')] = [
 ('Q0F.SI', "+0.9%; still oversold.", "Next session", "Gives back", (-2,0.2,2), 'Medium', 'Bounce'),
 ('C2PU.SI', "+0.2%.", "Next session", "Rate worries (US 10-yr 5%)", (-1.5,0,1.5), 'Medium', 'Defensive'),
 ('BSL.SI', "+1.2%.", "Next session", "Small range", (-1.5,0.1,1.5), 'Medium', 'Range'),
 ('H02.SI', "Flat on heavy volume.", "Next session", "Small range", (-1.5,0,1.5), 'Medium', 'Range'),
 ('QC7.SI', "+1.1% on heavy volume.", "Next session", "Spike fades", (-4,-0.2,4), 'Speculative', 'Volume spike'),
]

# ---------- Finance ----------
P[('long','fin','US')] = [
 ('JPM', "Best-run US bank, about 12x forward earnings, 15% off its high (RSI 36); analysts see ~20% upside. +0.5% Wednesday.", "Q4 results Jan 14", "10-yr above 5%; more Fed hikes", (-16,8,22), 'High', 'Core holding'),
 ('V', "Visa: steady growth (+13%), at its high (+0.6% Wednesday). No chip, crypto or China exposure.", "Holiday spending", "Card-fee regulation", (-12,6,18), 'High', 'Defensive growth'),
 ('GS', "About 11x forward earnings, 30% off its high; flat Wednesday. Leads the big tech IPOs and deals.",
  "Q4 results Jan 19; deal fees", "Market swings hit deals", (-24,9,28), 'Medium', 'Cyclical value'),
 ('SE', "Sea: revenue +43%, $1B buyback; +22% in a month (RSI 65) but still 47% off its high. ~69% analyst upside.",
  "Q4 results (Mar 2)", "Credit costs at Monee; competition", (-30,15,50), 'Medium', 'Oversold growth'),
 ('NU', "Nubank +1.2% Wednesday: revenue +34%, 29% off its high, about 13x forward earnings.", "Q4 results (Feb 24)", "Brazil credit; strong dollar", (-30,13,45), 'Medium', 'Growth at a discount'),
]
P[('long','fin','SGX')] = [
 ('D05.SI', "DBS S$60.76 (+0.4%; banks rebounded together); RSI 20, 23% off its high, ~26% analyst upside. Selling was about missed results and deposit costs, not credit.",
  "Q4 results (Feb 15); 81-cent quarterly dividend", "Margins keep shrinking; slower loans", (-12,9,18), 'High', 'Income leader on sale'),
 ('O39.SI', "OCBC S$24.74 (RSI 23); the only local bank to beat in Q3.",
  "Q4 results (Feb 26)", "Margin squeeze", (-11,8,16), 'Medium', 'Income'),
 ('U11.SI', "UOB +0.3% to S$33.90, 25% off its high; cut margin guidance.", "Fee recovery", "More credit provisions", (-12,7,17), 'Medium', 'Oversold income'),
 ('S68.SI', "SGX S$20.29, 21% off its high; volatile markets lift its volumes.", "Monthly volume data", "Valuation (24x earnings)", (-12,8,18), 'Medium', 'Volatility winner'),
 ('AIY.SI', "iFAST +1% to S$7.26: fintech platform, revenue +23%, 34% off its high; ~57% analyst upside.", "HK pension business", "Market-driven volumes", (-18,13,36), 'Medium', 'Growth'),
]
P[('swing','fin','US')] = [
 ('MA', "Mastercard +0.6% Wednesday, at its high (RSI 51).", "Holiday spending data", "Broad selling", (-7,2.5,7), 'High', 'Steady'),
 ('V', "Visa +0.6%, at its high (RSI 57).", "Holiday spending data", "Broad selling", (-7,2.5,7), 'High', 'Steady'),
 ('JPM', "RSI 36; bank results start Jan 14.", "Oversold bounce", "Rates above 5%", (-9,3,9), 'Medium', 'Oversold quality'),
 ('GS', "RSI 39 into results.", "Results Jan 19", "Risk-off returns", (-10,3,11), 'Medium', 'Rebound'),
 ('SCHW', "Schwab +0.4%: higher rates lift its interest income; RSI 57, low swings.", "Monthly client metrics", "Market swings", (-8,3,9), 'Medium', 'Rate winner'),
]
P[('swing','fin','SGX')] = [
 ('D05.SI', "DBS RSI 20, back above S$60.", "Oversold bounce; dividend support", "Margin worries", (-6,3.5,8), 'High', 'Oversold income'),
 ('O39.SI', "OCBC RSI 23.", "Oversold bounce", "Margin squeeze", (-6,3,8), 'Medium', 'Oversold rebound'),
 ('U11.SI', "UOB RSI 29.", "Rebound", "Further downgrades", (-6,3,8), 'Medium', 'Oversold rebound'),
 ('S68.SI', "SGX (RSI 44).", "Volume data", "Valuation", (-6,3,9), 'Medium', 'Pullback'),
 ('AIY.SI', "iFAST +1% (RSI 40).", "Rebound", "Market-driven volumes", (-8,3,12), 'Medium', 'Oversold growth'),
]
P[('intraday','fin','US')] = [
 ('V', "+0.6%; low swings.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'High', 'Defensive'),
 ('MA', "+0.6%, at its high.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'High', 'Defensive'),
 ('JPM', "+0.5%; RSI 36.", "Bounce continues", "Rates above 5%", (-2,0.2,2), 'Medium', 'Bounce'),
 ('HOOD', "Robinhood +0.5%, +18% in five days.", "Follow-through", "Crypto weakness", (-5,0,5), 'Speculative', 'Momentum'),
 ('NU', "+1.2%, +18% in a month.", "Momentum", "Brazil swings", (-3.5,0.1,3.5), 'Medium', 'Trend'),
]
P[('intraday','fin','SGX')] = [
 ('D05.SI', "+0.4% (RSI 20).", "Next session", "Selling resumes", (-2,0.1,2), 'High', 'Bounce'),
 ('O39.SI', "+0.4%.", "Next session", "Margin worries", (-2,0.1,2), 'Medium', 'Bounce'),
 ('U11.SI', "+0.3%.", "Next session", "Margin worries", (-2,0.1,2), 'Medium', 'Bounce'),
 ('S68.SI', "+0.1%.", "Next session", "Small range", (-2,0.1,2), 'Medium', 'Range'),
 ('AIY.SI', "+1%.", "Next session", "Risk-off", (-3,0,3), 'Medium', 'Range'),
]

# IPO tab (6-month view), all markets
P[('ipo','all','US')] = [
 ('SPCX', "SpaceX ~$157 (+4.4% Wednesday), 16% above its $135 IPO price (RSI 68); held up after its main lock-up ended Dec 8.",
  "Starship progress; Colossus 3 data centre; orbital data-centre plans", "Valuation (48x); heavy capex; AI funding scare", (-35,9,42), 'Medium', 'Mega-cap IPO'),
 ('CHYM', "Chime (IPO $27) ~$33.9 (+1.8%), 25% above its IPO price, 8% off its high. No chip exposure.",
  "Member growth; Q4 results (Feb 24)", "Fintech credit cycle", (-20,7,25), 'Medium', 'Post-IPO uptrend'),
 ('ASBH', "American Savings Bank (IPO $16) at $18.05 (+1.3%); low swings for a new stock, about 10x forward earnings.",
  "Q4 results", "Bank-sector selling", (-14,5,15), 'Medium', 'Steady post-IPO'),
 ('OIG', "Orion180 Insurance (IPO $12) steadied at $10.21 after Tuesday's -5.5%: revenue +58%, about 14x forward earnings.",
  "Q4 results", "Catastrophe losses; small float", (-25,12,38), 'Medium', 'Below IPO price'),
 ('IAM', "Iambic Therapeutics (IPO $16) +1.5% Wednesday to $20.66 after Tuesday's -13.6%; still +58% in a month. 10% daily swings.",
  "Pipeline updates", "Spike keeps reversing; small float", (-45,-2,40), 'Speculative', 'Parabolic, unwinding'),
]

# ---------- Power & grid (data-center power) ----------
P[('long','pwr','US')] = [
 ('GEV', "GE Vernova ~$810 (+1.2%): gas turbines and grid gear sold out for years, revenue +27%. 31% off its high; ~36% analyst upside.", "Q4 results Jan 27", "AI-funding doubts; valuation (30x)", (-28,11,38), 'High', 'Quality at a discount'),
 ('VST', "Vistra ~$149 (+0.4%) holding Monday's nuclear-study jump. About 15x forward earnings, 17% off its high.",
  "Amazon/X-Energy project details; power deals", "Project is only a study; power prices", (-25,11,34), 'High', 'Value with a catalyst'),
 ('CEG', "Constellation ~$282 (+0.7%), +16% in five days; beat Q3 and raised guidance. 23% off its high.", "New long-term power deals", "Data-centre politics; PJM rules", (-22,9,28), 'Medium', 'Beat and raise'),
 ('PWR', "Quanta builds the grid: revenue +57%, 16% off its high; +0.6% Wednesday. Less tied to any one AI customer.", "Utility capex plans", "Valuation (30x)", (-25,8,30), 'Medium', 'Grid builder'),
 ('ETN', "Eaton +1.2%: electrical gear for data centres and utilities, 28% off its high; ~31% analyst upside.", "Q4 results Feb 2", "Data-centre orders slowing", (-22,10,28), 'Medium', 'Quality at a discount'),
]
P[('long','pwr','SGX')] = [
 ('U96.SI', "Sembcorp S$6.40 (-0.3%) after a run on the JPMorgan upgrade; about 10x earnings, but RSI 86 and only ~6% below analyst targets.", "New contracts", "Overbought; little upside to targets", (-12,5,15), 'High', 'Upgraded value'),
 ('BN4.SI', "Keppel S$8.70 (-0.2%): power, data centres and asset management; 34% off its high.", "M1 deal terms; asset sales", "Execution", (-14,10,25), 'Medium', 'Value'),
 ('DCRU.SI', "Digital Core REIT +1.1% to US$0.445: US data-centre REIT, cheap on earnings; RSI 69.", "Leasing news", "US 10-yr above 5%", (-18,9,26), 'Medium', 'Deep value'),
 ('AJBU.SI', "Keppel DC REIT +0.5% to S$2.06: data-centre rents, 14% off its high.", "Dividend", "Rates", (-10,7,17), 'Medium', 'Income'),
 ('544.SI', "CSE Global +1.3% to S$0.805 on 9.4x volume; electrification and data-centre work, 55% off its high. Leaves the iEdge Next 50 on Dec 28.", "New orders", "Index-exit selling; small and volatile", (-30,10,45), 'Speculative', 'Recovery'),
]
P[('swing','pwr','US')] = [
 ('VST', "Vistra held Monday's gain (RSI 65).", "Project details", "Gap fades", (-12,4,15), 'Medium', 'News momentum'),
 ('NRG', "NRG +0.8%, +24% in a month (RSI 62).", "Power deals", "Power prices", (-13,4,15), 'Medium', 'Trend'),
 ('CEG', "+16% in five days (RSI 60).", "Power deals", "Data-centre politics", (-12,3,13), 'Medium', 'Rebound'),
 ('GEV', "+1.2% as AI hardware steadied (RSI 49); 31% off its high.", "AI-power rebound", "Rally fades", (-13,3.5,14), 'Medium', 'Pullback'),
 ('NEE', "NextEra +0.5%: lowest swings in the group; RSI 35.", "Defensive rotation", "Rates above 5%", (-6,2,7), 'Medium', 'Oversold defensive'),
]
P[('swing','pwr','SGX')] = [
 ('BN4.SI', "Keppel -0.2% (RSI 50).", "Deal details; asset sales", "Execution", (-7,3,10), 'Medium', 'Rebound'),
 ('AJBU.SI', "Keppel DC REIT +0.5% (RSI 54).", "Dividend support", "Rates", (-5,2,6), 'Medium', 'Range'),
 ('DCRU.SI', "Digital Core REIT +1.1% (RSI 69).", "Support", "US rates", (-9,2,8), 'Medium', 'Trend'),
 ('U96.SI', "Sembcorp RSI 86 after the upgrade run.", "Contract news", "Profit-taking", (-6,0.5,6), 'Medium', 'Overbought'),
 ('544.SI', "CSE Global +1.3% on heavy volume; index exit Dec 28.", "New orders", "Index-exit selling", (-15,1,14), 'Speculative', 'Base building'),
]
P[('intraday','pwr','US')] = [
 ('VST', "+0.4%; holding Monday's +6.5%.", "Follow-through", "Gap fade", (-3,0.1,3), 'Medium', 'Holding gains'),
 ('CEG', "+0.7%.", "Dip buying", "AI power selling", (-3,0.1,3), 'Medium', 'Range'),
 ('NEE', "+0.5%; low swings (RSI 35).", "Defensive bid", "Rates", (-1.5,0.1,1.5), 'Medium', 'Defensive'),
 ('GEV', "+1.2% with chips.", "Follow-through", "AI hardware selling", (-3,0.1,3), 'Medium', 'Rebound'),
 ('VRT', "Vertiv +1.3% after Tuesday's -6.9%; 51% off its high.", "Bounce", "AI hardware selling", (-5,0.2,5), 'Speculative', 'Bounce watch'),
]
P[('intraday','pwr','SGX')] = [
 ('U96.SI', "-0.3%; RSI 86.", "Next session", "Overbought", (-2,0,2), 'Medium', 'Momentum'),
 ('BN4.SI', "-0.2%.", "Next session", "Trend down", (-2,0.1,2), 'Medium', 'Range'),
 ('AJBU.SI', "+0.5%.", "Next session", "Rate worries for REITs", (-1.2,0,1.2), 'Medium', 'Range'),
 ('DCRU.SI', "+1.1%.", "Next session", "Thin trading", (-2.5,0,2.5), 'Medium', 'Momentum'),
 ('544.SI', "+1.3% on 9.4x volume; leaving the Next 50.", "Next session", "Index selling", (-4,-0.3,4), 'Speculative', 'Range'),
]

# ---------- Defence & industrials ----------
P[('long','def','US')] = [
 ('GE', "GE Aerospace +2.1%: jet-engine services boom, revenue +16%, 7% off its high.", "Q4 results Jan 21", "Valuation (38x)", (-16,10,26), 'High', 'Quality'),
 ('RTX', "RTX +1%: missiles and engines, revenue +11%, steady; 7% off its high. Mideast attacks keep air-defence demand high.", "Q4 results Jan 26", "Engine issues; Mideast easing", (-12,9,23), 'High', 'Core defence'),
 ('HWM', "Howmet +1.7%: jet-engine parts, revenue +29%; 15% off its high, +19% in a month.", "Aerospace build rates", "Valuation (37x)", (-20,11,30), 'Medium', 'Growth at a discount'),
 ('LHX', "L3Harris: space and missile sensors, 27% off its high; flat Wednesday after Tuesday's gain.", "Golden Dome contracts", "Budget fights", (-15,11,28), 'Medium', 'Value'),
 ('AVAV', "AeroVironment -0.8% but +59% in a month after a beat and raise (backlog $2.0B); still 65% off its high.", "Drone and counter-drone orders", "Overbought (RSI 68); volatile", (-32,10,42), 'Speculative', 'Turnaround confirmed'),
]
P[('long','def','SGX')] = [
 ('S63.SI', "ST Engineering flat at S$9.26: record S$37.7B order book, revenue +11%; 19% off its high.", "Contract wins; FY results (Feb 26)", "Valuation (24x)", (-12,12,26), 'High', 'Quality on a dip'),
 ('BS6.SI', "Yangzijiang Shipbuilding +0.4% to S$4.50, about 7.6x earnings, revenue +36%; RSI 70, 15% off its high.", "New ship orders", "US port fees on Chinese ships", (-18,12,30), 'Medium', 'Value with momentum'),
 ('S59.SI', "SIA Engineering +1.4%: aircraft maintenance, 24% off its high.", "Air travel", "Revenue falling (-11%)", (-10,10,24), 'Medium', 'Recovery'),
 ('C52.SI', "ComfortDelGro about 14x earnings, flat Wednesday.", "Overseas contracts", "Slow growth", (-10,7,16), 'Medium', 'Steady'),
 ('H22.SI', "Hong Leong Asia: engines and building materials at about 7.5x earnings, 53% off its high; +0.5%.", "Results (Feb)", "China demand", (-28,14,50), 'Speculative', 'Deep value'),
]
P[('swing','def','US')] = [
 ('RTX', "RTX +1% (RSI 58), low swings.", "Air-defence orders", "Money rotates to tech", (-6,2,7), 'Medium', 'Steady'),
 ('GD', "General Dynamics +0.4%, 4% off its high (RSI 57).", "Defence budget; jet deliveries", "Money rotates to tech", (-6,2.5,8), 'Medium', 'Trend'),
 ('NOC', "Northrop +0.6% (RSI 56).", "Golden Dome; B-21", "Budget fights", (-7,2.5,8), 'Medium', 'Rotation into defence'),
 ('HWM', "Howmet +19% in a month (RSI 68).", "Aerospace build rates", "Profit-taking", (-9,3,10), 'Medium', 'Momentum'),
 ('KTOS', "Kratos -0.8% (RSI 62), 74% off its high; ~107% analyst upside.", "Drone contracts", "Dilution", (-18,4,20), 'Speculative', 'Rebound'),
]
P[('swing','def','SGX')] = [
 ('S63.SI', "ST Engineering flat (RSI 60).", "Contract wins", "Holder selling", (-6,3.5,10), 'Medium', 'Trend'),
 ('BS6.SI', "Yangzijiang +0.4% (RSI 70).", "Orders", "Profit-taking; trade fees", (-8,2.5,10), 'Medium', 'Momentum'),
 ('S59.SI', "SIA Engineering +1.4% (RSI 59).", "Air travel", "Slow growth", (-6,2.5,7), 'Medium', 'Recovery'),
 ('C52.SI', "ComfortDelGro flat (RSI 48).", "Rebound", "Slow growth", (-6,2,6), 'Medium', 'Range'),
 ('H22.SI', "Hong Leong Asia +0.5% (RSI 49).", "Bounce", "China demand", (-12,3,14), 'Speculative', 'Base building'),
]
P[('intraday','def','US')] = [
 ('GE', "+2.1% Wednesday.", "Follow-through", "Small range", (-2,0.1,2), 'Medium', 'Momentum'),
 ('RTX', "+1%; low swings.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'High', 'Defensive'),
 ('NOC', "+0.6%.", "Defensive bid", "Small range", (-2,0.1,2), 'Medium', 'Momentum'),
 ('GD', "+0.4%; low swings.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'Medium', 'Defensive'),
 ('AXON', "Axon -1.7% after +46% in a month (RSI 71).", "Dip buying", "Profit-taking", (-4,-0.2,4), 'Speculative', 'Overbought'),
]
P[('intraday','def','SGX')] = [
 ('S63.SI', "Flat.", "Next session", "Small range", (-2,0.1,2), 'Medium', 'Range'),
 ('S59.SI', "+1.4%.", "Next session", "Small range", (-1.5,0.1,1.5), 'Medium', 'Range'),
 ('BS6.SI', "+0.4%.", "Next session", "Profit-taking", (-2.5,0,2.5), 'Medium', 'Momentum'),
 ('C52.SI', "Flat.", "Next session", "Small range", (-2,0,2), 'Medium', 'Range'),
 ('H22.SI', "+0.5%.", "Next session", "Thin trading", (-3,0,3), 'Speculative', 'Range'),
]

# ---------- Energy (oil and gas) ----------
P[('long','nrg','US')] = [
 ('XOM', "Exxon ~$159 (+0.5%), about 13x forward earnings; oil eased Wednesday after Trump said no immediate plan to attack Iran.", "Buybacks", "Oil falls back if Mideast risk eases", (-17,7,20), 'High', 'Core energy'),
 ('CVX', "Chevron ~$209 (+0.2%): revenue +35%, 11% off its high.", "Hess integration; buybacks", "Oil falls back", (-18,7,22), 'Medium', 'Core energy'),
 ('LNG', "Cheniere: US gas exports on long contracts, so less tied to crude; -0.5% Wednesday, 6% off its high.", "New export capacity", "Gas price swings; post-inclusion fade", (-15,7,20), 'Medium', 'Steady'),
 ('EOG', "EOG +0.4%: about 9x forward earnings, revenue +43%, 11% off its high.", "Buybacks", "Oil price drop", (-20,6,22), 'Medium', 'Value'),
 ('FANG', "Diamondback flat: low-cost Permian producer at about 8x forward earnings; ~34% analyst upside.", "Buybacks", "Oil price drop", (-24,8,30), 'Speculative', 'Value, oil-sensitive'),
]
P[('long','nrg','SGX')] = [
 ('BN4.SI', "Keppel: energy infrastructure, data centres and asset management; 34% off its high, -0.2% Wednesday.", "Asset sales; M1 deal terms", "Execution", (-13,10,22), 'Medium', 'Value'),
 ('5E2.SI', "Seatrium jumped to S$1.44 in our feed (+6.7%; Longbridge: +7.4% to S$1.45 at the close) on 9.1x volume, fourth straight gain, no company news. Still 42% off its high; S$12.2B order book and ongoing buybacks.", "New orders; offshore wind work", "Gives back a no-news spike; contract delays", (-24,8,30), 'Speculative', 'Recovery attempt'),
 ('RE4.SI', "Geo Energy -3.2% to S$0.455; joins the iEdge Next 50 on Dec 28. About 7.3x forward earnings.", "Index buying; firm coal prices", "Indonesian policy risk; volatile", (-35,6,40), 'Speculative', 'Index add'),
 ('5LY.SI', "Marco Polo Marine S$0.101 (-1.9%) after a profit warning.", "FY results", "Profit falling; thin trading", (-30,3,30), 'Speculative', 'Broken growth'),
 ('5WH.SI', "Rex International -6.4% to S$0.044, giving back Tuesday's spike; -77% from its high. No setup.", "None", "Further losses", (-32,-6,20), 'Speculative', 'Avoid'),
]
P[('swing','nrg','US')] = [
 ('OXY', "Occidental -0.5% as oil eased (RSI 34).", "Oil bid", "Oil falls back", (-9,2.5,10), 'Medium', 'Oversold'),
 ('COP', "ConocoPhillips +0.4% (RSI 42).", "Oil bid", "Oil falls back", (-9,2.5,9), 'Medium', 'Oil momentum'),
 ('SLB', "SLB flat, +11% in five days (RSI 38); ~34% analyst upside.", "Oil above $80", "Oil falls back", (-9,3,10), 'Medium', 'Oversold bounce'),
 ('XOM', "Exxon +0.5% (RSI 45).", "Oil bid", "Oil falls back", (-7,2.5,7), 'Medium', 'Quality'),
 ('PSX', "Phillips 66 +0.6%: refiner, revenue +46%; RSI 50. Cheaper crude helps margins.", "Refining margins", "Demand slowdown", (-9,3,11), 'Medium', 'Refiner'),
]
P[('intraday','nrg','US')] = [
 ('PSX', "+0.6%; refiners gain when crude eases.", "Refining margins", "Small range", (-2.5,0.1,2.5), 'Medium', 'Momentum'),
 ('XOM', "+0.5%.", "Oil bid", "Oil keeps easing", (-2,0.1,2), 'Medium', 'Range'),
 ('COP', "+0.4%.", "Oil bid", "Oil keeps easing", (-2.5,0.1,2.5), 'Medium', 'Range'),
 ('CVX', "+0.2%.", "Oil bid", "Oil keeps easing", (-2,0.1,2), 'Medium', 'Range'),
 ('HAL', "+0.3%, +13% in five days (RSI 40).", "Bounce", "Oil reverses", (-4,0.1,4), 'Speculative', 'Bounce'),
]
P[('swing','nrg','SGX')] = [
 ('5E2.SI', "Seatrium +7.4% on 9.1x volume (RSI 68), fourth gain in a row.", "Orders; buybacks", "No-news spike fades", (-12,3,14), 'Speculative', 'Breakout attempt'),
 ('RE4.SI', "Geo Energy -3.2%; Next 50 inclusion Dec 28.", "Index buying", "Gives back after inclusion", (-15,3,18), 'Speculative', 'Index add'),
 ('BN4.SI', "Keppel -0.2% (RSI 50).", "Deal details", "Execution", (-7,3,10), 'Medium', 'Rebound'),
 ('5LY.SI', "Marco Polo Marine -1.9% (RSI 50).", "Results detail", "More selling", (-15,2,15), 'Speculative', 'Post-warning'),
 ('5WH.SI', "Rex International: penny stock, spike already fading.", "None", "Further losses", (-12,-2,8), 'Speculative', 'Avoid'),
]
P[('intraday','nrg','SGX')] = [
 ('5E2.SI', "+7.4% on 9.1x volume, no news.", "Next session: follow-through try", "Profit-taking", (-5,0,5), 'Speculative', 'Spike'),
 ('RE4.SI', "-3.2%; index add Dec 28.", "Next session", "More selling", (-6,0,6), 'Speculative', 'Index add'),
 ('BN4.SI', "-0.2%.", "Next session", "Trend down", (-2,0.1,2), 'Medium', 'Range'),
 ('5LY.SI', "-1.9%.", "Next session", "Thin trading", (-5,0,5), 'Speculative', 'Range'),
 ('5WH.SI', "-6.4%; penny stock in a downtrend.", "None", "Further losses", (-5,-1,4), 'Speculative', 'Avoid'),
]

IPO_LIST = [
 # sym, name, ipo_date, ipo_price, sector, status
 ('ANT','Anthropic (Nasdaq: ANT; priced $83 vs $70-78 range; +10.9% Dec 23 to $152.91 after Jefferies top-pick call, per Motley Fool; next ~303M-share lock-up release Jan 5; not in our price feed)','2026-11-19',83.00,'ai','Listed'),
 ('LIS','LIS Technologies (Nasdaq; priced Dec 17 at $6, mid-range, ~$19M; +17.2% day one per StreetAlpha; not in our price feed)','2026-12-17',6.00,'pwr','Listed'),
 ('FFM','Fairmount Biotech Opportunities (stock-only SPAC; 7.5M shares at $10, ~$75M; Jefferies; trading from Dec 18 per IPOScoop)','2026-12-18',10.00,'hc','Listed'),
 ('LARSU','Laris Growth Acquisition (SPAC; 15M units at $10, ~$150M; BTIG; trading from Dec 18 per IPOScoop)','2026-12-18',10.00,'fin','Listed'),
 ('YHTE','Primagrove ($4-6, 6.3M shares, ~$31.5M; MarketBeat dated Dec 21; Renaissance shows no IPOs for Christmas week; pricing not confirmed)','2026-12-21',None,'fin','Expected'),
 ('KACQ.U','Kartoon Studios Acquisition (SPAC; NYSE; 11.5M units at $10, ~$115M, dated Dec 16 on MarketBeat; pricing not confirmed)','2026-12-16',10.00,'fin','Expected'),
 ('RGNA','RegenLab USA (Nasdaq; 2.5M shares at $6-8; ~$18M; StoneX; dropped from MarketBeat and IPOScoop calendars)','2026-12-14',None,'hc','Expected'),
 ('JUDYU','Judys Acquisition (SPAC; ~$105M; tech, health and logistics; Arc Group Securities; filed week of Dec 7 per Renaissance)','2026-12-11',None,'fin','Filed'),
 ('MW','Tailored Brands (~$500M; refreshed filing with updated financials, per Renaissance Dec 11)','2026-12-11',None,'fin','Filed'),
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
 ('LYCA','Lycia Therapeutics','2026-10-23',18.00,'hc','Listed'),
 ('CTY','City Therapeutics (-17% over Dec 22-23)','2026-10-16',18.00,'hc','Listed'),
 ('AMRO','Amaero','2026-10-15',4.25,'ai','Listed'),
 ('IAM','Iambic Therapeutics (-13.6% Dec 22, +1.5% Dec 23)','2026-10-15',16.00,'hc','Listed'),
 ('RTSN','Retension Pharmaceuticals','2026-10-09',12.00,'hc','Listed'),
 ('TRXB','TRex Bio','2026-10-09',14.00,'hc','Listed'),
 ('ACCV','Accelevation Holdings (+24% in five days)','2026-09-30',18.00,'ai','Listed'),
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

# Dec 24 run: x.com can't be fetched (robots). trackserenity.com now shows "Updated Dec 22, 2026, 9:48 PM UTC" with posts to Dec 23 02:36 UTC.
# Summaries are our own words; tickers are the tracker's tags. Dates are UTC.
X_POSTS = [
 ('2026-12-23','AXTI COHR LITE', "Via tracker (trackserenity): restates the indium-phosphide substrate bottleneck behind AXT and says the congressional chip bill and possible Chinese countermeasures add supply risk for COHR and LITE."),
 ('2026-12-23','AGLT', "Via tracker (trackserenity): notes Agility Robotics is up 171% in a month and calls it his favourite US humanoid name; thinks humanoids only now became a 2027 theme."),
 ('2026-12-23','AXTI', "Via tracker (trackserenity): answers critics about drawdowns by pointing to large year-to-date gains in Sivers, IQE, AXT and Soitec."),
 ('2026-12-22','NVDA', "Via tracker (trackserenity): says Ibiden's substrate capacity is reportedly near sold out to about 2035, and argues upstream supply chains matter more than total AI capex."),
 ('2026-12-22','SIVE', "Via tracker (trackserenity): highlights a first $5.8M order for about 1M lasers from Sivers and sees laser demand growing to over 4B units a year by 2031."),
 ('2026-12-22','AMZN', "Via tracker (trackserenity): makes a case for Riber's chip-growth reactors, linked to STMicro's expansion tied to Amazon supply deals."),
 ('2026-12-19','HSAI', "Via tracker: points to Robosense's +309% robotics-lidar growth and Hesai's +51% as a read-through for robot demand; prefers Western lidar names."),
 ('2026-12-18','ANT GOOGL', "Via tracker (trackserenity): unsure on Anthropic's outlook against Google's resources; thinks Google ultimately wins."),
 ('2026-12-18','MU', "Via tracker (trackserenity): notes Avicena reportedly raised about $100M from Samsung and links optical memory to Micron and SK Hynix."),
 ('2026-12-18','AVGO LITE COHR AAOI', "Via tracker (trackserenity): lists a basket of continuous-wave laser makers, with a not-financial-advice note."),
 ('2026-12-16','MRVL LITE', "Via search snippet: says OmniVision buying Casela, plus a multi-billion Amazon supply deal, shows the most strategic AI companies sit upstream in lasers."),
 ('2026-12-14','AAOI NVDA LITE COHR', "Via tracker: criticises AAOI's repeated at-the-market share sales and points to how NVDA, LITE and COHR financed growth instead."),
]

EVENTS = [
 ('2026-12-22','Macro','S&P -0.42% to 7,318.07, Nasdaq -1.08%, Dow -0.04%; chip index -4.6%', "Win streak ends. Brent +3.6% to ~$94. 10-yr ~5.01%. Fed officials expect at least two more hikes next year (AP); consumer confidence fell more than expected."),
 ('2026-12-22','AI','Chip stocks slide as the export bill heads to the President', "Nvidia -4.6% (congressional probe; S&P credit downgrade), AXT -15%, Coherent -12%, Tower -9%, Marvell -7.6%, AMD -5.8%; Cadence -13.9%. China warned of countermeasures."),
 ('2026-12-22','Health','Gilead +3.8% on FDA accelerated approval of its myeloma cell therapy with Arcellx', "Rival Legend Biotech -14%."),
 ('2026-12-22','SGX','STI +0.2% to 4,784.02 (Business Times via Longbridge)', "Banks slightly lower (DBS S$60.50); AEM -4.4%, worst in the Next 50."),
 ('2026-12-23','Macro','S&P +0.8% to 7,378.44, Nasdaq +1.14% to 25,028.96, Dow +0.7% to 50,106.46', "Chips steadied after Tuesday's drop (AP). Oil eased after Trump said no immediate plan to attack Iran again. 10-yr ~5.03% intraday; a hot PCE reading was cited."),
 ('2026-12-23','AI','Trump questions the chip-export bill', "Says it \"could spark a trade war\" and leaves signing open (Motley Fool). Nvidia +3% by 2pm ET in our feed; Coherent +2.9%."),
 ('2026-12-23','AI','Anthropic (ANT) +10.9% to $152.91', "Jefferies named it a top pick ($165 target); Wedbush's Ives raised his target to $200 (Motley Fool)."),
 ('2026-12-23','SGX','STI +0.46% to 4,806.12, closing near the day high (Longbridge via KuCoin)', "Banks +0.5-0.6%. Seatrium +7.4% to S$1.45 with no company news; Genting Singapore -1.8%."),
 ('2026-12-24','Macro','US early close (1pm ET) for Christmas Eve', "Renaissance: no US IPOs scheduled this week."),
 ('2026-12-25','Macro','Christmas: US, UK, European and SGX markets closed', ""),
 ('2026-12-28','SGX','iEdge Singapore Next 50 changes take effect', "Geo Energy, Bumitama Agri and Hutchison Port Holdings Trust in; CSE Global, UltraGreen.ai and Top Glove out."),
 ('2027-01-01','Macro',"New Year's Day: US and SGX markets closed", ""),
 ('2027-01-05','IPO','Anthropic: next ~303M-share lock-up release', ""),
 ('2027-01-14','AI','TSMC Q4 results; JPMorgan, Citi, Wells Fargo, Morgan Stanley, BlackRock results', ""),
 ('2027-01-27','Macro','Fed meeting', "Markets priced ~80% odds of another 25bp hike (Newsquawk, mid-December)."),
]
