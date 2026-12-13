# Analyst picks for 2026-12-12 SGT, run Mon Dec 14 SGT (snapshot 2026-12-12 11:42 UTC: US prices = Fri Dec 11 close; SGX = Fri Dec 11 close).
# Markets were shut over the weekend, so this is the latest data before Monday's sessions.
# Fields: sym, thesis, catalyst, risk, (low, base, high) % expected move, conviction, setup
# Horizons: long = 12 months, swing = ~4 weeks, intraday = rest of session (US) / next session (SGX), ipo = 6 months.
# Fri Dec 11 US close (First Feed News, Vista Partners, Wall Street Republic, Eurasia Business News):
#   S&P 500 +0.28% to 7,066.17 (week -3.2%); Nasdaq +1.09% to 23,587.96 (week -2.5%); Dow -0.31% to 48,993.88 (week -3.5%);
#   Russell 2000 -0.26%; chip index +4.2% after -4.7% Thursday. VIX ~23.3 (-11%). 10-yr ~4.88%.
#   Oil -6%: WTI $77.20, Brent $84.77, lowest WTI since August. US House narrowly passed a resolution to curb military action against
#   Iran and Israel's parliament approved a new government under Gadi Eisenkot, ending Netanyahu's tenure; more Hormuz tanker traffic.
#   Energy was the worst S&P sector (HAL -8%, XOM -5.3%); airlines jumped (UAL +10.8%). Bitcoin ~-1.4% to ~$46.7K; gold spot ~$3,727.
#   Broadcom +8.7% to $350.80, Micron +6.6% (first LPDDR6 DRAM shipment for cars; results Thu Dec 17), Coherent +7%. Neoclouds kept
#   falling on the Nscale pause: IREN -12%, CoreWeave -7%, Nebius -6.6% (week -17%). Nvidia +1.5% to ~$127.5.
#   Fed: CME FedWatch ~83% odds of another 25bp hike on Jan 27 (WSR); Gov. Cook spoke of two or three more hikes.
#   Anthropic (ANT) $121.64 (+4.7%); SpaceX $144.76 (+4.0%) (Vista).
# SGX Fri Dec 11: STI -2.57% to 4,783.02 (The Library; Asia Daily prints -2.69% to 4,777.29). Banks led the fall on Fed-hike and margin
#   worries: DBS -4.2%, OCBC -4.8%, UOB -4.0%, SGX -4.8%. Sembcorp +2.1% on a JPMorgan upgrade to Overweight (target S$6.70).
#   AEM -7.4%, UMS -5.4%, ComfortDelGro -5.7% (no driver found), Parkway Life REIT +2.3%.
P = {}

# ---------- AI & chips ----------
P[('long','ai','US')] = [
 ('AVGO', "Broadcom +8.7% Friday to $351 (+11% on the week) after its beat: revenue +97%, Q1 guide ~$38.7B with AI chips $26B. About 18x forward earnings, 27% off its high.",
  "Custom-chip ramps (OpenAI, Anthropic, Meta); Q1 results (Mar)", "AI funding stress at customers (Nscale pause); thinner margins", (-25,15,45), 'High', 'Leader, results confirmed'),
 ('TSM', "Makes almost every leading AI chip, whoever designs it. Revenue +51% at about 14x forward earnings; 32% off its high.",
  "Q4 results Jan 14", "Taiwan geopolitics; AI spending doubts", (-24,14,36), 'High', 'Core holding'),
 ('MU', "Memory is still the tightest part of AI servers: revenue +379% at about 3.7x forward earnings. +6.6% Friday; 38% off its high; large buyback now usable.",
  "FQ1 results Thu Dec 17 (consensus EPS ~$38); buybacks", "Memory pricing turns; AI funding scare", (-45,14,55), 'Medium', 'Cycle leader, more risk'),
 ('ASML', "Only maker of the most advanced chip-printing machines; about 20x forward earnings, 34% off its high, 57% analyst upside. +5.3% Friday.",
  "Q4 orders Jan 27", "Machine delays; China export rules", (-22,12,34), 'Medium', 'Quality'),
 ('NVDA', "About 8x forward earnings with revenue +103%, but trust is broken: its 10-Q lists losing Huang as a risk and discloses SEC and DOJ probes. 47% off its high.",
  "Probe outcomes; Q4 results (Feb)", "Restatement, fines or leadership change; Senate hearing Dec 17", (-48,6,48), 'Speculative', 'Cheap, broken trust'),
]
P[('long','ai','SGX')] = [
 ('V03.SI', "Venture: net cash, about 14x earnings, low swings; analysts see 40% upside. -2.4% Friday in the STI sell-off (RSI 36).",
  "Analyst upgrades", "Slow revenue growth (+7%)", (-12,11,25), 'High', 'Steady value'),
 ('5DD.SI', "Micro-Mechanics: revenue +45%, about 19x earnings, 42% off its high; -4.7% Friday.",
  "Q1 FY27 results", "Small and thinly traded", (-24,12,36), 'Medium', 'Growth at a discount'),
 ('558.SI', "UMS makes precision parts for chip-equipment makers: revenue +61%, about 15.5x earnings, 47% off its high after -5.4% Friday.",
  "Chip-equipment spending outlook", "Follows US equipment makers", (-32,11,44), 'Medium', 'Equipment supplier'),
 ('E28.SI', "Frencken builds modules for chip and medical equipment; about 13x earnings, 56% off its high; -4.4% Friday.",
  "Equipment recovery", "Flat revenue", (-26,10,36), 'Medium', 'Recovery'),
 ('AWX.SI', "AEM -7.4% Friday to S$4.47 (-24% in five days) after the Jefferies cut to Hold over Advantest competition. Revenue doubled in Q3; about 12x earnings.",
  "Court filings; FY results (Feb)", "Cohu lawsuit; share loss to Advantest", (-45,6,50), 'Speculative', 'Downgraded, legal overhang'),
]
P[('swing','ai','US')] = [
 ('AVGO', "+10.6% on the week after its beat while the Nasdaq fell 2.5%; RSI 66.",
  "Post-results target raises", "AI funding headlines", (-12,5,16), 'Medium', 'Post-results strength'),
 ('MU', "Results Thu Dec 17 fall inside the window; +6.6% Friday (RSI 62).",
  "FQ1 results Dec 17; buybacks", "Sell-the-news; AI funding scare", (-22,4,24), 'Medium', 'Into results'),
 ('COHR', "Coherent +7% Friday, +9% in a month (RSI 67); laser shortage supports pricing.",
  "Optical orders; laser pricing", "AI hardware selling", (-16,4,16), 'Medium', 'Relative strength'),
 ('ANET', "Arista 13% off its high (RSI 63); network gear gains from custom AI clusters.",
  "Data-centre network orders", "AI hardware selling", (-14,4,14), 'Medium', 'Relative strength'),
 ('PLTR', "Palantir 14% off its high (RSI 75); software held up better than hardware.",
  "Government contracts", "Valuation (about 70x forward)", (-16,2,13), 'Medium', 'Relative strength'),
]
P[('swing','ai','SGX')] = [
 ('V03.SI', "Venture -2.4% Friday (RSI 36); least tied to AI hardware.", "Rebound", "Small range", (-5,2.5,7), 'High', 'Defensive'),
 ('5DD.SI', "Micro-Mechanics -4.7% Friday (RSI 52).", "Results", "Thin trading", (-8,3,10), 'Medium', 'Range'),
 ('558.SI', "UMS -5.4% Friday (RSI 49); US chip stocks bounced 4% the same night.", "Catch-up with US chips", "More STI selling", (-10,3,12), 'Medium', 'Pullback'),
 ('E28.SI', "Frencken -4.4% (RSI 48).", "Rebound", "Flat revenue", (-9,2.5,10), 'Medium', 'Base building'),
 ('MZH.SI', "Nanofilm -3.6% (RSI 58); 59% off its high with 94% analyst upside.", "Rebound", "Slow growth", (-12,3,12), 'Speculative', 'Base building'),
]
P[('intraday','ai','US')] = [
 ('AVGO', "+8.7% Friday on its beat; watch Monday follow-through.", "Relative strength", "Profit-taking", (-5,0.3,5), 'Medium', 'Post-results'),
 ('MU', "+6.6% Friday; results Thursday.", "Run-up into results", "AI funding headlines", (-6,0.3,6), 'Medium', 'Momentum'),
 ('ORCL', "Oracle reports FQ2 after Monday's close (consensus EPS ~$1.89, revenue ~$21.3B); about 9x forward, 61% off its high.", "Positioning before results", "Debt worries; big move after hours", (-5,0,5), 'Speculative', 'Event risk'),
 ('CIEN', "+4% Friday on 3.3x normal volume after the post-results drop.", "Rebound continues", "Fade", (-6,0.3,6), 'Speculative', 'Rebound'),
 ('NVDA', "+1.5% Friday after Thursday's ~-5%.", "Chip rebound", "More probe headlines", (-6,0,5), 'Speculative', 'Event risk'),
]
P[('intraday','ai','SGX')] = [
 ('558.SI', "-5.4% Friday while US chips rose 4% overnight.", "Next session: catch-up bounce", "STI selling continues", (-3,0.8,4.5), 'Medium', 'Bounce watch'),
 ('V03.SI', "-2.4% Friday.", "Next session", "Bank-led selling", (-2,0.3,2.5), 'Medium', 'Defensive'),
 ('5DD.SI', "-4.7% Friday.", "Next session", "Thin trading", (-3,0.3,3.5), 'Medium', 'Range'),
 ('E28.SI', "-4.4% Friday.", "Next session", "Thin trading", (-3.5,0.3,3.5), 'Speculative', 'Range'),
 ('AWX.SI', "-7.4% Friday, -24% in five days (RSI 35).", "Next session: washout bounce", "More downgrades", (-7,0,7), 'Speculative', 'Washout watch'),
]

# ---------- Health ----------
P[('long','hc','US')] = [
 ('LLY', "Obesity-drug leader: revenue +39%, 5% off its high; health care is a natural hiding place when rates rise. Little analyst upside left, so the base case is modest.",
  "Orforglipron launch; Q4 results (Feb)", "Drug-price policy", (-16,8,25), 'High', 'Defensive growth'),
 ('MDGL', "Madrigal's liver drug Rezdiffra is growing fast (revenue +50%); 22% off its high with 47% analyst upside (RSI 79).",
  "Script data; EU rollout", "Competition from GLP-1 drugs", (-22,15,45), 'Medium', 'Growth'),
 ('VRTX', "Vertex: steady growth (+12%), 8% off its high, low swings.",
  "Pain-drug launch; kidney data", "Valuation (26x)", (-14,8,22), 'Medium', 'Steady growth'),
 ('MRK', "Merck: about 15.5x forward earnings, 11% off its high, 16% analyst upside.",
  "Keytruda subcutaneous rollout", "Keytruda patent cliff (2028)", (-14,6,18), 'Medium', 'Value'),
 ('ARGX', "argenx near a record after the EMPASSION Phase 3 win; revenue +52%. Analyst targets have not caught up.",
  "Target upgrades; filings for the new drug", "Overbought (RSI 79)", (-20,6,25), 'Medium', 'Growth leader'),
]
P[('long','hc','SGX')] = [
 ('Q0F.SI', "IHH runs hospitals across Asia; analysts see 38% upside at about 26x earnings. Sliding without a bounce (RSI near 0).", "Q4 results (Feb)", "Currency swings", (-12,10,24), 'Medium', 'Regional leader'),
 ('H02.SI', "Haw Par (Tiger Balm) trades near 10x earnings with a large cash and investment pile; 33% off its high.", "Results (Feb)", "Revenue down 8%", (-12,7,17), 'Medium', 'Value'),
 ('C2PU.SI', "Parkway Life REIT: hospital leases, 7% off its high; +2.9% Friday while the STI fell 2.6%.", "Dividend; rent reviews", "Rates rise further", (-10,6,15), 'Medium', 'Defensive income'),
 ('AP4.SI', "Riverstone: about 13.5x earnings with 28% analyst upside; new CEO since Dec 1.", "New CEO's plans", "Glove price competition", (-15,8,22), 'Medium', 'Value'),
 ('BSL.SI', "Raffles Medical: Singapore hospital group, 24% off its high, 30% analyst upside; flat Friday.", "Results (Feb)", "Shrinking revenue (-7%)", (-10,7,17), 'Medium', 'Recovery'),
]
P[('swing','hc','US')] = [
 ('LLY', "Defensive leader, 5% off its high (RSI 56).", "Orforglipron news", "Broad selling", (-8,3,10), 'High', 'Defensive'),
 ('REGN', "Regeneron 2% off a record (RSI 77), +8.5% in a month; about 14x forward earnings.", "Pipeline news", "Above the average analyst target", (-9,2.5,9), 'Medium', 'Relative strength'),
 ('ABBV', "AbbVie 3% off its high with low swings (1.4% a day); about 18x forward earnings.", "Defensive rotation", "Drug-price policy", (-7,2.5,8), 'Medium', 'Defensive'),
 ('VRTX', "Vertex 8% off its high (RSI 52), steady.", "Pipeline news", "Valuation", (-7,3,9), 'Medium', 'Steady'),
 ('INSM', "Sanofi agreed to pay $175 cash; the stock is $170.16, a 2.8% gap. Close expected H1 2027.", "Deal approvals", "Deal breaks (falls back toward ~$120)", (-30,1.5,5), 'Medium', 'Merger arbitrage'),
]
P[('intraday','hc','US')] = [
 ('LLY', "Steady (+0.3% Friday).", "Defensive bid", "Small range", (-2.5,0.2,2.5), 'High', 'Defensive'),
 ('ABBV', "Low swings, near its high.", "Defensive bid", "Small range", (-2,0.1,2), 'Medium', 'Defensive'),
 ('MRK', "Low swings (1.8% a day).", "Defensive bid", "Small range", (-2,0.1,2), 'Medium', 'Defensive'),
 ('INSM', "Trades ~2.8% under the $175 cash offer.", "Spread narrows", "Deal risk", (-1,0.1,1), 'High', 'Merger arbitrage'),
 ('VKTX', "Viking -5.6% Friday after a +34% month (RSI 76).", "Dip buying", "More profit-taking", (-6,0,6), 'Speculative', 'Momentum pullback'),
]
P[('swing','hc','SGX')] = [
 ('C2PU.SI', "Parkway Life REIT +2.9% Friday on 1.9x volume (RSI 54).", "Defensive bid", "Rates", (-4,2,6), 'Medium', 'Defensive'),
 ('H02.SI', "Haw Par -1.3% Friday (RSI 56); cash-rich.", "Support", "Low growth", (-5,2,6), 'Medium', 'Value'),
 ('BSL.SI', "Raffles Medical flat (RSI 44).", "Support", "Low volume", (-5,2,6), 'Medium', 'Range'),
 ('Q0F.SI', "IHH deeply oversold after a steady slide.", "Results", "Ringgit swings", (-6,3,9), 'Medium', 'Oversold'),
 ('AP4.SI', "Riverstone -1.4% (RSI 32).", "New CEO's plans", "Glove prices", (-8,3,10), 'Medium', 'Oversold'),
]
P[('intraday','hc','SGX')] = [
 ('C2PU.SI', "+2.9% Friday as a defensive.", "Next session", "Profit-taking", (-1.5,0,1.5), 'Medium', 'Defensive'),
 ('Q0F.SI', "-0.9%; deeply oversold.", "Next session: bounce", "More selling", (-2,0.2,2), 'Medium', 'Bounce watch'),
 ('H02.SI', "-1.3%.", "Next session", "Small range", (-1.5,0,1.5), 'Medium', 'Range'),
 ('BSL.SI', "Flat.", "Next session", "Small range", (-1.5,0,1.5), 'Medium', 'Range'),
 ('AP4.SI', "-1.4%.", "Next session", "Small range", (-2.5,0,2.5), 'Medium', 'Range'),
]

# ---------- Finance ----------
P[('long','fin','US')] = [
 ('JPM', "Best-run US bank at about 12x forward earnings, 17% off its high (RSI 41). Higher-for-longer rates support interest income; banks near a bear market is the entry case.", "Q4 results Jan 14", "Weak jobs data turns into credit losses", (-16,8,22), 'High', 'Core holding'),
 ('V', "Visa: steady growth (+13%), 2% off its high. No crypto or AI exposure.", "Holiday spending", "Card-fee regulation", (-12,6,18), 'High', 'Defensive growth'),
 ('GS', "About 11x forward earnings, 31% off its high; leads the big tech IPOs and deals.",
  "Deal fees; Q4 results Jan 19", "Market swings hit deals; IPO window narrowing", (-24,9,28), 'Medium', 'Cyclical value'),
 ('NU', "Nubank: revenue +34% at about 12x forward earnings, 33% off its high; +3.3% Friday.", "Q4 results (Feb)", "Brazil credit; strong dollar", (-30,13,45), 'Medium', 'Growth at a discount'),
 ('SE', "Sea: revenue +43%; $1B buyback. +5.5% Friday; about 15.5x forward earnings, 49% off its high, 75% analyst upside.",
  "Q4 results (Mar)", "Credit costs at Monee; competition", (-30,15,50), 'Medium', 'Oversold growth'),
]
P[('long','fin','SGX')] = [
 ('D05.SI', "DBS -4.2% Friday to S$62.19, 21% off its high (RSI 22); 81-cent quarterly dividend. Selling was about rates and margins, not credit.",
  "Q4 results (Feb)", "Stronger SGD; slower loan growth; deposit costs", (-10,9,18), 'High', 'Income leader on sale'),
 ('O39.SI', "OCBC -4.8% Friday (RSI 26); the only local bank to beat in Q3 and it raised loan-growth guidance.",
  "Q4 results (Feb)", "Margin squeeze", (-10,8,16), 'Medium', 'Income'),
 ('U11.SI', "UOB -4% Friday after cutting margin guidance below 1.75%; 25% off its high.", "Fee recovery", "More credit provisions", (-12,7,17), 'Medium', 'Oversold income'),
 ('S68.SI', "SGX -4.8% Friday, 21% off its high; busy, volatile markets lift its volumes.", "Monthly volume data", "Valuation (24x earnings)", (-12,8,18), 'Medium', 'Volatility winner'),
 ('AIY.SI', "iFAST: fintech platform, revenue +23%, 36% off its high with 61% analyst upside.", "HK pension business", "Market-driven volumes", (-18,13,36), 'Medium', 'Growth'),
]
P[('swing','fin','US')] = [
 ('V', "Visa 2% off its high (RSI 72); no AI or crypto exposure.", "Holiday spending data", "Broad selling", (-7,2.5,7), 'High', 'Steady'),
 ('MA', "Mastercard 2% off its high (RSI 70).", "Holiday spending data", "Broad selling", (-7,2.5,7), 'High', 'Steady'),
 ('JPM', "JPMorgan RSI 41 after -12% in a month.", "Oversold bounce; results Jan 14", "Weak jobs data; risk-off", (-9,2.5,9), 'Medium', 'Oversold quality'),
 ('IBKR', "Interactive Brokers +2.8% in five days; volatile markets lift trading.", "Monthly client metrics", "Market swings", (-11,3,12), 'Medium', 'Volatility winner'),
 ('SCHW', "Schwab: higher rates lift its interest income; RSI 51, low swings.", "Monthly client metrics", "Market swings", (-8,3,9), 'Medium', 'Rate winner'),
]
P[('swing','fin','SGX')] = [
 ('D05.SI', "DBS -4.2% Friday (RSI 22), -7% in five days.", "Oversold bounce; dividend support", "Margin worries", (-5,3.5,8), 'High', 'Oversold income'),
 ('O39.SI', "OCBC -4.8% (RSI 26).", "Oversold bounce", "Margin squeeze", (-5,3,8), 'Medium', 'Oversold rebound'),
 ('U11.SI', "UOB -4% (RSI 30).", "Rebound", "Further downgrades", (-6,3,8), 'Medium', 'Oversold rebound'),
 ('S68.SI', "SGX -4.8% (RSI 61 before the drop).", "Volume data", "Valuation", (-6,3,9), 'Medium', 'Pullback'),
 ('AIY.SI', "iFAST -1.7% (RSI 46).", "Rebound", "Market-driven volumes", (-8,3,12), 'Medium', 'Oversold growth'),
]
P[('intraday','fin','US')] = [
 ('V', "Near a record; defensive.", "Defensive bid", "Small range", (-2,0.1,2), 'High', 'Defensive'),
 ('MA', "Near a record; defensive.", "Defensive bid", "Small range", (-2,0.1,2), 'High', 'Defensive'),
 ('JPM', "Flat Friday; banks near a bear market.", "Oversold bounce", "More selling", (-2.5,0.1,2.5), 'Medium', 'Bounce watch'),
 ('AFRM', "Affirm +7.4% Friday on 2x volume (RSI 76).", "Momentum", "Fade", (-6,0,6), 'Speculative', 'Momentum'),
 ('COIN', "-3% Friday with bitcoin near $46.7K.", "Crypto bounce", "Bitcoin keeps falling", (-7,-0.5,6), 'Speculative', 'Reversal risk'),
]
P[('intraday','fin','SGX')] = [
 ('D05.SI', "-4.2% Friday (RSI 22).", "Next session: bounce", "Selling continues", (-2,0.5,2.5), 'High', 'Bounce watch'),
 ('O39.SI', "-4.8% Friday (RSI 26).", "Next session: bounce", "Selling continues", (-2,0.5,2.5), 'Medium', 'Bounce watch'),
 ('U11.SI', "-4% Friday.", "Next session: bounce", "Margin worries", (-2,0.4,2.5), 'Medium', 'Bounce watch'),
 ('S68.SI', "-4.8% Friday.", "Next session", "Profit-taking continues", (-2.5,0.3,2.5), 'Medium', 'Range'),
 ('AIY.SI', "-1.7%.", "Next session", "Risk-off", (-3,0,3), 'Medium', 'Range'),
]

# IPO tab (6-month view), all markets
P[('ipo','all','US')] = [
 ('SPCX', "SpaceX $144.86 Friday (+4%), about 7% above its $135 IPO price, 32% under its high; Tesla merger talks ended.",
  "Starship progress; orbital data-centre plans; lock-up expiries", "Valuation; heavy capex; AI funding scare", (-35,10,45), 'Medium', 'Mega-cap IPO'),
 ('CHYM', "Chime (IPO $27) about 25% above its IPO price, 8% off its high (RSI 66).",
  "Member growth", "Fintech credit cycle; weak jobs data", (-20,7,25), 'Medium', 'Post-IPO uptrend'),
 ('OIG', "Orion180 Insurance (IPO $12) at $9.91 (+3.9% Friday): revenue +58%, about 13x forward earnings, 54% analyst upside; little AI or crypto exposure.",
  "Q4 results; storm season off", "Catastrophe losses; small float", (-25,12,38), 'Medium', 'Below IPO price'),
 ('ASBH', "American Savings Bank (IPO $16) up about 18% since listing with low swings for a new stock (RSI 40).",
  "Q4 results", "Bank-sector selling", (-14,5,15), 'Medium', 'Steady post-IPO'),
 ('LYCA', "Lycia Therapeutics (IPO $18) at a record $43.24 (+6% Friday on ~10x volume); +38% in a month.",
  "Pipeline updates", "Extended (RSI 72)", (-38,4,40), 'Speculative', 'Post-IPO momentum'),
]

# ---------- Power & grid (data-center power) ----------
P[('long','pwr','US')] = [
 ('GEV', "GE Vernova: gas turbines and grid gear sold out for years, revenue +27%. 42% off its high with 64% analyst upside; hit by the Nscale data-centre pause.", "Q4 results Jan 27", "AI-funding doubts; valuation (26x)", (-28,13,40), 'High', 'Quality at a discount'),
 ('CEG', "Constellation beat Q3 and raised 2026 guidance; 40% off its high at about 17x forward earnings. Nuclear power is sold on long contracts.", "New long-term power deals", "Data-centre politics; PJM rules", (-22,12,32), 'High', 'Beat and raise'),
 ('PWR', "Quanta builds the grid: revenue +57%; 24% off its high. Grid work is less tied to any one AI customer.", "Utility capex plans", "Valuation (27x)", (-25,10,32), 'Medium', 'Grid builder'),
 ('ETN', "Eaton: electrical gear for data centres and utilities, 30% off its high at about 19.5x forward earnings.", "Q4 results Feb 2", "Data-centre orders slowing", (-22,11,30), 'Medium', 'Quality at a discount'),
 ('VST', "Vistra about 13x forward earnings with 57% analyst upside; -4.7% Friday. Sells power, not data-centre buildings.", "Power deals", "Power prices", (-25,12,36), 'Medium', 'Value'),
]
P[('long','pwr','SGX')] = [
 ('U96.SI', "Sembcorp +2.1% Friday to S$5.84 after a JPMorgan upgrade to Overweight (target S$6.70, on Singapore power demand); about 9.5x earnings.", "New contracts", "Power prices", (-12,10,22), 'High', 'Upgraded value'),
 ('BN4.SI', "Keppel: power, data centres and asset management, about 14x earnings with 44% analyst upside.", "M1 deal terms; asset sales", "Execution", (-14,10,25), 'Medium', 'Value'),
 ('DCRU.SI', "Digital Core REIT: US data-centre REIT, about 9x earnings with 63% analyst upside.", "Leasing news", "US data-centre funding scare; Fed hikes", (-18,9,26), 'Medium', 'Deep value'),
 ('AJBU.SI', "Keppel DC REIT: data-centre rents, 16% off its high; +1.5% Friday on a down day.", "Dividend", "Rates", (-10,7,17), 'Medium', 'Income'),
 ('544.SI', "CSE Global: electrification and data-centre work, about 9.5x earnings, 57% off its high.", "New orders", "Small and volatile", (-30,12,45), 'Speculative', 'Recovery'),
]
P[('swing','pwr','US')] = [
 ('NRG', "NRG about 10x forward earnings (RSI 60); 60% analyst upside.", "Power deals", "Power prices", (-13,4,15), 'Medium', 'Trend'),
 ('PWR', "Quanta 2% down in a month while the AI-power group fell harder (RSI 56).", "Utility orders", "Valuation", (-11,3,12), 'Medium', 'Relative strength'),
 ('TLN', "Talen +26% in three months (RSI 58); about 11x forward earnings.", "Capacity deals", "Data-centre politics", (-14,3,15), 'Medium', 'Pullback'),
 ('NEE', "NextEra: lowest swings in the group (1.2% a day); RSI 36 after -2.9% Friday.", "Defensive rotation", "Rates stay high", (-6,2,7), 'Medium', 'Oversold defensive'),
 ('CEG', "Constellation RSI 44 after -9% in five days.", "Power deals", "Data-centre politics", (-12,3,13), 'Medium', 'Oversold'),
]
P[('swing','pwr','SGX')] = [
 ('U96.SI', "Sembcorp +2.1% Friday on 3x volume after the JPMorgan upgrade (RSI 65).", "Target S$6.70", "Profit-taking", (-5,3.5,9), 'High', 'Upgrade momentum'),
 ('AJBU.SI', "Keppel DC REIT +1.5% Friday (RSI 31).", "Oversold bounce", "Rates", (-5,2,6), 'Medium', 'Oversold'),
 ('BN4.SI', "Keppel -1.2% (RSI 33).", "Deal details; asset sales", "Execution", (-7,3,10), 'Medium', 'Oversold rebound'),
 ('DCRU.SI', "Digital Core REIT +1.2% (RSI 44).", "Support", "US data-centre worries", (-9,2,8), 'Medium', 'Range'),
 ('544.SI', "CSE Global -1.3% Friday (RSI 61).", "New orders", "Volatile", (-15,3,16), 'Speculative', 'Base building'),
]
P[('intraday','pwr','US')] = [
 ('NEE', "Regulated utility; low swings.", "Defensive bid", "Rates", (-1.5,0.2,1.5), 'Medium', 'Defensive'),
 ('GEV', "-12.7% in five days on the Nscale pause.", "Bounce", "More AI-power selling", (-5,0.3,5), 'Medium', 'Bounce watch'),
 ('CEG', "-3.1% Friday on 2x volume.", "Bounce", "AI power selling", (-4,0,4), 'Medium', 'Range'),
 ('VST', "-4.7% Friday on 1.5x volume.", "Bounce", "AI power selling", (-4,0,4), 'Medium', 'Range'),
 ('BE', "Bloom Energy -18% in five days; 9% daily swings.", "Bounce", "More AI-power selling", (-10,0,10), 'Speculative', 'Washout watch'),
]
P[('intraday','pwr','SGX')] = [
 ('U96.SI', "+2.1% on the upgrade.", "Next session: follow-through", "Profit-taking", (-1.5,0.4,2), 'Medium', 'Momentum'),
 ('AJBU.SI', "+1.5%.", "Next session", "Rate worries for REITs", (-1.2,0.1,1.2), 'Medium', 'Range'),
 ('DCRU.SI', "+1.2%.", "Next session", "US data-centre selling", (-2.5,0,2), 'Medium', 'Range'),
 ('BN4.SI', "-1.2%.", "Next session", "Trend down", (-2,0,2), 'Medium', 'Range'),
 ('544.SI', "-1.3%.", "Next session", "Volatile", (-4,0,4), 'Speculative', 'Range'),
]

# ---------- Defence & industrials ----------
P[('long','def','US')] = [
 ('GE', "GE Aerospace: jet-engine services boom, revenue +16%, 9% off its high; +3.4% Friday. Cheaper jet fuel helps airline customers.", "Q4 results Jan 21", "Valuation (37x)", (-16,10,26), 'High', 'Quality'),
 ('RTX', "RTX: missiles and engines, revenue +11%, steady; 11% analyst upside.", "Q4 results Jan 26", "Engine issues; Mideast easing", (-12,9,23), 'High', 'Core defence'),
 ('HWM', "Howmet: jet-engine parts, revenue +29%, +5.5% Friday; 20% off its high with 26% analyst upside.", "Aerospace build rates", "Valuation (35x)", (-20,12,32), 'Medium', 'Growth at a discount'),
 ('LHX', "L3Harris: space and missile sensors, 30% off its high, 24% analyst upside.", "Golden Dome contracts", "Budget fights", (-15,12,30), 'Medium', 'Value'),
 ('AVAV', "AeroVironment +30% in five days after a beat and raise: backlog $2.0B (+80%). Still 65% off its high.", "Drone and counter-drone orders", "Volatile; growth must catch up", (-32,12,45), 'Speculative', 'Turnaround confirmed'),
]
P[('long','def','SGX')] = [
 ('S63.SI', "ST Engineering: record S$37.7B order book and nine-month revenue +10%; 22% off its high with 29% analyst upside.", "Contract wins; FY results (Feb)", "Valuation (23x)", (-12,12,26), 'High', 'Quality on a dip'),
 ('BS6.SI', "Yangzijiang Shipbuilding: about 7.4x earnings, revenue +36%; 16% off its high.", "New ship orders", "US port fees on Chinese ships; tariffs", (-18,13,32), 'Medium', 'Value'),
 ('S59.SI', "SIA Engineering: aircraft maintenance, 26% off its high, 36% analyst upside; SIA rose again Friday on cheaper fuel.", "Air travel", "Revenue falling (-11%)", (-10,10,24), 'Medium', 'Recovery'),
 ('C52.SI', "ComfortDelGro -4.9% Friday on 3.5x volume (no driver found); about 13x earnings.", "Overseas contracts", "Slow growth; unexplained selling", (-10,7,16), 'Medium', 'Steady'),
 ('H22.SI', "Hong Leong Asia: engines and building materials at about 7x earnings, 57% off its high.", "Results (Feb)", "China demand; no floor yet", (-28,14,50), 'Speculative', 'Deep value'),
]
P[('swing','def','US')] = [
 ('GD', "General Dynamics 6% off its high (RSI 78); subs and Gulfstream jets.", "Defence budget; jet deliveries", "Overbought", (-6,2.5,8), 'Medium', 'Trend'),
 ('RTX', "RTX RSI 83, low swings (1.2% a day).", "Air-defence orders", "Overbought", (-6,2,7), 'Medium', 'Steady'),
 ('LMT', "Lockheed RSI 70, low swings.", "Defensive rotation", "F-35 issues", (-6,2.5,8), 'Medium', 'Rotation'),
 ('HWM', "Howmet +5.5% Friday on 1.3x volume (RSI 68).", "Aerospace build rates", "Profit-taking", (-9,3,10), 'Medium', 'Momentum'),
 ('AVAV', "+30% in five days on results (RSI 81); big gaps often consolidate.", "Target upgrades", "Gap fills", (-20,3,20), 'Speculative', 'Post-results'),
]
P[('swing','def','SGX')] = [
 ('S63.SI', "ST Engineering -1.6% Friday (RSI 62).", "Contract wins", "Holder selling", (-6,4,10), 'Medium', 'Pullback'),
 ('BS6.SI', "Yangzijiang +3% in five days (RSI 59).", "Orders", "Trade fees", (-8,4,12), 'Medium', 'Momentum'),
 ('S59.SI', "SIA Engineering +0.7% Friday on 1.9x volume (RSI 45).", "Air travel; cheaper fuel", "Slow growth", (-6,2.5,7), 'Medium', 'Recovery'),
 ('C52.SI', "ComfortDelGro -4.9% Friday (RSI 38).", "Rebound", "Unexplained selling", (-6,2,6), 'Medium', 'Oversold'),
 ('H22.SI', "Hong Leong Asia -1.8% (RSI 31).", "Bounce", "China demand", (-12,3,14), 'Speculative', 'Base building'),
]
P[('intraday','def','US')] = [
 ('LMT', "Near its high; defence is a hiding place.", "Defensive bid", "Small range", (-2,0.1,2), 'Medium', 'Defensive'),
 ('NOC', "Low swings.", "Defensive bid", "Small range", (-2,0.1,2), 'Medium', 'Defensive'),
 ('RTX', "Low swings.", "Defensive bid", "Small range", (-2,0.1,2), 'High', 'Defensive'),
 ('HWM', "+5.5% Friday.", "Follow-through", "Fade", (-3,0.2,3), 'Medium', 'Momentum'),
 ('AVAV', "+30% in five days.", "Upgrades", "Profit-taking", (-9,-0.5,8), 'Speculative', 'Post-results'),
]
P[('intraday','def','SGX')] = [
 ('S63.SI', "-1.6%.", "Next session", "Small range", (-2,0,2), 'Medium', 'Range'),
 ('BS6.SI', "-0.5%.", "Next session", "Trade headlines", (-2.5,0,2.5), 'Medium', 'Range'),
 ('S59.SI', "+0.7% with SIA.", "Next session", "Small range", (-1.5,0.1,1.5), 'Medium', 'Momentum'),
 ('C52.SI', "-4.9% on heavy volume.", "Next session: bounce", "More selling", (-2,0.3,2), 'Medium', 'Bounce watch'),
 ('H22.SI', "-1.8%.", "Next session", "Thin trading", (-3,0,3), 'Speculative', 'Range'),
]

# ---------- Energy (oil and gas) ----------
P[('long','nrg','US')] = [
 ('LNG', "Cheniere: US gas exports on long contracts, so less tied to crude; joins the S&P 500 before the Dec 21 open. 6% off its high after -3.6% Friday.", "S&P 500 inclusion; new export capacity", "Gas price swings", (-15,7,20), 'High', 'Steady'),
 ('XOM', "Exxon: steady cash flow, about 12x earnings, 21% analyst upside after -5.3% Friday as oil fell 6%.", "Buybacks", "Oil keeps falling as Mideast risk eases", (-17,6,20), 'Medium', 'Core energy'),
 ('CVX', "Chevron: revenue +35%, about 12x earnings, 16% off its high after -5.6% Friday.", "Hess integration; buybacks", "Oil keeps falling as Mideast risk eases", (-18,6,22), 'Medium', 'Core energy'),
 ('EOG', "EOG: about 8x earnings, revenue +43%, 15% off its high.", "Buybacks", "Oil price drop", (-20,6,22), 'Medium', 'Value'),
 ('FANG', "Diamondback: low-cost Permian producer at about 8x earnings, 38% analyst upside; -5.8% Friday.", "Buybacks", "Oil price drop", (-24,8,30), 'Speculative', 'Value, oil-sensitive'),
]
P[('long','nrg','SGX')] = [
 ('BN4.SI', "Keppel: energy infrastructure, data centres and asset management at about 14x earnings; 44% analyst upside.", "Asset sales; M1 deal terms", "Execution", (-13,10,22), 'Medium', 'Value'),
 ('5E2.SI', "Seatrium S$1.28 (RSI 27), -31% in a month. About 9x earnings and 77% analyst upside.", "New orders", "Lower oil slows rig orders; contract delays", (-24,7,30), 'Speculative', 'Recovery attempt'),
 ('RE4.SI', "Geo Energy S$0.415 (-4.6% Friday); about 6.6x earnings, 100% analyst upside.", "Firm coal prices", "Indonesian policy risk; volatile", (-35,6,40), 'Speculative', 'Rebound'),
 ('5LY.SI', "Marco Polo Marine S$0.095 after a profit warning; about 10x earnings.", "FY results", "Profit falling; thin trading", (-30,3,30), 'Speculative', 'Broken growth'),
 ('5WH.SI', "Rex International in a long downtrend (-79% from its high); oil's fall adds pressure. No setup.", "None", "Further losses", (-32,-6,20), 'Speculative', 'Avoid'),
]
P[('swing','nrg','US')] = [
 ('LNG', "Cheniere RSI 62; index buying before Dec 21.", "S&P 500 inclusion", "Gas price swings", (-7,3,9), 'Medium', 'Index add'),
 ('PSX', "Phillips 66: refiners gain when crude falls faster than fuel prices (revenue +46%); RSI 47.", "Refining margins", "Demand slowdown", (-9,3,11), 'Medium', 'Refiner'),
 ('XOM', "Exxon RSI 35 after -6% in five days; low swings.", "Oversold bounce", "Oil keeps falling", (-7,2,7), 'Medium', 'Oversold quality'),
 ('CVX', "Chevron RSI 34 after -6.5% in five days.", "Oversold bounce", "Oil keeps falling", (-7,2,7), 'Medium', 'Oversold quality'),
 ('COP', "ConocoPhillips RSI 35; about 11x earnings.", "Oversold bounce", "Oil keeps falling", (-9,2,9), 'Medium', 'Oversold'),
]
P[('intraday','nrg','US')] = [
 ('LNG', "Index buying ahead.", "Index add", "Gas price swings", (-2.5,0.2,2.5), 'Medium', 'Index add'),
 ('XOM', "-5.3% Friday.", "Bounce", "Oil keeps falling", (-2.5,0.1,2.5), 'Medium', 'Bounce watch'),
 ('CVX', "-5.6% Friday.", "Bounce", "Oil keeps falling", (-2.5,0.1,2.5), 'Medium', 'Bounce watch'),
 ('PSX', "Lower crude helps refining margins.", "Refining bid", "Fuel demand", (-2.5,0.1,2.5), 'Medium', 'Range'),
 ('HAL', "-8% Friday on 2x volume (RSI 34).", "Washout bounce", "Oil keeps falling", (-5,0,5), 'Speculative', 'Washout watch'),
]
P[('swing','nrg','SGX')] = [
 ('BN4.SI', "Keppel -1.2% (RSI 33).", "Deal details", "Execution", (-7,3,10), 'Medium', 'Oversold rebound'),
 ('5E2.SI', "Seatrium -1.5% Friday (RSI 27).", "Oversold bounce; orders", "Oil falls further", (-12,4,14), 'Speculative', 'Oversold bounce'),
 ('RE4.SI', "Geo Energy -4.6% Friday, -12% in five days (RSI 40).", "Firm coal prices", "Gives back more", (-20,2,20), 'Speculative', 'Pullback'),
 ('5LY.SI', "Marco Polo Marine -1% (RSI 50).", "Results detail", "More selling", (-15,2,15), 'Speculative', 'Post-warning'),
 ('5WH.SI', "Rex International: penny stock, no setup.", "None", "Further losses", (-12,-2,8), 'Speculative', 'Avoid'),
]
P[('intraday','nrg','SGX')] = [
 ('BN4.SI', "-1.2%.", "Next session", "Trend down", (-2,0,2), 'Medium', 'Range'),
 ('5E2.SI', "-1.5%.", "Next session", "Oil down 6% Friday night", (-4,-0.3,4), 'Speculative', 'Range'),
 ('RE4.SI', "-4.6%.", "Next session", "Volatile", (-6,0,6), 'Speculative', 'Range'),
 ('5LY.SI', "-1%.", "Next session", "Thin trading", (-5,0,5), 'Speculative', 'Range'),
 ('5WH.SI', "Penny stock in a downtrend; oil fell 6%; avoid.", "None", "Further losses", (-5,-1,4), 'Speculative', 'Avoid'),
]

IPO_LIST = [
 # sym, name, ipo_date, ipo_price, sector, status
 ('ANT','Anthropic (Nasdaq: ANT; priced $83; $121.64 on Dec 11, +4.7% per Vista; ~303M more insider shares unlock Dec 15; not in our price feed)','2026-11-19',83.00,'ai','Listed'),
 ('RGNA','RegenLab USA (Nasdaq; 2.5M shares at $6-8; ~$18M; StoneX; on the Renaissance calendar for the week of Dec 14, date not public)','2026-12-14',None,'hc','Expected'),
 ('TRCX','Tracx Logis ($18-22; ~$20M; Roth Capital; not on the Renaissance calendar)','2026-12-07',None,'ai','Expected'),
 ('YHTE','Primagrove ($4-6; ~$30.5M; expected week of Dec 21 per IPOScoop)','2026-12-21',None,'fin','Expected'),
 ('RACV','Research Alliance Corp. V (SPAC; 6.2M shares at $10; Leerink; closed day one at $10.33)','2026-12-02',10.00,'hc','Listed'),
 ('FBLLU','Football Manager SPAC (units at $10; Nasdaq)','2026-12-04',10.00,'fin','Listed'),
 ('SBE','SB Energy (AI infrastructure; on file, could launch any time per Renaissance; no terms)','2026-12-15',None,'pwr','Expected'),
 ('AGKO','Aggreko (power for AI infrastructure; on file, could launch any time per Renaissance; no terms)','2026-12-15',None,'pwr','Expected'),
 ('WELA','Wella (beauty; on file, could launch any time per Renaissance; no terms)','2026-12-15',None,'hc','Expected'),
 ('DODC','DayOne Data Centers (delayed on AI-buildout concerns; reportedly looking to early 2027 per Renaissance)','2027-01-15',None,'ai','Postponed'),
 ('NSCL','Nscale (delayed on AI-buildout concerns; paused its West Virginia build Dec 10)','2027-01-15',None,'ai','Postponed'),
 ('TFP','TFP Group (specialty insurance MGA; possible late-2026 listing per Renaissance; no terms yet)','2026-12-15',None,'fin','Expected'),
 ('ABGC','American Barrick Gold (Barrick gold carve-out; eligible to launch; no terms yet per Renaissance)','2026-12-01',None,'nrg','Filed'),
 ('CORE','Core Specialty (specialty P&C insurer; eligible to launch, not yet scheduled)','2026-12-01',None,'fin','Filed'),
 ('KACQ.U','Kartoon Studios Acquisition (SPAC; NYSE; 20M units at $10; pricing not confirmed)','2026-12-01',10.00,'fin','Expected'),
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
 ('SPCX','SpaceX (Tesla merger talks ended; $144.86 on Dec 11)','2026-06-12',135.00,'ai','Listed'),
 ('KLAR','Klarna','2025-09-10',40.00,'fin','Listed'),
 ('FIG','Figma','2025-07-31',33.00,'ai','Listed'),
 ('CHYM','Chime','2025-06-12',27.00,'fin','Listed'),
 ('CRCL','Circle','2025-06-05',31.00,'fin','Listed'),
 ('CRWV','CoreWeave','2025-03-28',40.00,'ai','Listed'),
]

SERENITY = {'NVDA','SPCX','AXTI','LITE','COHR','NBIS','MU','AVGO','AAOI','AEHR','GLW','SNDK','POET','IREN','TSEM','MRVL','AMD','ARM','INTC','TSM','CRDO','CRWV','ORCL','HOOD'}

# Dec 14 SGT run: x.com blocks fetching (robots). trackserenity.com still shows "Updated Dec 6, 2026, 10:34 PM UTC"; nothing newer
# found in search. Entries are from the tracker (times as shown there, no zone given).
X_POSTS = [
 ('2026-12-06T21:37','COHR LITE', "Via tracker: cites Digitimes forecasts that laser shortages will cap 2027 optical transceiver shipments; thinks high-power lasers stay scarce past 2029."),
 ('2026-12-06T15:24','AXTI', "Via tracker: notes AXT also makes 6- and 8-inch gallium arsenide substrates, which he sees as a second growth path."),
 ('2026-12-06T14:47','AVGO', "Via tracker: says Broadcom's 3.2T NPO built on GaAs lasers is being qualified by Meta and does not depend on scarce InP lasers."),
 ('2026-12-06T13:08','AXTI', "Via tracker: relays a UBS note on AXT - only three core InP substrate suppliers and demand up sharply; expects InP prices to keep rising because new capacity comes too late."),
 ('2026-12-06T09:26','NVDA AXTI COHR LITE', "Via tracker: argues US chip policy should target allied chokepoint suppliers, not only GPUs, and warns blanket bans would hurt US supply chains."),
 ('2026-12-06T08:42','', "Via tracker: says Sivers' co-packaged-optics work is moving into volume laser products; sees little near-term quantum revenue."),
 ('2026-12-06T05:52','NBIS SPCX', "Via tracker: relays Musk comments that rents for large GPU clusters are rising, which he reads as good for GPU cloud providers."),
 ('2026-12-05T21:40','AAOI', "Via tracker: cites channel checks that Google locked up about 20 million units of optical DSP capacity; says AAOI hit the same DSP bottleneck, limiting its 1.6T ramp."),
 ('2026-12-05T07:09','', "Via tracker: notes bitcoin near $45K and the Fear & Greed Index at 2, the lowest he has seen; says crypto treasury companies are hurting."),
 ('2026-12-02T17:50','LITE MRVL', "Via tracker: reads Marvell's comments as hinting hyperscaler capex growth slows to ~15-20% from 2028; still bullish on optical supply chains."),
]

EVENTS = [
 ('2026-12-10','Macro','Dow -1,587 (-3.1%), S&P -2.9%, Nasdaq -3.0%; VIX 26', "Hawkish Fed and AI funding worries. November CPI 3.7% y/y, core 2.9%, in line."),
 ('2026-12-10','AI','Nscale pauses its Anthropic-linked West Virginia data-centre build', "\"Managed ramp-down\" while it finds financing; restart likely Q1 2027. Neoclouds and Caterpillar fell."),
 ('2026-12-10','AI','Nvidia ~-5%: 10-Q lists losing Huang as a risk, discloses SEC and DOJ probes', ""),
 ('2026-12-11','Energy','Oil -6%: WTI $77.20, Brent $84.77, lowest WTI since August', "US House voted to curb military action against Iran; Israel's parliament approved a new government under Gadi Eisenkot, ending Netanyahu's tenure. Energy worst S&P sector (HAL -8%, XOM -5%); airlines +7-11%."),
 ('2026-12-11','Macro','S&P +0.3% to 7,066, Nasdaq +1.1%, Dow -0.3%; week S&P -3.2%', "Chip index +4.2%. VIX ~23. 10-yr ~4.88%. ~83% odds of a January Fed hike (CME FedWatch via WSR)."),
 ('2026-12-11','AI','Broadcom +8.7%, Micron +6.6%, Coherent +7%; IREN -12%, CoreWeave -7%, Nebius -6.6%', "Chips rebounded; GPU-cloud names kept falling on the Nscale pause."),
 ('2026-12-11','SGX','STI -2.57% to 4,783 as banks slide 4-5%', "DBS -4.2%, OCBC -4.8%, UOB -4.0%, SGX -4.8% on Fed-hike and margin worries. Sembcorp +2.1% on a JPMorgan upgrade (target S$6.70); AEM -7.4%."),
 ('2026-12-14','AI','Oracle FQ2 results after the close', "Consensus EPS ~$1.89, revenue ~$21.3B (FMP). Call 4pm Central."),
 ('2026-12-14','IPO','RegenLab USA (RGNA) on this week\'s IPO calendar', "$6-8, ~$18M; the only scheduled US IPO per Renaissance."),
 ('2026-12-15','IPO','Anthropic lock-up: ~303M more insider shares', "About 21% of the float, per Vista Partners."),
 ('2026-12-15','Macro','US producer prices (PPI)', "8:30am ET."),
 ('2026-12-16','Macro','US retail sales and flash PMIs; Lennar, FedEx, Jabil results', "Data 8:30am ET."),
 ('2026-12-17','AI','Micron FQ1 results after the close; Senate hearing with Nvidia in focus', "Consensus EPS ~$38.29 on revenue ~$61.9B (WSR). Also ECB decision; Bank of England expected to hike."),
 ('2026-12-18','Macro','December options expiry (third Friday); Darden, Carnival results', ""),
 ('2026-12-21','Energy','Cheniere joins the S&P 500 before the open', "Roivant also joins."),
 ('2027-01-27','Macro','Fed meeting', "Futures price ~83% odds of another 25bp hike."),
]
