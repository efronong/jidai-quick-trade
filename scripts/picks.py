# Analyst picks for 2026-12-10 SGT, rerun Dec 11 SGT (snapshot 2026-12-10 10:09 UTC: US prices = Wed Dec 9 close; SGX = Thu Dec 10 close).
# The live price job has not run since 10:09 UTC, so Thursday's US session is NOT in the snapshot. Ranges below are measured from the
# snapshot price (Dec 9 US close) and already allow for Thursday's reported drop where it matters.
# Fields: sym, thesis, catalyst, risk, (low, base, high) % expected move, conviction, setup
# Horizons: long = 12 months, swing = ~4 weeks, intraday = rest of session (US) / next session (SGX), ipo = 6 months.
# Thu Dec 10 US close (Vista Partners, post-close): S&P 500 -2.91% to 7,046.57; Nasdaq -3.03% to 23,334.34; Dow -3.13% (-1,586.58) to 49,148.59;
#   Russell 2000 -2.99%; VIX 26.23 (+26.5%); 10-yr 4.93%. Bitcoin -5.3% to ~$47.4K; gold -2.3% to ~$3,713; crude (Jan) $81.40.
#   November CPI 3.7% y/y (-0.1% m/m), core 2.9% y/y (+0.2% m/m), in line. Futures price ~80% odds of another Fed hike in January (Vista).
#   AI funding scare: Nscale began a "managed ramp-down" at its West Virginia Monarch campus (Anthropic's up-to-$45B chip commitment) while it
#   looks for financing; restart likely Q1 2027 (TechCrunch, Parameter). Nebius, CoreWeave, IREN, Caterpillar fell (CAT ~-6-7% midday).
#   Nvidia ~-5% intraday after its delayed 10-Q listed loss of Huang as a risk and disclosed SEC and DOJ probes; Huang testified to the House
#   Intelligence Committee behind closed doors. Ciena: revenue $1.80B (+33%) beat, adj. EPS $1.89 missed ($2.08-2.09 est.) on a $128M
#   inventory charge; FY27 guide $8.6B above estimates, $5B buyback; stock ~-11-12% (Benzinga). Broadcom rose after its beat (no % found).
#   Anthropic (ANT) $116.20 (-1.9%); SpaceX $139.22 (+0.9%). Costco reported after the close (no results found yet).
# SGX Thu: STI flat at 4,906.41 (The Library Estate; Business Upturn printed 4,911.83 just before the close). Banks flat; SIA +6.5%.
P = {}

# ---------- AI & chips ----------
P[('long','ai','US')] = [
 ('AVGO', "Broadcom beat and guided to ~$38.7B next quarter with AI chips at $26B. About 16x forward earnings, 34% off its high. Rose Thursday while the Nasdaq fell 3%.",
  "Custom-chip ramps (OpenAI, Anthropic); Q1 results (Mar)", "AI funding stress at customers (Nscale pause); thinner margins", (-26,16,46), 'High', 'Leader, results confirmed'),
 ('TSM', "Makes almost every leading AI chip, whoever designs it. Revenue +51% at about 15x forward earnings; 30% off its high.",
  "November sales; Q4 results Jan 14", "Taiwan geopolitics; AI spending doubts", (-24,14,36), 'High', 'Core holding'),
 ('MU', "Memory is still the tightest part of AI servers: revenue +379% at about 3.6x forward earnings. A >$35B buyback became usable Dec 9; 39% off its high.",
  "FQ1 results Dec 17; buybacks", "Memory pricing turns; AI funding scare", (-45,14,55), 'Medium', 'Cycle leader, more risk'),
 ('ASML', "Only maker of the most advanced chip-printing machines; about 20x forward earnings, 34% off its high, 59% analyst upside.",
  "Q4 orders Jan 27", "Machine delays; China export rules", (-22,12,34), 'Medium', 'Quality'),
 ('NVDA', "About 8x forward earnings with revenue +103%, but trust is broken: its 10-Q lists losing Huang as a risk and discloses SEC and DOJ probes. ~-5% Thursday; 44% off its high.",
  "Probe outcomes; Q4 results (Feb)", "Restatement, fines or leadership change; Senate hearing Dec 17", (-48,6,48), 'Speculative', 'Cheap, broken trust'),
]
P[('long','ai','SGX')] = [
 ('V03.SI', "Venture: net cash, about 15x earnings, low swings; analysts see 36% upside. -1.4% Thursday (RSI 34).",
  "Analyst upgrades", "Slow revenue growth (+7%)", (-12,11,25), 'High', 'Steady value'),
 ('5DD.SI', "Micro-Mechanics: revenue +45%, about 20x earnings, 38% off its high; flat Thursday.",
  "Q1 FY27 results", "Small and thinly traded", (-24,12,36), 'Medium', 'Growth at a discount'),
 ('558.SI', "UMS makes precision parts for chip-equipment makers: revenue +61%, about 16x earnings, 44% off its high.",
  "Chip-equipment spending outlook", "Follows US equipment makers", (-32,11,44), 'Medium', 'Equipment supplier'),
 ('E28.SI', "Frencken builds modules for chip and medical equipment; about 14x earnings, 55% off its high.",
  "Equipment recovery", "Flat revenue", (-26,10,36), 'Medium', 'Recovery'),
 ('AWX.SI', "AEM -3% more Thursday to S$4.85 (-19% in five days) after the Jefferies cut to Hold (target S$6.40). Revenue doubled in Q3; about 13x earnings.",
  "Court filings; FY results (Feb)", "Cohu lawsuit; share loss to Advantest", (-45,6,50), 'Speculative', 'Downgraded, legal overhang'),
]
P[('swing','ai','US')] = [
 ('AVGO', "Beat and raised; rose Thursday in a 3% Nasdaq drop. RSI 38 before results, so room to recover.",
  "Post-results target raises", "AI funding headlines", (-12,6,18), 'Medium', 'Post-results strength'),
 ('MU', "Results Dec 17 fall inside the window; buyback window now open. RSI 52.",
  "FQ1 results Dec 17; buybacks", "Sell-the-news; AI funding scare", (-22,4,24), 'Medium', 'Into results'),
 ('ANET', "Arista near its highs (10% off, RSI 50); network gear gains from custom AI clusters.",
  "Data-centre network orders", "AI hardware selling", (-14,4,14), 'Medium', 'Relative strength'),
 ('PLTR', "Palantir +11% in a month, 10% off its high (RSI 70); software held up better than hardware.",
  "Government contracts", "Valuation (about 74x forward)", (-16,3,14), 'Medium', 'Relative strength'),
 ('ASML', "Low daily swings for a chip name (3.4%); RSI 42, 34% off its high.",
  "Q4 orders Jan 27", "Sector selling", (-12,3,12), 'Medium', 'Quality pullback'),
]
P[('swing','ai','SGX')] = [
 ('V03.SI', "Venture -1.4% Thursday (RSI 34); least tied to AI hardware.", "Rebound", "Small range", (-5,2.5,7), 'High', 'Defensive'),
 ('5DD.SI', "Micro-Mechanics flat Thursday (RSI 49).", "Results", "Thin trading", (-8,3,10), 'Medium', 'Range'),
 ('558.SI', "UMS -1.2% Thursday (RSI 45).", "Equipment outlook", "US chip selling Thursday", (-10,2.5,11), 'Medium', 'Pullback'),
 ('E28.SI', "Frencken -0.6% (RSI 42).", "Rebound", "Flat revenue", (-9,2,9), 'Medium', 'Base building'),
 ('MZH.SI', "Nanofilm -0.7% (RSI 52); 58% off its high with 87% analyst upside.", "Rebound", "Slow growth", (-12,3,12), 'Speculative', 'Base building'),
]
P[('intraday','ai','US')] = [
 ('AVGO', "Held up Thursday on its beat; watch Friday follow-through.", "Relative strength", "Broad AI selling", (-5,0.5,5), 'Medium', 'Post-results'),
 ('MU', "Buyback window open; results Dec 17.", "Buyback support", "AI funding headlines", (-6,0,6), 'Medium', 'Momentum'),
 ('CIEN', "~-12% Thursday on an EPS miss from a $128M inventory charge, but FY27 guide $8.6B beat and a $5B buyback.", "Washout bounce", "More selling", (-10,-1,8), 'Speculative', 'Washout watch'),
 ('NVDA', "~-5% Thursday on its 10-Q disclosures.", "Oversold bounce", "More probe headlines", (-10,-2,6), 'Speculative', 'Event risk'),
 ('ANET', "Near its highs before Thursday's drop.", "Defensive within AI", "AI hardware selling", (-6,-1,4), 'Medium', 'Relative strength'),
]
P[('intraday','ai','SGX')] = [
 ('V03.SI', "-1.4% Thursday.", "Next session", "US sell-off carries over", (-2.5,-0.3,2), 'Medium', 'Defensive'),
 ('558.SI', "-1.2% Thursday.", "Next session", "US chip selling", (-4.5,-1,3), 'Medium', 'Risk-off'),
 ('5DD.SI', "Flat Thursday.", "Next session", "Thin trading", (-3,-0.3,3), 'Medium', 'Range'),
 ('E28.SI', "-0.6% Thursday.", "Next session", "US chip selling", (-3.5,-0.5,3), 'Speculative', 'Range'),
 ('AWX.SI', "-3% Thursday, -19% in five days.", "Next session: washout bounce", "More downgrades; US selling", (-7,-0.5,6), 'Speculative', 'Washout watch'),
]

# ---------- Health ----------
P[('long','hc','US')] = [
 ('LLY', "Obesity-drug leader: revenue +39%, 2.5% off its high; health care is the natural hiding place in a sell-off. Little analyst upside left, so the base case is modest.",
  "Orforglipron launch; Q4 results (Feb)", "Drug-price policy", (-16,8,25), 'High', 'Defensive growth'),
 ('MDGL', "Madrigal's liver drug Rezdiffra is growing fast (revenue +50%); +7.6% Wednesday, 22% off its high with 48% analyst upside.",
  "Script data; EU rollout", "Competition from GLP-1 drugs", (-22,15,45), 'Medium', 'Growth'),
 ('VRTX', "Vertex: steady growth (+12%), 4% off its high, low swings.",
  "Pain-drug launch; kidney data", "Valuation (27x)", (-14,8,22), 'Medium', 'Steady growth'),
 ('MRK', "Merck: about 16x forward earnings, 9% off its high, 14% analyst upside.",
  "Keytruda subcutaneous rollout", "Keytruda patent cliff (2028)", (-14,6,18), 'Medium', 'Value'),
 ('ARGX', "argenx at a record after the EMPASSION Phase 3 win; revenue +52%. Analyst targets have not caught up.",
  "Target upgrades; filings for the new drug", "Very overbought (RSI 86)", (-20,6,25), 'Medium', 'Growth leader'),
]
P[('long','hc','SGX')] = [
 ('Q0F.SI', "IHH runs hospitals across Asia; analysts see 37% upside at about 26x earnings. RSI 11 after a slide.", "Q4 results (Feb)", "Currency swings", (-12,11,24), 'Medium', 'Regional leader'),
 ('H02.SI', "Haw Par (Tiger Balm) trades near 10x earnings with a large cash and investment pile; 32% off its high.", "Results (Feb)", "Revenue down 8%", (-12,7,17), 'Medium', 'Value'),
 ('AP4.SI', "Riverstone: Q3 revenue at a 3-year high; about 14x earnings with 27% analyst upside; new CEO since Dec 1.", "New CEO's plans", "Glove price competition", (-15,8,22), 'Medium', 'Value'),
 ('BSL.SI', "Raffles Medical: Singapore hospital group, 24% off its high, 30% analyst upside.", "Results (Feb)", "Shrinking revenue (-7%)", (-10,7,17), 'Medium', 'Recovery'),
 ('QC7.SI', "Q&M Dental: about 19x earnings, 35% off its high, 69% analyst upside; +2.5% Thursday.", "Clinic expansion", "Small and thinly traded", (-15,7,20), 'Speculative', 'Small-cap value'),
]
P[('swing','hc','US')] = [
 ('LLY', "Defensive leader, 2.5% off its high (RSI 55).", "Orforglipron news", "Broad selling", (-8,3,10), 'High', 'Defensive'),
 ('REGN', "Regeneron near a record (RSI 74), +14% in a month; about 15x forward earnings.", "Pipeline news", "Above the average analyst target", (-9,3,10), 'Medium', 'Relative strength'),
 ('VRTX', "Vertex flat and steady, 4% off its high (RSI 51).", "Pipeline news", "Valuation", (-7,3,9), 'Medium', 'Steady'),
 ('INSM', "Sanofi agreed to pay $175 cash; the stock is $170.35, a 2.7% gap. Close expected H1 2027.", "Deal approvals", "Deal breaks (falls back toward ~$120)", (-30,1.5,5), 'Medium', 'Merger arbitrage'),
 ('ABBV', "AbbVie 3% off its high with low swings (1.4% a day); about 18x forward earnings.", "Defensive rotation", "Drug-price policy", (-7,2.5,8), 'Medium', 'Defensive'),
]
P[('intraday','hc','US')] = [
 ('LLY', "Steady while tech fell.", "Defensive bid", "Small range", (-2.5,0.3,2.5), 'High', 'Defensive'),
 ('VKTX', "Viking +13% Wednesday (no news found); 173% analyst upside.", "Momentum", "Fade in a risk-off tape", (-6,-0.5,5), 'Speculative', 'Momentum'),
 ('MDGL', "+7.6% Wednesday.", "Follow-through", "Fade", (-4,0,3.5), 'Speculative', 'Momentum'),
 ('ABBV', "Low swings, near its high.", "Defensive bid", "Small range", (-2,0.2,2), 'Medium', 'Defensive'),
 ('INSM', "Trades ~2.7% under the $175 cash offer.", "Spread narrows", "Deal risk", (-1,0.1,1), 'High', 'Merger arbitrage'),
]
P[('swing','hc','SGX')] = [
 ('H02.SI', "Haw Par -0.5% Thursday (RSI 58); cash-rich.", "Support", "Low growth", (-5,2,6), 'Medium', 'Value'),
 ('BSL.SI', "Raffles Medical -0.6% (RSI 37).", "Support", "Low volume", (-5,2,6), 'Medium', 'Range'),
 ('Q0F.SI', "IHH -1.3%; RSI 11, deeply oversold.", "Results", "Ringgit swings", (-6,3,9), 'Medium', 'Oversold'),
 ('AP4.SI', "Riverstone -1.4% (RSI 38).", "New CEO's plans", "Glove prices", (-8,3,10), 'Medium', 'Pullback'),
 ('QC7.SI', "Q&M +2.5% Thursday (RSI 38).", "Rebound", "Thin trading", (-8,2.5,9), 'Speculative', 'Base building'),
]
P[('intraday','hc','SGX')] = [
 ('Q0F.SI', "-1.3% at RSI 11.", "Next session: bounce", "More selling", (-2,0.2,2), 'Medium', 'Bounce watch'),
 ('H02.SI', "-0.5%.", "Next session", "Small range", (-1.5,0,1.5), 'Medium', 'Range'),
 ('BSL.SI', "-0.6%.", "Next session", "Small range", (-1.5,0,1.5), 'Medium', 'Range'),
 ('AP4.SI', "-1.4%.", "Next session", "Small range", (-2.5,0,2.5), 'Medium', 'Range'),
 ('QC7.SI', "+2.5%.", "Next session", "Thin trading", (-3,0,3), 'Speculative', 'Range'),
]

# ---------- Finance ----------
P[('long','fin','US')] = [
 ('JPM', "Best-run US bank at about 12x forward earnings, 14% off its high (RSI 37). Higher-for-longer rates support interest income; bank stocks are near a bear market, which is the entry case.", "Q4 results Jan 14", "Weak jobs data turns into credit losses", (-16,8,22), 'High', 'Core holding'),
 ('V', "Visa: steady growth (+13%), at its high. No crypto or AI exposure.", "Holiday spending", "Card-fee regulation", (-12,6,18), 'High', 'Defensive growth'),
 ('GS', "About 11x forward earnings, 29% off its high; leads the big tech IPOs and deals.",
  "Deal fees; Q4 results Jan 19", "Market swings hit deals; IPO window narrowing", (-24,9,28), 'Medium', 'Cyclical value'),
 ('NU', "Nubank: revenue +34% at about 12.5x forward earnings, 31% off its high; +8.5% Wednesday.", "Q4 results (Feb)", "Brazil credit; strong dollar", (-30,13,45), 'Medium', 'Growth at a discount'),
 ('SE', "Sea: revenue +43%; $1B buyback. About 15x forward earnings, 49% off its high, 76% analyst upside.",
  "Q4 results (Mar)", "Credit costs at Monee; competition", (-30,15,50), 'Medium', 'Oversold growth'),
]
P[('long','fin','SGX')] = [
 ('D05.SI', "DBS at S$64.68, 18% off its high (RSI 26); 81-cent quarterly dividend. A higher-for-longer Fed supports margins.",
  "Q4 results (Feb)", "Stronger SGD; slower loan growth", (-10,8,16), 'High', 'Income leader'),
 ('O39.SI', "OCBC was the only local bank to beat in Q3 and raised loan-growth guidance; RSI 29.",
  "Q4 results (Feb)", "Margin squeeze", (-10,7,15), 'Medium', 'Income'),
 ('S68.SI', "SGX gains from volatile, busy markets; +0.5% Thursday, 17% off its high. From Jan 2027 its RegCo reviews IPO prospectuses.", "Monthly volume data", "Already priced (26x earnings)", (-12,8,18), 'Medium', 'Volatility winner'),
 ('U11.SI', "UOB: missed Q3 and cut margin guidance; 22% off its high.", "Fee recovery", "More credit provisions", (-12,7,17), 'Medium', 'Oversold income'),
 ('AIY.SI', "iFAST: fintech platform, revenue +23%, 35% off its high with 59% analyst upside.", "HK pension business", "Market-driven volumes", (-18,13,36), 'Medium', 'Growth'),
]
P[('swing','fin','US')] = [
 ('V', "Visa at its high (RSI 69); no AI or crypto exposure.", "Holiday spending data", "Broad selling", (-7,2.5,7), 'High', 'Steady'),
 ('MA', "Mastercard at its high (RSI 68).", "Holiday spending data", "Broad selling", (-7,2.5,7), 'High', 'Steady'),
 ('JPM', "JPMorgan RSI 37 after -9% in a month; banks near a bear market.", "Oversold bounce", "Weak jobs data; risk-off", (-9,2.5,9), 'Medium', 'Oversold quality'),
 ('SCHW', "Schwab: higher rates lift its interest income; RSI 53, low swings.", "Monthly client metrics", "Market swings", (-8,3,9), 'Medium', 'Rate winner'),
 ('IBKR', "Interactive Brokers +4% in five days; volatile markets lift trading.", "Monthly client metrics", "Market swings", (-11,3,12), 'Medium', 'Volatility winner'),
]
P[('swing','fin','SGX')] = [
 ('D05.SI', "DBS -0.3% Thursday (RSI 26).", "Dividend support", "Margin worries", (-4,3,7), 'High', 'Oversold income'),
 ('O39.SI', "OCBC flat (RSI 29).", "Post-results recovery", "Margin squeeze", (-5,2.5,7), 'Medium', 'Oversold rebound'),
 ('S68.SI', "SGX +0.5% Thursday (RSI 68); busy markets lift volumes.", "Volume data", "Valuation", (-5,3,8), 'Medium', 'Volatility winner'),
 ('U11.SI', "UOB flat (RSI 35).", "Rebound", "Further downgrades", (-5,2.5,8), 'Medium', 'Oversold rebound'),
 ('AIY.SI', "iFAST -0.4% (RSI 33).", "Rebound", "Market-driven volumes", (-8,3,12), 'Medium', 'Oversold growth'),
]
P[('intraday','fin','US')] = [
 ('V', "At a record; defensive.", "Defensive bid", "Small range", (-2,0.1,2), 'High', 'Defensive'),
 ('MA', "At a record; defensive.", "Defensive bid", "Small range", (-2,0.1,2), 'High', 'Defensive'),
 ('JPM', "Banks sold Thursday (KBW bank ETF near a bear market).", "Oversold bounce", "More selling", (-3,-0.2,2.5), 'Medium', 'Bounce watch'),
 ('IBKR', "Volatile markets lift trading.", "Volume bid", "Broad selling", (-4,0,3.5), 'Medium', 'Volatility winner'),
 ('COIN', "+8.9% Wednesday, but bitcoin fell 5% Thursday to ~$47.4K.", "Crypto bounce", "Bitcoin keeps falling", (-8,-1.5,6), 'Speculative', 'Reversal risk'),
]
P[('intraday','fin','SGX')] = [
 ('S68.SI', "+0.5% on a flat day.", "Next session", "Profit-taking", (-1.5,0.1,1.5), 'Medium', 'Momentum'),
 ('D05.SI', "-0.3% (RSI 26).", "Next session", "US sell-off carries over", (-1.8,-0.2,1.5), 'High', 'Defensive'),
 ('O39.SI', "Flat (RSI 29).", "Next session", "US sell-off carries over", (-1.8,-0.2,1.5), 'Medium', 'Defensive'),
 ('U11.SI', "Flat.", "Next session", "Trend down", (-1.8,-0.2,1.5), 'Medium', 'Range'),
 ('AIY.SI', "-0.4%.", "Next session", "Risk-off", (-3,-0.3,2.5), 'Medium', 'Range'),
]

# IPO tab (6-month view), all markets
P[('ipo','all','US')] = [
 ('SPCX', "SpaceX $139.22 Thursday (+0.9%) while the market fell 3%; just above its $135 IPO price, 35% under its high. Amazon ordered more launches from rival Relativity.",
  "Starship progress; orbital data-centre plans; lock-up expiries", "Valuation; heavy capex; AI funding scare", (-35,10,45), 'Medium', 'Mega-cap IPO'),
 ('CHYM', "Chime (IPO $27) about 36% above its IPO price, at a record (RSI 76).",
  "Member growth", "Fintech credit cycle; weak jobs data", (-20,7,25), 'Medium', 'Post-IPO uptrend'),
 ('OIG', "Orion180 Insurance (IPO $12) at $10.18: revenue +58%, about 14x forward earnings, 50% analyst upside; little AI or crypto exposure.",
  "Q4 results; storm season off", "Catastrophe losses; small float", (-25,12,38), 'Medium', 'Below IPO price'),
 ('ASBH', "American Savings Bank (IPO $16) up about 19% since listing with low swings for a new stock (RSI 38).",
  "Q4 results", "Bank-sector selling", (-14,5,15), 'Medium', 'Steady post-IPO'),
 ('LYCA', "Lycia Therapeutics (IPO $18) at $38.81, +28% in a month; 45% analyst upside.",
  "Pipeline updates", "Extended (RSI 68)", (-38,5,40), 'Speculative', 'Post-IPO momentum'),
]

# ---------- Power & grid (data-center power) ----------
P[('long','pwr','US')] = [
 ('GEV', "GE Vernova: gas turbines and grid gear sold out for years, revenue +27%. 37% off its high with 51% analyst upside; fell Thursday on the Nscale data-centre pause.", "Q4 results Jan 27", "AI-funding doubts; valuation (28x)", (-28,13,40), 'High', 'Quality at a discount'),
 ('CEG', "Constellation beat Q3 and raised 2026 guidance; 36% off its high at about 18x forward earnings. Nuclear power is sold on long contracts.", "New long-term power deals", "Data-centre politics; PJM rules", (-22,12,32), 'High', 'Beat and raise'),
 ('PWR', "Quanta builds the grid: revenue +57%; 18% off its high. Grid work is less tied to any one AI customer.", "Utility capex plans", "Valuation (30x)", (-25,10,32), 'Medium', 'Grid builder'),
 ('ETN', "Eaton: electrical gear for data centres and utilities, 27% off its high at about 20x forward earnings.", "Q4 results Feb 2", "Data-centre orders slowing", (-22,11,30), 'Medium', 'Quality at a discount'),
 ('VST', "Vistra +4.6% Wednesday; about 14x forward earnings with 44% analyst upside. Sells power, not data-centre buildings.", "Power deals", "Power prices", (-25,12,36), 'Medium', 'Value'),
]
P[('long','pwr','SGX')] = [
 ('U96.SI', "Sembcorp: power and renewables at about 9x earnings, 20% off its high; +0.5% Thursday.", "New contracts", "Power prices", (-12,8,18), 'Medium', 'Value'),
 ('BN4.SI', "Keppel: power, data centres and asset management, about 14x earnings with 42% analyst upside.", "M1 deal terms; asset sales", "Execution", (-14,10,25), 'Medium', 'Value'),
 ('DCRU.SI', "Digital Core REIT: US data-centre REIT, about 9x earnings with 63% analyst upside.", "Leasing news", "US data-centre funding scare; Fed hikes", (-18,9,26), 'Medium', 'Deep value'),
 ('AJBU.SI', "Keppel DC REIT: data-centre rents, 17% off its high; RSI 22.", "Dividend", "Rates", (-10,7,17), 'Medium', 'Income'),
 ('544.SI', "CSE Global: electrification and data-centre work, about 10x earnings, 56% off its high.", "New orders", "Small and volatile", (-30,12,45), 'Speculative', 'Recovery'),
]
P[('swing','pwr','US')] = [
 ('VST', "Vistra +4.6% Wednesday (RSI 62), +2% in five days.", "Power deals", "Power prices", (-12,4,15), 'Medium', 'Relative strength'),
 ('NRG', "NRG +4.5% Wednesday (RSI 59); about 10.6x forward earnings.", "Power deals", "Power prices", (-13,4,15), 'Medium', 'Trend'),
 ('NEE', "NextEra: lowest swings in the group (0.9% a day); a regulated utility for a risk-off month.", "Defensive rotation", "Rates stay high", (-6,2,7), 'Medium', 'Defensive'),
 ('CEG', "Constellation RSI 41 after -7% in five days.", "Power deals", "Data-centre politics", (-12,3,13), 'Medium', 'Oversold'),
 ('TLN', "Talen +3.6% Wednesday; about 12x forward earnings.", "Capacity deals", "Data-centre politics", (-14,3,15), 'Medium', 'Pullback'),
]
P[('swing','pwr','SGX')] = [
 ('U96.SI', "Sembcorp +0.5% Thursday (RSI 54).", "Contracts", "Power prices", (-5,2.5,7), 'Medium', 'Support'),
 ('AJBU.SI', "Keppel DC REIT -1% (RSI 22).", "Oversold bounce", "Rates", (-5,1.5,6), 'Medium', 'Oversold'),
 ('BN4.SI', "Keppel flat (RSI 30).", "Deal details; asset sales", "Execution", (-7,3,10), 'Medium', 'Oversold rebound'),
 ('DCRU.SI', "Digital Core REIT +1.2% (RSI 40).", "Support", "US data-centre worries", (-9,2,8), 'Medium', 'Range'),
 ('544.SI', "CSE Global -1.9% Thursday (RSI 53).", "New orders", "Volatile", (-15,3,16), 'Speculative', 'Base building'),
]
P[('intraday','pwr','US')] = [
 ('NEE', "Regulated utility; low swings.", "Defensive bid", "Rates", (-1.5,0.2,1.5), 'Medium', 'Defensive'),
 ('VST', "+4.6% Wednesday.", "Holds up", "AI power selling", (-4,-0.3,3.5), 'Medium', 'Relative strength'),
 ('CEG', "Long nuclear contracts.", "Holds up", "AI power selling", (-4,-0.3,3.5), 'Medium', 'Range'),
 ('GEV', "Fell Thursday on the Nscale pause.", "Bounce", "More AI-power selling", (-5,-0.5,4), 'Medium', 'Bounce watch'),
 ('BE', "Bloom Energy fell Thursday on the Nscale pause; 9% daily swings.", "Bounce", "More AI-power selling", (-10,-1,9), 'Speculative', 'Washout watch'),
]
P[('intraday','pwr','SGX')] = [
 ('U96.SI', "+0.5%.", "Next session", "Small range", (-1.5,0,1.5), 'Medium', 'Range'),
 ('AJBU.SI', "-1% (RSI 22).", "Next session: bounce", "Rate worries for REITs", (-1.2,0.1,1.2), 'Medium', 'Bounce watch'),
 ('DCRU.SI', "+1.2%.", "Next session", "US data-centre selling", (-2.5,-0.3,2), 'Medium', 'Range'),
 ('BN4.SI', "Flat.", "Next session", "Trend down", (-2,-0.1,2), 'Medium', 'Range'),
 ('544.SI', "-1.9%.", "Next session", "Volatile", (-4,0,4), 'Speculative', 'Range'),
]

# ---------- Defence & industrials ----------
P[('long','def','US')] = [
 ('GE', "GE Aerospace: jet-engine services boom, revenue +16%, 9% off its high; +3.4% Wednesday.", "Q4 results Jan 21", "Valuation (37x)", (-16,10,26), 'High', 'Quality'),
 ('RTX', "RTX: missiles and engines, revenue +11%, steady; 11% analyst upside. Gulf tanker attacks keep air-defence demand high.", "Q4 results Jan 26", "Engine issues", (-12,9,23), 'High', 'Core defence'),
 ('HWM', "Howmet: jet-engine parts, revenue +29%, 20% off its high with 27% analyst upside.", "Aerospace build rates", "Valuation (35x)", (-20,12,32), 'Medium', 'Growth at a discount'),
 ('LHX', "L3Harris: space and missile sensors, 30% off its high, 25% analyst upside.", "Golden Dome contracts", "Budget fights", (-15,12,30), 'Medium', 'Value'),
 ('AVAV', "AeroVironment +34% Wednesday after a beat and raise: backlog $2.0B (+80%), FY27 revenue guide $2.175-2.275B. Still 64% off its high.", "Drone and counter-drone orders", "Volatile; growth must catch up", (-32,12,45), 'Speculative', 'Turnaround confirmed'),
]
P[('long','def','SGX')] = [
 ('S63.SI', "ST Engineering: record S$37.7B order book and nine-month revenue +10%; 21% off its high with 27% analyst upside.", "Contract wins; FY results (Feb)", "Valuation (23x)", (-12,12,26), 'High', 'Quality on a dip'),
 ('BS6.SI', "Yangzijiang Shipbuilding: about 7.5x earnings, revenue +36%; 16% off its high.", "New ship orders", "US port fees on Chinese ships; tariffs", (-18,13,32), 'Medium', 'Value'),
 ('S59.SI', "SIA Engineering: aircraft maintenance, 27% off its high, 37% analyst upside; +1.5% Thursday as SIA jumped.", "Air travel", "Revenue falling (-11%)", (-10,10,24), 'Medium', 'Recovery'),
 ('C52.SI', "ComfortDelGro: steady transport earnings at about 13.5x.", "Overseas contracts", "Slow growth", (-8,7,15), 'Medium', 'Steady'),
 ('H22.SI', "Hong Leong Asia: engines and building materials at about 7x earnings, 56% off its high.", "Results (Feb)", "China demand; no floor yet", (-28,14,50), 'Speculative', 'Deep value'),
]
P[('swing','def','US')] = [
 ('LMT', "Lockheed +6% in a month (RSI 69); defence held up in recent sell-offs.", "Defensive rotation", "F-35 issues", (-6,3,9), 'Medium', 'Rotation'),
 ('NOC', "Northrop +6% in a month (RSI 66); missile defence in focus.", "Golden Dome news", "Profit-taking", (-6,3,9), 'Medium', 'Relative strength'),
 ('GD', "General Dynamics 4% off its high (RSI 77); subs and Gulfstream jets.", "Defence budget; jet deliveries", "Overbought", (-6,2.5,8), 'Medium', 'Trend'),
 ('RTX', "RTX RSI 64, low swings (1.2% a day).", "Air-defence orders", "Engine issues", (-6,2.5,8), 'Medium', 'Steady'),
 ('AVAV', "+34% Wednesday on results; a big gap often consolidates, and Thursday was risk-off.", "Target upgrades", "Gap fills", (-20,4,22), 'Speculative', 'Post-results'),
]
P[('swing','def','SGX')] = [
 ('S63.SI', "ST Engineering +0.6% Thursday (RSI 62).", "Contract wins", "Holder selling", (-6,4,10), 'Medium', 'Pullback'),
 ('BS6.SI', "Yangzijiang +3% in five days (RSI 53).", "Orders", "Trade fees", (-8,4,12), 'Medium', 'Momentum'),
 ('S59.SI', "SIA Engineering +1.5% Thursday (RSI 38).", "Air travel", "Slow growth", (-6,2.5,7), 'Medium', 'Oversold'),
 ('C52.SI', "ComfortDelGro flat (RSI 42).", "Support", "Slow growth", (-4,1.5,5), 'Medium', 'Range'),
 ('H22.SI', "Hong Leong Asia -1.7% (RSI 26).", "Bounce", "China demand", (-12,3,14), 'Speculative', 'Base building'),
]
P[('intraday','def','US')] = [
 ('LMT', "Near its high; defence is a hiding place.", "Defensive bid", "Small range", (-2,0.2,2), 'Medium', 'Defensive'),
 ('NOC', "Near its high.", "Defensive bid", "Small range", (-2,0.2,2), 'Medium', 'Defensive'),
 ('RTX', "Low swings.", "Defensive bid", "Small range", (-2,0.1,2), 'High', 'Defensive'),
 ('AVAV', "+34% Wednesday on results.", "Upgrades", "Profit-taking in a risk-off tape", (-9,-0.5,8), 'Speculative', 'Post-results'),
 ('CAT', "Caterpillar fell ~6-7% Thursday: it was to supply power for the paused Nscale site.", "Washout bounce", "More AI-capex worries", (-6,-2,4), 'Speculative', 'Washout watch'),
]
P[('intraday','def','SGX')] = [
 ('S63.SI', "+0.6%.", "Next session", "Small range", (-2,0,2), 'Medium', 'Range'),
 ('BS6.SI', "-0.2%.", "Next session", "Trade headlines", (-2.5,0,2.5), 'Medium', 'Range'),
 ('S59.SI', "+1.5% with SIA.", "Next session", "Small range", (-1.5,0.1,1.5), 'Medium', 'Momentum'),
 ('C52.SI', "Flat.", "Next session", "Small range", (-1.5,0,1.5), 'Medium', 'Range'),
 ('H22.SI', "-1.7%.", "Next session", "Thin trading", (-3,0,3), 'Speculative', 'Range'),
]

# ---------- Energy (oil and gas) ----------
P[('long','nrg','US')] = [
 ('CVX', "Chevron: revenue +35%, about 13x earnings, 10% off its high. Gulf tanker attacks keep supply at risk; crude ~$81.", "Hess integration; buybacks", "Oil falls if Gulf exports recover", (-16,8,24), 'High', 'Core energy'),
 ('XOM', "Exxon: steady cash flow, about 13x earnings, 13% analyst upside.", "Buybacks; higher oil", "Oil price drop", (-15,8,21), 'High', 'Core energy'),
 ('FANG', "Diamondback: low-cost Permian producer at about 8.6x earnings, 30% analyst upside.", "Buybacks; higher oil", "Oil price drop", (-22,12,32), 'Medium', 'Value'),
 ('LNG', "Cheniere: US gas exports on long contracts; joins the S&P 500 before the Dec 21 open. 2% off its high (RSI 77).", "S&P 500 inclusion; new export capacity", "Gas price swings", (-15,6,20), 'Medium', 'Steady'),
 ('EOG', "EOG: about 9x earnings, revenue +43%, 9% off its high.", "Buybacks", "Oil price drop", (-16,7,22), 'Medium', 'Value'),
]
P[('long','nrg','SGX')] = [
 ('BN4.SI', "Keppel: energy infrastructure, data centres and asset management at about 14x earnings; 42% analyst upside.", "Asset sales; M1 deal terms", "Execution", (-13,10,22), 'Medium', 'Value'),
 ('5E2.SI', "Seatrium +0.8% Thursday to S$1.30 (RSI 22). About 9x earnings and 74% analyst upside; -30% in a month.", "New orders; higher oil", "Order book shrinking; contract delays", (-22,9,32), 'Speculative', 'Recovery attempt'),
 ('RE4.SI', "Geo Energy S$0.43 (-3.4% Thursday); about 7x earnings, 94% analyst upside.", "Firm energy prices", "Indonesian policy risk; volatile", (-35,8,40), 'Speculative', 'Rebound'),
 ('5LY.SI', "Marco Polo Marine S$0.096 (-4% Thursday) after a profit warning; about 10x earnings.", "FY results", "Profit falling; thin trading", (-30,4,30), 'Speculative', 'Broken growth'),
 ('5WH.SI', "Rex International in a long downtrend (-78% from its high); no setup.", "None", "Further losses", (-30,-5,20), 'Speculative', 'Avoid'),
]
P[('swing','nrg','US')] = [
 ('CVX', "Chevron (RSI 67), steady; energy is a hiding place when tech sells.", "Defensive bid", "Oil price drop", (-7,3,9), 'Medium', 'Quality'),
 ('DVN', "Devon (RSI 61); about 8.5x earnings, 36% analyst upside; more oil-price leverage than the majors.", "Oil steadies above $80", "Oil price drop", (-10,4,13), 'Medium', 'Oil leverage'),
 ('FANG', "Diamondback (RSI 63), 15% off its high.", "Higher oil; buybacks", "Oil price drop", (-10,4,12), 'Medium', 'Value'),
 ('XOM', "Exxon (RSI 59), low swings.", "Defensive bid", "Oil price drop", (-6,2.5,8), 'Medium', 'Quality'),
 ('PSX', "Phillips 66 (RSI 57); refining margins strong (revenue +46%).", "Refining margins", "Demand slowdown", (-9,3,11), 'Medium', 'Refiner'),
]
P[('intraday','nrg','US')] = [
 ('LNG', "Near its high; S&P 500 inclusion ahead.", "Index buying", "Gas price swings", (-2.5,0.2,2.5), 'Medium', 'Index add'),
 ('XOM', "Defensive.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'High', 'Defensive'),
 ('CVX', "Defensive.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'High', 'Defensive'),
 ('PSX', "+1% Wednesday.", "Refining bid", "Oil fades", (-2.5,0,2.5), 'Medium', 'Range'),
 ('SLB', "+1% Wednesday; crude -0.7% Thursday.", "Oil bid", "Oil fades", (-3,-0.2,2.5), 'Medium', 'Range'),
]
P[('swing','nrg','SGX')] = [
 ('BN4.SI', "Keppel flat (RSI 30).", "Deal details", "Execution", (-7,3,10), 'Medium', 'Oversold rebound'),
 ('5E2.SI', "Seatrium +0.8% Thursday (RSI 22).", "Oversold bounce; orders", "More selling", (-12,5,15), 'Speculative', 'Oversold bounce'),
 ('RE4.SI', "Geo Energy -3.4% Thursday, -12% in five days (RSI 41).", "Firm coal prices", "Gives back more", (-20,3,20), 'Speculative', 'Pullback'),
 ('5LY.SI', "Marco Polo Marine -4% (RSI 44).", "Results detail", "More selling", (-15,2,15), 'Speculative', 'Post-warning'),
 ('5WH.SI', "Rex International: penny stock, no setup.", "None", "Further losses", (-12,-2,8), 'Speculative', 'Avoid'),
]
P[('intraday','nrg','SGX')] = [
 ('5E2.SI', "+0.8%.", "Next session", "More selling", (-4,0,4), 'Speculative', 'Range'),
 ('BN4.SI', "Flat.", "Next session", "Trend down", (-2,-0.1,2), 'Medium', 'Range'),
 ('RE4.SI', "-3.4%.", "Next session", "Volatile", (-6,0,6), 'Speculative', 'Range'),
 ('5LY.SI', "-4%.", "Next session", "Thin trading", (-5,0,5), 'Speculative', 'Range'),
 ('5WH.SI', "Penny stock in a downtrend; avoid.", "None", "Further losses", (-5,-1,4), 'Speculative', 'Avoid'),
]

IPO_LIST = [
 # sym, name, ipo_date, ipo_price, sector, status
 ('ANT','Anthropic (Nasdaq: ANT; priced $83; $116.20 on Dec 10, -1.9%; ~303M more insider shares unlock Dec 15; not in our price feed)','2026-11-19',83.00,'ai','Listed'),
 ('RGNA','RegenLab USA (Nasdaq; 2.5M shares at $6-8; ~$18M; StoneX; date not public)','2026-12-14',None,'hc','Expected'),
 ('TRCX','Tracx Logis ($18-22; ~$20M; Roth Capital; not on the Renaissance calendar as of Dec 10)','2026-12-07',None,'ai','Expected'),
 ('YHTE','Primagrove ($4-6; ~$30.5M; expected week of Dec 21 per IPOScoop)','2026-12-21',None,'fin','Expected'),
 ('RACV','Research Alliance Corp. V (SPAC; 6.2M shares at $10; Leerink; closed day one at $10.33)','2026-12-02',10.00,'hc','Listed'),
 ('FBLLU','Football Manager SPAC (units at $10; Nasdaq)','2026-12-04',10.00,'fin','Listed'),
 ('SBE','SB Energy (AI infrastructure; on file, could launch any time per Renaissance; no terms)','2026-12-15',None,'pwr','Expected'),
 ('AGKO','Aggreko (power for AI infrastructure; on file, could launch any time per Renaissance; no terms)','2026-12-15',None,'pwr','Expected'),
 ('WELA','Wella (beauty; on file, could launch any time per Renaissance; no terms)','2026-12-15',None,'hc','Expected'),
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
 ('SPCX','SpaceX (Tesla merger talks ended Dec 7; $139.22 on Dec 10)','2026-06-12',135.00,'ai','Listed'),
 ('KLAR','Klarna','2025-09-10',40.00,'fin','Listed'),
 ('FIG','Figma','2025-07-31',33.00,'ai','Listed'),
 ('CHYM','Chime','2025-06-12',27.00,'fin','Listed'),
 ('CRCL','Circle','2025-06-05',31.00,'fin','Listed'),
 ('CRWV','CoreWeave','2025-03-28',40.00,'ai','Listed'),
]

SERENITY = {'NVDA','SPCX','AXTI','LITE','COHR','NBIS','MU','AVGO','AAOI','AEHR','GLW','SNDK','POET','IREN','TSEM','MRVL','AMD','ARM','INTC','TSM','CRDO','CRWV','ORCL','HOOD'}

# Dec 11 SGT run: x.com blocks fetching. trackserenity.com still shows "Updated Dec 6, 2026, 10:34 PM UTC"; nothing dated Dec 7-10 found
# in search or on the tracker. Entries below are from earlier runs (times as shown on the tracker, no zone given).
X_POSTS = [
 ('2026-12-06T21:37','COHR LITE', "Via tracker: cites Digitimes forecasts that laser shortages will cap 2027 optical transceiver shipments (about 166M pluggable units forecast)."),
 ('2026-12-06T14:47','AVGO', "Via tracker: says Broadcom's 3.2T NPO built on GaAs lasers is being qualified by Meta and does not depend on scarce InP lasers."),
 ('2026-12-06T13:08','AXTI', "Via tracker: quotes a UBS note on AXT - only three core InP substrate suppliers, demand up at least 10x, and a possible Hong Kong listing of a unit in 2027; expects InP prices to keep rising."),
 ('2026-12-06T09:26','NVDA AXTI COHR LITE', "Via tracker: argues US chip policy should target allied chokepoint suppliers, not only GPUs, and warns blanket bans would hurt US supply chains."),
 ('2026-12-06T05:52','NBIS SPCX', "Via tracker: relays Musk comments that rents for large GPU clusters are rising, which he reads as good for GPU cloud providers."),
 ('2026-12-05T21:40','AAOI GOOGL', "Via tracker: cites channel checks that Google locked up about 20 million units of optical DSP capacity for its module partners; says AAOI hit the same DSP bottleneck, limiting its 1.6T ramp."),
 ('2026-12-05T07:09','', "Via tracker: notes bitcoin back near $45K and the Fear & Greed Index at 2, the lowest he has seen; says crypto treasury companies are hurting."),
 ('2026-12-04T10:44','LITE COHR', "Via search snippet: says the laser shortage is a multi-year bottleneck; the best window for new laser makers to get qualified is 2026-2027."),
 ('2026-12-03T19:53','NVDA', "Via search snippet: backs Huang's argument that it helps the US when the world builds on American technology."),
 ('2026-12-02T17:50','LITE MRVL', "Via tracker: reads Marvell's comments as hinting hyperscaler capex growth slows to ~15-20% from 2028; still bullish on optical supply chains as 800G/1.6T demand grows."),
]

EVENTS = [
 ('2026-12-09','Macro','Fed hikes 25bp to 4.00-4.25%; dots show two more hikes in 2027', "Unanimous; second hike of 2026. S&P +0.01% to 7,258.07, Nasdaq +0.16%, Dow -0.01%."),
 ('2026-12-09','AI','Micron +11% to $739.08 as its CHIPS Act buyback limit expires', "A buyback authorization of more than $35B becomes usable."),
 ('2026-12-09','AI','Broadcom beats and guides high (after the close)', "FQ4 revenue $35.4B (+97%), AI chips $22.3B (+245%); Q1 guide ~$38.7B with AI $26B; new $20B buyback."),
 ('2026-12-09','Defence','AeroVironment +34% after its beat and raise', "Kratos +7.5% on the drone read-across."),
 ('2026-12-10','Macro','Dow -1,587 (-3.1%), S&P -2.9%, Nasdaq -3.0%; VIX 26', "Hawkish Fed (~80% odds of a January hike) and AI funding worries. November CPI 3.7% y/y, core 2.9%, in line. Bitcoin -5% to ~$47.4K; gold -2.3%."),
 ('2026-12-10','AI','Nscale pauses its Anthropic-linked West Virginia data-centre build', "\"Managed ramp-down\" while it finds financing; restart likely Q1 2027. Nebius, CoreWeave, IREN and Caterpillar fell."),
 ('2026-12-10','AI','Nvidia ~-5%: 10-Q lists losing Huang as a risk, discloses SEC and DOJ probes', "Huang testified behind closed doors to the House Intelligence Committee."),
 ('2026-12-10','AI','Ciena ~-12%: EPS miss on a $128M inventory charge', "Revenue $1.80B (+33%) beat; FY27 guide $8.6B above estimates; new $5B buyback; backlog $10.9B."),
 ('2026-12-10','SGX','STI flat at 4,906.41; Singapore Airlines +6.5%', "Banks flat after a noon recovery faded. AEM -3% more."),
 ('2026-12-14','AI','Oracle results (date per StockTi / Yahoo)', "Its debt-insurance cost now exceeds the average junk-bond spread (Bloomberg, via Yahoo)."),
 ('2026-12-15','IPO','Anthropic lock-up: ~303M more insider shares', "About 21% of the float, per Vista Partners."),
 ('2026-12-16','Macro','Lennar, FedEx, Jabil results (dates per StockTi)', ""),
 ('2026-12-17','AI','Micron FQ1 results; Senate hearing with Nvidia in focus', "Also Accenture, Paychex, Cintas; Nike Dec 16 or 17 (sources differ)."),
 ('2026-12-18','Macro','Darden, Carnival results; December options expiry (third Friday)', ""),
 ('2026-12-21','Energy','Cheniere joins the S&P 500 before the open', "Roivant also joins."),
]
