# Analyst picks for 2026-12-04 SGT (snapshot 2026-12-03 21:24 UTC: US prices = Thu Dec 3 close; SGX = Thu Dec 3 close).
# Fields: sym, thesis, catalyst, risk, (low, base, high) % expected move, conviction, setup
# Horizons: long = 12 months, swing = ~4 weeks, intraday = rest of session (US) / next session (SGX), ipo = 6 months.
# Thu Dec 3 (Reuters via FMT): S&P +0.06% to 7,405.98, Nasdaq +0.34% to 24,773.02, Dow -0.20% to 51,156.87. PHLX chip index +3.9%.
# Huang at Senate Banking: said computers with Nvidia chips were smuggled into China further down the supply chain, "I should have been more careful";
#   committee ordered Nvidia to preserve records back to Jan 2023 (confirm by Dec 10) and authorised a Lutnick subpoena if he skips Dec 17. NVDA -0.8%.
# NSA (Dec 2) told national-security systems to speed up the move to post-quantum cryptography after AI labs flagged "recent discoveries".
#   Cybersecurity and quantum stocks jumped 13-20%; bitcoin fell as low as ~$50.7K (two-year low, at its realized price per Glassnode).
#   Coinbase -9.9%, Circle -9.5%, Strategy -15.5%, Robinhood -2.9%.
# Biogen +18.7%: Phase 3 win for litifilimab in cutaneous lupus (two systemic-lupus Phase 3 studies missed).
# DexCom -16%: draft Medicare CGM coverage for non-insulin Type 2 is narrower than hoped (needs 3+ months on drugs and an HbA1c test); Baird cut to Neutral, PT $78. Abbott -4.9%.
# Jobless claims 181,000 (lowest in over 57 years per Reuters). A 25bp Fed hike Dec 9 is largely priced; >70% odds of another in January (CME). Jobs report Fri.
# Oil fell ~3%: WTI settled $84.36, Brent $92.94 (single source: thecircuitry.to) on a 3.3M-barrel US crude build; energy stocks -1% to -3%.
# Anthropic (ANT) +8.3% to $121.04, highest since its IPO. CNBC: Tesla and SpaceX in merger talks, possibly before Christmas.
# SGX Thu: STI about +0.9% to ~5,016 (unofficial; sources disagree). Chip suppliers led: Frencken +5.5%, AEM +4.6%, UMS +3.5%; Seatrium +4%; Geo Energy -3%.
# SGX volume ratios in the snapshot look inflated again, so they are not quoted.
P = {}

# ---------- AI & chips ----------
P[('long','ai','US')] = [
 ('TSM', "Makes almost every leading AI chip, whoever designs it. Revenue +51% at about 16x forward earnings; 23% below its high. +1.4% Thursday as chips rallied.",
  "November sales (~Dec 10); Q4 results Jan 14", "Taiwan geopolitics; US chip-access rules", (-20,15,36), 'High', 'Core holding'),
 ('AVGO', "Custom AI chips plus networking: revenue +86% at about 18x forward earnings, 29% off its high; +14% in five days.",
  "Q4 results Dec 9", "Lumpy custom-chip orders", (-24,16,42), 'High', 'Leader at a discount'),
 ('NVDA', "About 9x forward earnings after revenue +103%, 37% off its high. Huang told senators chips were smuggled to China further down the chain; stock only -0.8% while chips rose 3.9%.",
  "Probe fades; estimate upgrades; CES and GTC", "Records order and Lutnick hearing (Dec 17); export rules", (-30,15,50), 'High', 'Leader, cheap, headline risk'),
 ('MU', "Memory is still the tightest part of AI servers: revenue +379% at about 3.7x forward earnings. +5.8% Thursday, +27% in five days.",
  "FQ1 results Dec 17", "Softer NAND pricing in 2027; 8-9% daily swings", (-42,15,55), 'Medium', 'Cycle leader, more risk'),
 ('COHR', "Coherent: the largest independent laser maker now that Marvell is buying Lumentum; ~$20B multi-year optics deals and a $2B buyback. About 17x forward earnings; +38% in five days.",
  "Buyback; FQ2 results (Feb)", "9% daily swings; gives back the bounce", (-35,13,50), 'Medium', 'Optics leader'),
]
P[('long','ai','SGX')] = [
 ('V03.SI', "Venture: net cash, about 15x earnings, low volatility; analysts see about 32% upside. +2.2% Thursday from RSI in the 20s.",
  "Analyst upgrades", "Slow revenue growth (+7%)", (-12,11,25), 'High', 'Steady value'),
 ('558.SI', "UMS makes precision parts for chip-equipment makers: revenue +61%, about 17.6x earnings. +3.5% Thursday with US equipment names (LRCX +6%); 39% off its high.",
  "Chip-equipment spending outlook", "Follows US equipment makers", (-30,13,45), 'Medium', 'Equipment supplier'),
 ('5DD.SI', "Micro-Mechanics: revenue +45%, 38% off its high, about 20x earnings; RSI 55.",
  "Q1 FY27 results", "Small and thinly traded", (-24,12,36), 'Medium', 'Growth at a discount'),
 ('AWX.SI', "AEM +4.6% to S$5.98 with the chip rally. Revenue doubled in Q3; about 15.5x earnings, 46% off its high.",
  "Court filings; FY results (Feb)", "Cohu lawsuit could drag on or seek an injunction; one large customer", (-45,10,55), 'Speculative', 'Legal overhang'),
 ('E28.SI', "Frencken +5.5% Thursday, among the top SGX gainers; builds modules for chip and medical equipment, 51% off its high at about 14.5x earnings.",
  "Equipment recovery", "Flat revenue", (-26,10,36), 'Medium', 'Recovery'),
]
P[('swing','ai','US')] = [
 ('AVGO', "Results Dec 9 fall inside the window; +14% in five days but RSI only 44.",
  "Q4 results Dec 9", "Results disappoint", (-13,6,18), 'Medium', 'Into results'),
 ('MU', "+5.8% Thursday, +27% in five days; results Dec 17 fall inside the window.",
  "FQ1 results Dec 17", "Memory pricing worries return", (-20,6,25), 'Medium', 'Into results'),
 ('CIEN', "Ciena +21% in five days into its Dec 10 results; optical demand from AI data centres. 53% off its high.",
  "Results Dec 10", "Sell-the-news; 7% daily swings", (-18,6,22), 'Medium', 'Into results'),
 ('ANET', "Arista +23% in five days, 7% off its high (RSI 48); one of the few AI names near highs.",
  "Data-centre network orders", "AI hardware selling", (-12,5,15), 'Medium', 'Relative strength'),
 ('TSM', "+10% in five days, RSI 43; the steadiest large chip name.", "November sales ~Dec 10", "Chip selling returns", (-11,5,15), 'Medium', 'Quality'),
]
P[('swing','ai','SGX')] = [
 ('V03.SI', "Venture +2.2% Thursday (RSI 35); the steadiest name in the group.", "Analyst upgrades", "Low growth", (-6,3,9), 'High', 'Oversold range'),
 ('558.SI', "UMS +3.5% Thursday (RSI 49), +12% in five days.", "Equipment read-across", "US chips fade again", (-15,4,16), 'Medium', 'Rebound'),
 ('AWX.SI', "AEM +4.6% to S$5.98 (RSI 41).", "Rebound continues", "More legal headlines", (-20,4,20), 'Speculative', 'Washout rebound'),
 ('E28.SI', "Frencken +5.5% Thursday, +12% in five days (RSI 41).", "Equipment recovery", "Gives back the jump", (-12,4,14), 'Speculative', 'Rebound'),
 ('5DD.SI', "Micro-Mechanics +0.4% (RSI 55).", "Results", "Thin trading", (-10,3,11), 'Medium', 'Support'),
]
P[('intraday','ai','US')] = [
 ('SNDK', "SanDisk +12.3% Thursday, +37% in five days; memory names led the chip rally.", "Follow-through", "10% daily swings", (-7,0.3,7), 'Speculative', 'Momentum'),
 ('AMD', "+7.1% Thursday, +21% in five days.", "Follow-through", "Jobs-report jitters", (-5,0.2,5), 'Medium', 'Momentum'),
 ('NVDA', "-0.8% on hearing day while chips rose 3.9%.", "Catch-up after the hearing", "More probe headlines", (-5,0.2,5), 'Speculative', 'Laggard'),
 ('MU', "+5.8% Thursday.", "Memory momentum", "Profit-taking", (-5,0.2,5), 'Medium', 'Momentum'),
 ('AVGO', "+1.1% Thursday ahead of Dec 9 results.", "Into-results bid", "Chip selling", (-3.5,0.2,3.5), 'Medium', 'Into results'),
]
P[('intraday','ai','SGX')] = [
 ('E28.SI', "Rose 5.5%.", "Next session: follow-through", "Fades after a big day", (-4,0.2,4), 'Speculative', 'Momentum'),
 ('AWX.SI', "Rose 4.6%.", "Next session: follow-through", "Legal headlines", (-5,0.2,5), 'Speculative', 'Momentum'),
 ('558.SI', "Rose 3.5%; US chip-equipment names rose 4-6% overnight.", "Next session: follow-through", "Profit-taking", (-4,0.3,4), 'Medium', 'Momentum'),
 ('V03.SI', "Rose 2.2%.", "Next session", "Small range", (-2,0.2,2), 'Medium', 'Range'),
 ('MZH.SI', "Nanofilm +0.7%, +12% in five days.", "Next session", "Thin trading", (-3,0.1,3), 'Speculative', 'Range'),
]

# ---------- Health ----------
P[('long','hc','US')] = [
 ('LLY', "Obesity-drug leader: revenue +39%, 4% off its high; eased 1.4% Thursday. Little analyst upside left, so the base case is modest.",
  "Orforglipron launch; Q4 results (Feb)", "Drug-price policy", (-16,8,25), 'High', 'Defensive growth'),
 ('MDGL', "Madrigal's liver drug Rezdiffra is growing fast (revenue +50%); 25% off its high with 52% analyst upside. +1.5% Thursday.",
  "Script data; EU rollout", "Competition from GLP-1 drugs", (-22,16,45), 'Medium', 'Growth'),
 ('VRTX', "Vertex: steady growth (+12%), 6% off its high; about 27x earnings.",
  "Pain-drug launch; kidney data", "Valuation", (-14,8,22), 'Medium', 'Steady growth'),
 ('MRK', "Merck: about 16x forward earnings, 9% off its high, 13% analyst upside.",
  "Keytruda subcutaneous rollout", "Keytruda patent cliff (2028); Summit/Akeso rival", (-14,6,18), 'Medium', 'Value'),
 ('ARGX', "argenx at a record after the EMPASSION Phase 3 win (+33% in a month). Revenue +52%; analyst targets have not caught up.",
  "Target upgrades; filings for the new drug", "Valuation after the jump (RSI 80)", (-18,7,25), 'Medium', 'Growth leader'),
]
P[('long','hc','SGX')] = [
 ('Q0F.SI', "IHH runs hospitals across Asia; analysts see 32% upside at about 27x earnings. -1.7% Thursday.", "Q4 results (Feb)", "Currency swings", (-12,11,24), 'Medium', 'Regional leader'),
 ('C2PU.SI', "Parkway Life REIT: steady hospital and nursing-home rents, 7.5% off its high.", "Dividend", "US 10-yr yield above 5%", (-9,6,15), 'High', 'Income'),
 ('H02.SI', "Haw Par (Tiger Balm) trades near 10x earnings with a large cash and investment pile; 30% off its high. +1.2% Thursday.", "Results (Feb)", "Revenue down 8%", (-12,7,17), 'Medium', 'Value'),
 ('AP4.SI', "Riverstone: Q3 revenue at a 3-year high; about 14.6x earnings with 19% analyst upside. Flat Thursday; new CEO since Dec 1.", "New CEO's plans", "Glove price competition", (-15,8,22), 'Medium', 'Value'),
 ('BSL.SI', "Raffles Medical: Singapore hospital group, 23% off its high, steady.", "Results (Feb)", "Shrinking revenue (-7%)", (-10,7,17), 'Medium', 'Recovery'),
]
P[('swing','hc','US')] = [
 ('BIIB', "Biogen +18.7% to a 52-week high: Phase 3 win for litifilimab in skin lupus (two systemic-lupus studies missed). Already above the average analyst target.", "Filing plans; target upgrades", "Overbought (RSI 78); systemic-lupus misses", (-12,3,12), 'Speculative', 'Post-news momentum'),
 ('LLY', "Defensive leader, 4% off its high (RSI 43) after a 1.4% dip.", "Orforglipron news", "Rotation back into tech", (-8,3,10), 'High', 'Defensive'),
 ('VKTX', "Up 32% in a month (RSI 71); obesity-pill data are the driver.", "Data and deal talk", "Gives back the run", (-20,5,22), 'Speculative', 'Momentum'),
 ('INSM', "Sanofi agreed to pay $175 cash; the stock is ~$170.6, a 2.6% gap. Close expected H1 2027.", "Deal approvals; rival bid", "Deal breaks (falls back toward ~$120)", (-30,1.5,5), 'Medium', 'Merger arbitrage'),
 ('MDGL', "Madrigal +14% in a month (RSI 60); 52% analyst upside.", "Script data; deal talk", "Biotech risk-off", (-12,5,17), 'Medium', 'Trend'),
]
P[('intraday','hc','US')] = [
 ('BIIB', "+18.7% Thursday on the skin-lupus Phase 3 win.", "Follow-through; target upgrades", "Profit-taking after a big gap", (-5,0.2,5), 'Speculative', 'Post-news momentum'),
 ('DXCM', "DexCom -16% on a narrower-than-hoped draft Medicare glucose-monitor rule and a Baird downgrade.", "Oversold bounce; rule is only a draft", "More downgrades", (-5,0.2,5), 'Speculative', 'Bounce watch'),
 ('ALNY', "Alnylam +7.5% Thursday on heavy volume; 63% off its high.", "Follow-through", "Volatile", (-4,0.2,4), 'Speculative', 'Momentum'),
 ('ARGX', "+4.3% Thursday to another record.", "Momentum", "Overbought (RSI 80)", (-4,0.1,4), 'Speculative', 'Momentum'),
 ('INSM', "Trades ~2.6% under the $175 cash offer.", "Spread narrows", "Deal risk", (-1,0.1,1), 'High', 'Merger arbitrage'),
]
P[('swing','hc','SGX')] = [
 ('H02.SI', "Haw Par +1.2% Thursday (RSI 53); cash-rich.", "Support", "Low growth", (-5,2,6), 'Medium', 'Value'),
 ('Q0F.SI', "IHH -1.7% Thursday (RSI 39).", "Results", "Ringgit swings", (-6,3,9), 'Medium', 'Pullback'),
 ('C2PU.SI', "Parkway Life REIT +0.3% (RSI 35); the lowest-volatility name in the group.", "Dividend", "Rates", (-4,1.5,5), 'High', 'Range'),
 ('AP4.SI', "Riverstone flat (RSI 61) after a strong month.", "New CEO's plans", "Glove prices", (-8,3,10), 'Medium', 'Pause'),
 ('BSL.SI', "Raffles Medical flat (RSI 38).", "Support", "Low volume", (-5,2,6), 'Medium', 'Range'),
]
P[('intraday','hc','SGX')] = [
 ('H02.SI', "Rose 1.2%.", "Next session", "Small range", (-1.5,0.2,1.5), 'Medium', 'Momentum'),
 ('Q0F.SI', "Fell 1.7%.", "Next session: bounce", "More selling", (-2,0.2,2), 'Medium', 'Bounce watch'),
 ('C2PU.SI', "Rose 0.3%.", "Next session", "REIT weakness", (-1,0.1,1), 'Medium', 'Range'),
 ('AP4.SI', "Flat.", "Next session", "Small range", (-2.5,0.1,2.5), 'Medium', 'Range'),
 ('BSL.SI', "Flat.", "Next session", "Small range", (-1.5,0.1,1.5), 'Medium', 'Range'),
]

# ---------- Finance ----------
P[('long','fin','US')] = [
 ('JPM', "Best-run US bank, 12% off its high at about 12.5x forward earnings (RSI 32). Strong jobs data and higher rates support interest income.", "Q4 results Jan 14", "Credit cycle; market swings", (-15,8,22), 'High', 'Core holding'),
 ('V', "Visa: steady growth (+13%), 1.5% off its high. No crypto or AI exposure.", "Holiday spending", "Card-fee regulation", (-12,6,18), 'High', 'Defensive growth'),
 ('GS', "About 11x forward earnings, 27% off its high; led Anthropic's record IPO, now trading 46% above its offer price.",
  "Deal fees; Q4 results Jan 19", "Volatility hits deals and trading", (-20,10,28), 'Medium', 'Cyclical value'),
 ('NU', "Nubank: revenue +34% at about 11x forward earnings, 35% off its high; -2.7% Thursday.", "Q4 results (Feb)", "Brazil credit; strong dollar", (-30,14,45), 'Medium', 'Growth at a discount'),
 ('SE', "Sea: revenue +43%; $1B buyback. About 15x forward earnings, 51% off its high.",
  "Q4 results (Mar)", "Credit costs at Monee; competition", (-30,16,50), 'Medium', 'Oversold growth'),
]
P[('long','fin','SGX')] = [
 ('D05.SI', "DBS at S$66.48, 15.5% off its high (RSI 22); 81-cent quarterly dividend.",
  "Q4 results (Feb)", "Margins if rates fall; stronger SGD", (-10,8,16), 'High', 'Income leader'),
 ('O39.SI', "OCBC was the only local bank to beat in Q3 and raised loan-growth guidance; +1.7% Thursday from RSI in the teens.",
  "Q4 results (Feb)", "Margin squeeze", (-10,7,15), 'Medium', 'Income'),
 ('U11.SI', "UOB: missed Q3 and cut margin guidance; 19% off its high, +1% Thursday.", "Fee recovery", "More credit provisions", (-12,7,17), 'Medium', 'Oversold income'),
 ('S68.SI', "SGX gains from volatile, busy markets; 19% off its high. From Jan 2027 its RegCo takes over IPO prospectus reviews.", "Monthly volume data", "Already priced (25x earnings)", (-12,8,18), 'Medium', 'Volatility winner'),
 ('AIY.SI', "iFAST: fintech platform, revenue +23%, 32% off its high with 52% analyst upside; +1.6% Thursday.", "HK pension business", "Market-driven volumes", (-18,14,36), 'Medium', 'Growth'),
]
P[('swing','fin','US')] = [
 ('MA', "Mastercard 1% off its high (RSI 57); no crypto exposure.", "Holiday spending data", "Rotation into tech", (-6,2.5,7), 'High', 'Steady'),
 ('V', "Visa 1.5% off its high (RSI 57).", "Holiday spending data", "Rotation into tech", (-6,2.5,7), 'High', 'Steady'),
 ('APO', "Apollo +1.2% Thursday, +9% in a month (RSI 55); about 12x forward earnings.", "Private-credit fundraising", "Private-credit worries", (-9,4,12), 'Medium', 'Relative strength'),
 ('GS', "Goldman RSI 35; deal pipeline building for 2027.", "Deal news", "Market swings", (-9,4,11), 'Medium', 'Oversold quality'),
 ('AFRM', "Affirm -4% Thursday after a 13% run; holiday buy-now-pay-later season.", "Holiday spending data", "Credit worries; 4% daily swings", (-12,5,15), 'Medium', 'Pullback'),
]
P[('swing','fin','SGX')] = [
 ('D05.SI', "DBS RSI 22.", "Dividend support", "Margin worries", (-4,3,7), 'High', 'Oversold income'),
 ('O39.SI', "OCBC +1.7% Thursday (RSI 30).", "Post-results recovery", "Margin squeeze", (-4,2.5,6), 'Medium', 'Oversold rebound'),
 ('U11.SI', "UOB +1% (RSI 32).", "Rebound", "Further downgrades", (-5,3,8), 'Medium', 'Oversold rebound'),
 ('S68.SI', "SGX +0.9% Thursday (RSI 49); busy markets lift volumes.", "Volume data", "Valuation", (-5,3,8), 'Medium', 'Volatility winner'),
 ('AIY.SI', "iFAST +1.6% (RSI 32).", "Rebound", "Market-driven volumes", (-8,4,12), 'Medium', 'Oversold growth'),
]
P[('intraday','fin','US')] = [
 ('COIN', "Coinbase -9.9% as bitcoin hit a two-year low near $51K on post-quantum encryption fears.", "Oversold bounce (RSI 25)", "Bitcoin keeps falling", (-6,0.2,6), 'Speculative', 'Bounce watch'),
 ('CHYM', "Chime +1.9% Thursday to a record high.", "Momentum", "Profit-taking", (-3,0.2,3), 'Medium', 'Momentum'),
 ('APO', "+1.2% Thursday.", "Follow-through", "Small range", (-3,0.2,3), 'Medium', 'Momentum'),
 ('KKR', "+0.6% Thursday while banks fell.", "Follow-through", "Small range", (-3,0.1,3), 'Medium', 'Relative strength'),
 ('V', "-0.7% Thursday, near its high.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'High', 'Range'),
]
P[('intraday','fin','SGX')] = [
 ('O39.SI', "Rose 1.7%.", "Next session: follow-through", "Small range", (-1.3,0.2,1.5), 'Medium', 'Momentum'),
 ('AIY.SI', "Rose 1.6%.", "Next session", "Volatile", (-2.5,0.2,2.5), 'Medium', 'Momentum'),
 ('U11.SI', "Rose 1%.", "Next session", "Small range", (-1.3,0.2,1.5), 'Medium', 'Range'),
 ('D05.SI', "Flat (RSI 22).", "Next session: bounce", "Trend down", (-1.3,0.2,1.5), 'High', 'Bounce watch'),
 ('S68.SI', "Rose 0.9%.", "Next session", "Small range", (-1.5,0.2,1.5), 'Medium', 'Range'),
]

# IPO tab (6-month view), all markets
P[('ipo','all','US')] = [
 ('SPCX', "SpaceX (IPO $135) is about $139, +9% in five days but 34% under its high. CNBC reports merger talks with Tesla, possibly before Christmas.",
  "Tesla merger terms; Starship progress; lock-up expiries", "Valuation; heavy capex; deal terms may disappoint", (-35,12,45), 'Medium', 'Mega-cap IPO'),
 ('CHYM', "Chime (IPO $27) trades about 31% above its IPO price, at a record high (RSI 62).",
  "Member growth", "Fintech credit cycle", (-18,8,25), 'Medium', 'Post-IPO uptrend'),
 ('LYCA', "Lycia Therapeutics (IPO $18) jumped 13% Thursday to a new high near $42.9, +55% in a month; 26% analyst upside left.",
  "Pipeline updates", "Biotech swings; extended (RSI 71)", (-35,8,40), 'Speculative', 'Post-IPO momentum'),
 ('IAM', "Iambic Therapeutics (IPO $16) +11% Thursday to ~$20.3, +51% in a month; revenue +142%, 34% analyst upside.",
  "Pipeline updates", "12% daily swings", (-40,9,45), 'Speculative', 'Post-IPO momentum'),
 ('ASBH', "American Savings Bank (IPO $16) is up 18% since listing with low swings for a new stock.",
  "Q4 results", "Bank-sector selling", (-12,5,15), 'Medium', 'Steady post-IPO'),
]

# ---------- Power & grid (data-center power) ----------
P[('long','pwr','US')] = [
 ('GEV', "GE Vernova: gas turbines and grid gear sold out for years, revenue +27%. 28% off its high with 36% analyst upside; +18% in five days.", "Q4 results Jan 27", "Data-centre policy; valuation (32x)", (-25,13,40), 'High', 'Quality at a discount'),
 ('CEG', "Constellation beat Q3 and raised 2026 guidance; still 30% off its high at about 20x forward earnings.", "New long-term power deals", "Data-centre politics; PJM rules", (-22,13,32), 'High', 'Beat and raise'),
 ('PWR', "Quanta builds the grid: revenue +57%; +20% in five days, 13% off its high.", "Utility capex plans", "Data-centre policy; RSI 63", (-25,10,32), 'Medium', 'Grid builder'),
 ('ETN', "Eaton: electrical gear for data centres and utilities, 23% off its high at about 22x forward earnings.", "Q4 results Feb 2", "Data-centre orders slowing", (-20,12,32), 'Medium', 'Quality at a discount'),
 ('VRT', "Vertiv: data-centre cooling and power, revenue +61% at about 21x forward earnings, 45% off its high; +19% in five days.", "Order backlog updates", "Most exposed to a data-centre slowdown", (-35,16,50), 'Medium', 'Oversold growth'),
]
P[('long','pwr','SGX')] = [
 ('U96.SI', "Sembcorp: power and renewables at about 9x earnings, 22% off its high; +1.7% Thursday.", "New contracts", "Power prices", (-12,8,18), 'Medium', 'Value'),
 ('BN4.SI', "Keppel: power, data centres and asset management, about 15x earnings with 38% analyst upside; +2.1% Thursday from RSI in the teens.", "M1 deal terms; asset sales", "Execution; SG data-centre chip rule", (-14,11,25), 'Medium', 'Value'),
 ('DCRU.SI', "Digital Core REIT: US data-centre REIT, about 9x earnings with 63% analyst upside; +2.4% Thursday.", "Leasing news", "Tenant concentration; US 10-yr above 5%", (-16,10,26), 'Medium', 'Deep value'),
 ('AJBU.SI', "Keppel DC REIT: data-centre rents, 14% off its high; +2% Thursday from RSI near 20.", "Dividend", "Rates", (-10,7,17), 'Medium', 'Income'),
 ('544.SI', "CSE Global: electrification and data-centre work, about 10x earnings, 52% off its high; +4.9% Thursday.", "New orders", "Small and volatile", (-30,13,45), 'Speculative', 'Recovery'),
]
P[('swing','pwr','US')] = [
 ('CEG', "Constellation +0.9% Thursday (RSI 41); lagged the five-day bounce.", "Power deals", "Data-centre politics", (-10,5,14), 'Medium', 'Catch-up'),
 ('TLN', "Talen +3.3% Thursday (RSI 54), 9% off its high; about 12x forward earnings.", "Capacity deals", "Data-centre politics", (-13,5,16), 'Medium', 'Relative strength'),
 ('GEV', "GE Vernova +2.8% Thursday, +18% in five days (RSI 53).", "Order news", "AI capex fears", (-14,5,18), 'Medium', 'Rebound'),
 ('VST', "Vistra +10% in five days (RSI 49); about 14x forward earnings with 48% analyst upside.", "Power deals", "Power prices", (-12,5,16), 'Medium', 'Rebound'),
 ('PWR', "Quanta flat Thursday after +20% in five days (RSI 63).", "Utility capex", "Data-centre policy", (-10,3,13), 'Medium', 'Trend'),
]
P[('swing','pwr','SGX')] = [
 ('BN4.SI', "Keppel +2.1% Thursday (RSI 23).", "Deal details; asset sales", "Execution", (-7,3,10), 'Medium', 'Oversold rebound'),
 ('544.SI', "CSE Global +4.9% Thursday, +12% in five days.", "New orders", "Volatile", (-15,4,16), 'Speculative', 'Base building'),
 ('U96.SI', "Sembcorp +1.7% (RSI 36).", "Contracts", "Power prices", (-5,2.5,7), 'Medium', 'Oversold'),
 ('AJBU.SI', "Keppel DC REIT +2% (RSI 30).", "Oversold bounce", "Rates", (-5,1.5,6), 'Medium', 'Oversold'),
 ('DCRU.SI', "Digital Core REIT +2.4% (RSI 41).", "Support", "US data-centre worries", (-8,2,8), 'Medium', 'Range'),
]
P[('intraday','pwr','US')] = [
 ('TLN', "+3.3% Thursday.", "Follow-through", "Profit-taking", (-3.5,0.2,3.5), 'Medium', 'Momentum'),
 ('GEV', "+2.8% Thursday.", "Follow-through", "AI power selling", (-3.5,0.2,3.5), 'Medium', 'Momentum'),
 ('BE', "Bloom +49% in five days; +0.6% Thursday.", "Momentum returns", "10% daily swings", (-7,0.2,7), 'Speculative', 'Volatile momentum'),
 ('VRT', "+1.3% Thursday.", "Follow-through", "AI hardware selling", (-4,0.2,4), 'Medium', 'Momentum'),
 ('NRG', "+1.1% Thursday, +12% in five days.", "Follow-through", "Power prices", (-3.5,0.2,3.5), 'Medium', 'Momentum'),
]
P[('intraday','pwr','SGX')] = [
 ('544.SI', "Rose 4.9%.", "Next session: follow-through", "Volatile", (-5,0.2,5), 'Speculative', 'Momentum'),
 ('BN4.SI', "Rose 2.1% (RSI 23).", "Next session", "Trend down", (-2,0.3,2.5), 'Medium', 'Bounce'),
 ('DCRU.SI', "Rose 2.4%.", "Next session", "REIT selling", (-2,0.1,2), 'Medium', 'Range'),
 ('AJBU.SI', "Rose 2%.", "Next session", "Rates", (-1.2,0.2,1.2), 'Medium', 'Bounce'),
 ('U96.SI', "Rose 1.7%.", "Next session", "Small range", (-1.5,0.2,1.8), 'Medium', 'Range'),
]

# ---------- Defence & industrials ----------
P[('long','def','US')] = [
 ('GE', "GE Aerospace: jet-engine services boom, revenue +16%, 11% off its high; +7% in five days.", "Q4 results Jan 21", "Valuation (36x)", (-15,10,26), 'High', 'Quality'),
 ('RTX', "RTX: missiles and engines, revenue +11%, steady; 11% analyst upside. Gulf attacks keep air-defence demand high.", "Q4 results Jan 26", "Engine issues", (-12,9,23), 'High', 'Core defence'),
 ('HWM', "Howmet: jet-engine parts, revenue +29%, 21% off its high with 28% analyst upside; +10% in five days.", "Aerospace build rates", "Valuation (35x)", (-20,13,32), 'Medium', 'Growth at a discount'),
 ('LHX', "L3Harris: space and missile sensors, 29% off its high, 23% analyst upside.", "Golden Dome contracts", "Budget fights", (-15,12,30), 'Medium', 'Value'),
 ('NOC', "Northrop: B-21 and missile defence, about 20x earnings, 24% off its high; +3.5% Thursday (RSI 69).", "Golden Dome contracts", "Budget fights", (-15,9,27), 'Medium', 'Value'),
]
P[('long','def','SGX')] = [
 ('S63.SI', "ST Engineering: record S$37.7B order book and nine-month revenue +10%; 21% off its high with 28% analyst upside. +1.9% Thursday.", "Contract wins; FY results (Feb)", "Valuation (23x)", (-12,12,26), 'High', 'Quality on a dip'),
 ('BS6.SI', "Yangzijiang Shipbuilding: about 7x earnings, revenue +36%; 18% off its high.", "New ship orders", "US port fees on Chinese ships; new tariffs", (-18,13,32), 'Medium', 'Value'),
 ('S59.SI', "SIA Engineering: aircraft maintenance, 25% off its high, 34% analyst upside.", "Air travel", "Revenue falling (-11%)", (-10,10,24), 'Medium', 'Recovery'),
 ('C52.SI', "ComfortDelGro: steady transport earnings at about 13x; +2.5% Thursday from RSI near 20.", "Overseas contracts", "Slow growth", (-8,7,15), 'Medium', 'Steady'),
 ('H22.SI', "Hong Leong Asia: engines and building materials at about 7.5x earnings, 52% off its high; +2.2% Thursday.", "Results (Feb)", "China demand; no floor yet", (-28,14,50), 'Speculative', 'Deep value'),
]
P[('swing','def','US')] = [
 ('NOC', "Northrop +3.5% Thursday (RSI 69); missile defence in focus after Gulf attacks.", "Golden Dome news", "Overbought", (-6,3,9), 'Medium', 'Relative strength'),
 ('LMT', "Lockheed +1.9% Thursday (RSI 56); Gulf missile threats keep demand high.", "Defensive rotation; Gulf tension", "F-35 issues", (-6,3,9), 'Medium', 'Rotation'),
 ('GD', "General Dynamics 6% off its high (RSI 60); subs and Gulfstream jets.", "Defence budget; jet deliveries", "Budget fights", (-6,3,9), 'Medium', 'Trend'),
 ('HWM', "Howmet +1.5% Thursday, +10% in five days (RSI 56).", "Aerospace data", "Valuation", (-8,4,11), 'Medium', 'Trend'),
 ('AVAV', "AeroVironment +19% in five days into its Dec 8 results (per Yahoo); 72% off its high.", "Results Dec 8", "Volatile; results disappoint", (-18,5,20), 'Speculative', 'Into results'),
]
P[('swing','def','SGX')] = [
 ('S63.SI', "ST Engineering +1.9% Thursday (RSI 32).", "Contract wins", "Holder selling", (-6,4,10), 'Medium', 'Oversold rebound'),
 ('BS6.SI', "Yangzijiang +1.2% (RSI 43).", "Orders", "Trade fees", (-8,4,12), 'Medium', 'Support'),
 ('S59.SI', "SIA Engineering +1.5% (RSI 25).", "Air travel", "Slow growth", (-6,2,7), 'Medium', 'Oversold'),
 ('C52.SI', "ComfortDelGro +2.5% (RSI 34).", "Support", "Slow growth", (-4,1.5,5), 'Medium', 'Oversold bounce'),
 ('H22.SI', "Hong Leong Asia +2.2% (RSI 30).", "Bounce", "China demand", (-12,3,14), 'Speculative', 'Base building'),
]
P[('intraday','def','US')] = [
 ('AVAV', "+4.7% Thursday ahead of Dec 8 results.", "Into-results bid", "Volatile", (-5,0.2,5), 'Speculative', 'Into results'),
 ('NOC', "+3.5% Thursday.", "Defence bid", "Overbought", (-2,0.1,2), 'Medium', 'Momentum'),
 ('KTOS', "Kratos +2.6% Thursday, +11% in five days.", "Drone demand", "Volatile", (-4,0.2,4), 'Speculative', 'Momentum'),
 ('LMT', "+1.9% Thursday.", "Follow-through", "Small range", (-2,0.2,2), 'Medium', 'Momentum'),
 ('CAT', "+1.7% Thursday, +10% in five days.", "Data-centre power gear", "Cyclical selling", (-3,0.2,3), 'Medium', 'Momentum'),
]
P[('intraday','def','SGX')] = [
 ('C52.SI', "Rose 2.5%.", "Next session", "Small range", (-1.5,0.2,1.5), 'Medium', 'Bounce'),
 ('H22.SI', "Rose 2.2%.", "Next session", "Thin trading", (-3,0.2,3), 'Speculative', 'Bounce'),
 ('S63.SI', "Rose 1.9% (RSI 32).", "Next session", "Trend down", (-2.5,0.3,3), 'Medium', 'Bounce'),
 ('S59.SI', "Rose 1.5%.", "Next session", "Small range", (-1.5,0.2,1.5), 'Medium', 'Range'),
 ('BS6.SI', "Rose 1.2%.", "Next session", "Tariff headlines", (-2.5,0.2,2.5), 'Medium', 'Range'),
]

# ---------- Energy (oil and gas) ----------
P[('long','nrg','US')] = [
 ('CVX', "Chevron: revenue +35%, about 13x earnings, 10% off its high. Oil fell ~3% Thursday (WTI ~$84, Brent ~$93) on a US crude build, but Gulf tanker attacks continue.", "Hess integration; buybacks", "Oil falls further if Gulf exports hold up", (-16,8,24), 'High', 'Core energy'),
 ('XOM', "Exxon: steady cash flow, about 13x earnings, 14% analyst upside; RSI 34 after a 9% monthly slide.", "Buybacks; higher oil", "Oil price drop", (-15,8,21), 'High', 'Core energy'),
 ('FANG', "Diamondback: low-cost Permian producer at about 8.5x earnings, 31% analyst upside; -3.3% Thursday.", "Buybacks; higher oil", "Oil price drop", (-22,12,32), 'Medium', 'Value'),
 ('LNG', "Cheniere: US gas exports on long contracts; less tied to oil. 2% off its high (RSI 64); Gulf disruption helps US LNG.", "New export capacity", "Gas price swings", (-15,6,20), 'Medium', 'Steady'),
 ('EOG', "EOG: about 9x earnings, revenue +43%, 9.5% off its high; -2.4% Thursday.", "Buybacks", "Oil price drop", (-16,7,22), 'Medium', 'Value'),
]
P[('long','nrg','SGX')] = [
 ('BN4.SI', "Keppel: energy infrastructure, data centres and asset management at about 15x earnings; +2.1% Thursday.", "Asset sales; M1 deal terms", "Execution", (-13,10,22), 'Medium', 'Value'),
 ('5E2.SI', "Seatrium +4% Thursday to S$1.29 from RSI near 10; still -30% in a month. About 9x earnings and 78% analyst upside, but no floor yet.", "New orders; higher oil", "Order book shrinking; contract delays", (-22,8,30), 'Speculative', 'Recovery, falling knife'),
 ('RE4.SI', "Geo Energy gave back 3% Thursday to S$0.485 after Wednesday's 11% jump; about 8x earnings, 72% analyst upside.", "Q3 update; firm energy prices", "Indonesian policy risk; volatile", (-35,8,40), 'Speculative', 'Rebound'),
 ('5LY.SI', "Marco Polo Marine +1% Thursday after a profit-warning sell-off; about 9.4x earnings.", "FY results", "Profit falling; thin trading", (-30,5,30), 'Speculative', 'Broken growth'),
 ('5WH.SI', "Rex International flat, in a long downtrend (-76% from its high); no setup.", "None", "Further losses", (-30,-5,20), 'Speculative', 'Avoid'),
]
P[('swing','nrg','US')] = [
 ('DVN', "Devon -3% Thursday (RSI 38); about 8.4x earnings, 38% analyst upside; more oil-price leverage than the majors.", "Oil steadies above $80", "Oil price drop", (-10,5,14), 'Medium', 'Oil leverage'),
 ('FANG', "Diamondback -3.3% Thursday (RSI 49).", "Higher oil; buybacks", "Oil price drop", (-10,4,12), 'Medium', 'Value'),
 ('OXY', "Occidental: oil-heavy at about 10.5x earnings, 17% off its high (RSI 35).", "Higher oil", "Debt; oil price drop", (-10,4,13), 'Medium', 'Oil leverage'),
 ('XOM', "Exxon RSI 34 after a 9% monthly slide.", "Oversold bounce", "Oil price drop", (-7,3,9), 'Medium', 'Oversold quality'),
 ('MPC', "Marathon Petroleum: refiner at about 6.5x earnings, +8.5% in five days (RSI 33); gains when crude falls.", "Refining margins", "Margin squeeze", (-10,4,13), 'Medium', 'Refiner hedge'),
]
P[('intraday','nrg','US')] = [
 ('FANG', "-3.3% Thursday as oil fell ~3%.", "Oil bounce", "Oil keeps falling", (-3,0.2,3), 'Medium', 'Bounce watch'),
 ('DVN', "-3% Thursday.", "Oil bounce", "Oil keeps falling", (-3,0.2,3), 'Medium', 'Bounce watch'),
 ('EOG', "-2.4% Thursday.", "Oil bounce", "Oil keeps falling", (-2.5,0.2,2.5), 'Medium', 'Bounce watch'),
 ('LNG', "-0.8% Thursday, near its high.", "Gulf disruption", "Gas price swings", (-2.5,0.1,2.5), 'Medium', 'Range'),
 ('CVX', "-1.5% Thursday.", "Oil bounce", "Small range", (-2,0.1,2), 'Medium', 'Range'),
]
P[('swing','nrg','SGX')] = [
 ('5E2.SI', "Seatrium +4% from RSI near 10.", "Oversold bounce; orders", "More selling", (-12,4,14), 'Speculative', 'Oversold bounce'),
 ('RE4.SI', "Geo Energy -3% after Wednesday's 11% jump.", "Firm coal prices", "Gives back the jump", (-20,3,20), 'Speculative', 'Pullback'),
 ('BN4.SI', "Keppel +2.1% (RSI 23).", "Deal details", "Execution", (-7,3,10), 'Medium', 'Oversold rebound'),
 ('5LY.SI', "Marco Polo Marine +1%, +8.6% in five days.", "Results detail", "More selling", (-15,2,15), 'Speculative', 'Post-warning'),
 ('5WH.SI', "Rex International: no setup.", "None", "Further losses", (-12,-2,8), 'Speculative', 'Avoid'),
]
P[('intraday','nrg','SGX')] = [
 ('5E2.SI', "Rose 4% from RSI near 10.", "Next session: bounce extends", "More selling", (-4,0.3,4), 'Speculative', 'Bounce'),
 ('BN4.SI', "Rose 2.1%.", "Next session", "Trend down", (-2,0.3,2.5), 'Medium', 'Bounce'),
 ('RE4.SI', "Fell 3%; oil fell ~3% overnight.", "Next session", "More selling", (-6,0,6), 'Speculative', 'Pullback'),
 ('5LY.SI', "Rose 1%.", "Next session", "Thin trading", (-5,0,5), 'Speculative', 'Range'),
 ('5WH.SI', "Penny stock in a downtrend; avoid.", "None", "Further losses", (-5,-1,4), 'Speculative', 'Avoid'),
]

IPO_LIST = [
 # sym, name, ipo_date, ipo_price, sector, status
 ('ANT','Anthropic (Nasdaq: ANT; priced $83, record ~$81B raised; +8.3% Thursday to $121.04, its highest since listing; 303M more insider shares unlock Dec 15)','2026-11-19',83.00,'ai','Listed'),
 ('ABGC','American Barrick Gold (Barrick gold carve-out; eligible to launch; no terms yet per Renaissance)','2026-12-01',None,'nrg','Filed'),
 ('CORE','Core Specialty (specialty P&C insurer; eligible to launch, not yet scheduled)','2026-12-01',None,'fin','Filed'),
 ('KACQ.U','Kartoon Studios Acquisition (SPAC; NYSE; 20M units at $10, $200M; on Renaissance calendar for week of Nov 30)','2026-12-01',10.00,'fin','Expected'),
 ('SBE','SB Energy (AI infrastructure; updated filing, may eye a late-2026 listing per Renaissance)','2026-12-15',None,'pwr','Expected'),
 ('AGKO','Aggreko (power for AI infrastructure; updated filing, may eye a late-2026 listing per Renaissance)','2026-12-15',None,'pwr','Expected'),
 ('TFP','TFP Group (specialty insurance MGA; possible late-2026 listing per Renaissance; no terms yet)','2026-12-15',None,'fin','Expected'),
 ('WELA','Wella (beauty; possible late-2026 listing per Renaissance; no terms yet)','2026-12-15',None,'hc','Expected'),
 ('RZRA','Rezera ($11-13 range; ~$200M; postponed)','2026-11-12',None,'hc','Postponed'),
 ('VVVV','vVardis (dental tech; NYSE; priced below range, -8% on day one)','2026-11-13',18.00,'hc','Listed'),
 ('WWB','Windward Bio (Nasdaq; priced at midpoint, +68% on day one)','2026-11-13',17.00,'hc','Listed'),
 ('AGLT','Agility Robotics (merger listing with Churchill Capital XI)','2026-11-05',None,'ai','Expected'),
 ('LYCA','Lycia Therapeutics','2026-10-23',18.00,'hc','Listed'),
 ('CTY','City Therapeutics','2026-10-16',18.00,'hc','Listed'),
 ('AMRO','Amaero','2026-10-15',4.25,'ai','Listed'),
 ('IAM','Iambic Therapeutics','2026-10-15',16.00,'hc','Listed'),
 ('RTSN','Retension Pharmaceuticals','2026-10-09',12.00,'hc','Listed'),
 ('TRXB','TRex Bio','2026-10-09',14.00,'hc','Listed'),
 ('ACCV','Accelevation Holdings','2026-09-30',18.00,'ai','Listed'),
 ('ADRX','ADARx Pharmaceuticals','2026-09-25',17.00,'hc','Listed'),
 ('ETRA','Electra Therapeutics','2026-09-18',15.00,'hc','Listed'),
 ('OIG','Orion180 Insurance Group','2026-09-18',12.00,'fin','Listed'),
 ('ASBH','American Savings Bank','2026-09-16',16.00,'fin','Listed'),
 ('SPCX','SpaceX (CNBC: in merger talks with Tesla, possibly before Christmas)','2026-06-12',135.00,'ai','Listed'),
 ('KLAR','Klarna','2025-09-10',40.00,'fin','Listed'),
 ('FIG','Figma','2025-07-31',33.00,'ai','Listed'),
 ('CHYM','Chime','2025-06-12',27.00,'fin','Listed'),
 ('CRCL','Circle','2025-06-05',31.00,'fin','Listed'),
 ('CRWV','CoreWeave','2025-03-28',40.00,'ai','Listed'),
]

SERENITY = {'NVDA','SPCX','AXTI','LITE','COHR','NBIS','MU','AVGO','AAOI','AEHR','GLW','SNDK','POET','IREN','TSEM','MRVL','AMD','ARM','INTC','TSM','CRDO','CRWV','ORCL','HOOD'}

# All posts via trackserenity.com (read Dec 4 run; page stamped "Updated Dec 2, 12:10 PM UTC" but lists posts to Dec 2 17:50 UTC). x.com itself can't be read from the cloud.
# Nothing dated Dec 3 or Dec 4 was on the tracker.
X_POSTS = [
 ('2026-12-02T17:50','LITE MRVL', "Via tracker: reads Marvell's comments as hinting hyperscaler capex growth slows to ~15-20% from 2028, which markets may dislike; still bullish on optical supply chains as 800G/1.6T demand grows."),
 ('2026-12-02T14:07','AAOI AXTI HOOD LITE NBIS', "Via tracker: says funds have approached him and he turned down offers to run one; reviews his themes (photonics, memory, neoclouds, bottlenecks), admits Q3 deleveraging and trusting AAOI management hurt, and saves new ideas for 2027."),
 ('2026-12-02T14:17','', "Via tracker (in Chinese): glad Chinese-speaking followers apply his bottleneck framework to their own markets."),
 ('2026-12-02T08:22','', "Via tracker (in Chinese): a short tribute to Warren Buffett."),
 ('2026-12-01T16:43','', "Via tracker: says Swedish investors undervalue Sivers' growth; sees a path to ~$2B yearly revenue from the laser shortage and expects a US listing to help a re-rating."),
 ('2026-12-01T16:25','NBIS', "Via tracker: notes AI stocks from Nebius to smaller names started December well and asks if a Santa rally is coming."),
 ('2026-12-01T14:06','NVDA MU TSM GLW LITE', "Via tracker: Nvidia news roundup (partner deals, orbital computing, up to $500B of US infrastructure with suppliers) and shares Huang's opening statement to Congress."),
 ('2026-12-01T13:42','AEHR', "Via tracker: says Aehr won its first order from photonics maker OpenLight."),
 ('2026-12-01T06:12','ANT', "Via tracker: reposts a Guardian report claiming Anthropic broke a post-quantum encryption standard (unverified); says ~$1T a year of AI capex is cheap given the security stakes."),
 ('2026-12-01T05:18','AMZN', "Via tracker: bullish Sivers update - $1.5-2B of yearly laser capacity, laser orders via WT Microelectronics expected soon, hyperscaler and module-maker talks, and a possible Amazon satellite chip deal."),
 ('2026-12-01T03:36','COHR LITE NVDA', "Via tracker: argues high-power lasers for co-packaged optics are worth far more per unit than pluggable lasers; says Lumentum and Coherent capacity is mostly allocated to that."),
 ('2026-11-30T13:49','', "Via tracker (in Chinese): won't tell followers what to buy; will share new ideas in January and is waiting for his optical and storage holdings to recover."),
 ('2026-11-29T18:40','AXTI', "Via tracker: AXT is his favourite optical name, citing a Bernstein co-packaged-optics note."),
 ('2026-11-29T17:34','IREN CRWV', "Via tracker: defends IREN near $13, citing a $20B+ backlog and a $4B+ revenue-run-rate target."),
]

EVENTS = [
 ('2026-12-02','Macro','S&P +0.2%, Nasdaq -0.2%, Dow +0.8% (Reuters, late session)', "Chips fell (SMH -2.5%); health led. 10-yr yield above 5% for a second day. ADP: +76,000 private jobs in November."),
 ('2026-12-02','AI','Nvidia -3.2%; Astera Labs -8.3%; Credo -3.4%', "Nvidia fell ahead of Huang's Senate testimony. Marvell closed flat after a ~7% premarket drop on Lumentum-deal worries."),
 ('2026-12-02','Health','argenx +16% to a record', "Empasiprubart matched IVIg in the Phase 3 EMPASSION trial in multifocal motor neuropathy. Amgen +3.4% on a Wells Fargo upgrade."),
 ('2026-12-02','Macro','NSA urges faster move to post-quantum encryption', "AI companies flagged 'recent discoveries' affecting some cryptography; CISA/NSA/ONCD said there is no immediate, widespread threat."),
 ('2026-12-02','Finance','Berkshire says Warren Buffett has died at 96', "As reported by AP. Greg Abel already runs the company."),
 ('2026-12-02','SGX','STI -0.5% to ~4,973', "REITs led losses (CICT -4.4%); Geo Energy +11%, Seatrium +1.7%; UMS -3.4%."),
 ('2026-12-03','Macro','S&P +0.06% to 7,405.98, Nasdaq +0.34% to 24,773.02, Dow -0.20% to 51,156.87', "Chip index +3.9%; Salesforce -4.8% on its outlook. Jobless claims 181,000, the lowest in over 57 years (Reuters)."),
 ('2026-12-03','AI','Huang testifies to Senate Banking; Nvidia -0.8%', "He said computers with Nvidia chips were smuggled into China down the supply chain. The committee ordered Nvidia to preserve records back to 2023 and authorised a Lutnick subpoena if he skips Dec 17."),
 ('2026-12-03','AI','Chips rally: SanDisk +12%, AMD +7%, Micron +6%', "Anthropic +8.3% to $121.04, its highest since the IPO. Cybersecurity and quantum stocks +13-20% after the NSA warning; C3 AI -35% after pulling guidance."),
 ('2026-12-03','Finance','Bitcoin hits a two-year low near $51K', "Post-quantum encryption fears; Glassnode says it reached its realized price. Strategy -15.5%, Coinbase -9.9%, Circle -9.5%."),
 ('2026-12-03','Health','Biogen +18.7%; DexCom -16%', "Biogen's litifilimab won a Phase 3 in skin lupus (two systemic-lupus studies missed). DexCom fell on a narrower-than-hoped draft Medicare glucose-monitor rule and a Baird downgrade; Abbott -4.9%."),
 ('2026-12-03','Energy','Oil -3%: WTI $84.36, Brent $92.94 (single source)', "A 3.3M-barrel US crude build outweighed continued Gulf tanker attacks."),
 ('2026-12-03','SGX','STI about +0.9% to ~5,016 (unofficial)', "Chip suppliers led: Frencken +5.5%, AEM +4.6%, UMS +3.5%; Seatrium +4%; Geo Energy -3%."),
 ('2026-12-04','Macro','US November jobs report', "Consensus roughly +80,000-90,000."),
 ('2026-12-04','Finance','Rocket Companies joins the S&P 500', "Replaces Bio-Techne before Friday's open."),
 ('2026-12-06','Macro','NYSE and Nasdaq start near-continuous trading', ""),
 ('2026-12-08','Defence','AeroVironment results (date per Yahoo)', ""),
 ('2026-12-09','Macro','Fed rate decision (Dec 8-9)', "A 25bp hike is largely priced; CME shows >70% odds of another in January. Broadcom reports the same day."),
 ('2026-12-10','AI','Ciena results; TSMC November sales', "Nvidia's records-preservation confirmation due to Senate Banking. BIS head Jeffrey Kessler asked to testify on export controls."),
 ('2026-12-14','AI','Oracle results (date per Yahoo)', ""),
 ('2026-12-15','IPO','Anthropic lock-up: ~303M more insider shares', "Per the prospectus, as reported."),
 ('2026-12-17','AI','Micron FQ1 results (date per Yahoo)', "Senate Banking public hearing with Commerce Secretary Lutnick; subpoena authorised if he does not appear."),
]
