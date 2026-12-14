# Analyst picks for 2026-12-14 SGT, run Tue Dec 15 SGT (snapshot 2026-12-14 12:49 UTC: SGX = Mon Dec 14 close; US = Fri Dec 11 close,
# because the live price job has not run since before Monday's US open). Monday's US session is described from news below, not from the feed.
# Fields: sym, thesis, catalyst, risk, (low, base, high) % expected move, conviction, setup
# Horizons: long = 12 months, swing = ~4 weeks, intraday = rest of session (US) / next session (SGX), ipo = 6 months.
# Mon Dec 14 US close (AP via Yahoo; The Company Chronicle; Raspberrytrades; Vistap; Rigzone; TradingKey):
#   S&P 500 -1.2% to 6,984.58, back in correction (10.7% off its Oct 6 record); Nasdaq -1.2% to 23,308.75; Dow -1.0% to 48,499.55;
#   Russell 2000 -1.0%. Up ~1% early, then reversed: banks fell on rate and default worries, chips gave up morning gains, weak housing data.
#   Sectors: utilities +0.8% best; tech and communication services -1.9%; semis -2.9%; financials -1.2%; energy -0.9%; health care -0.6%.
#   VIX ~24.5. 10-yr 4.86%, 2-yr 4.72%. WTI $77.52 (+0.4%), Brent $84.78: Iran hit another tanker off Oman, Hormuz still effectively shut.
#   Gold ~-1.6%; bitcoin ~$46.3K. JPM -2.1% to -2.9% (sources differ); Broadcom -0.8% after +4.4% early; Micron -2.3% after +6.6% early.
#   Oracle +1.5%, then beat after the close (adj. EPS $2.04 vs $1.89; revenue $22.09B +38%; OCI +146%; RPO $638B; free cash flow -$24.4B;
#   FY27 capex $90-95B kept): up ~3.6% after hours to ~$102. Fed hiked to 4.00-4.25% on Dec 9; FedWatch ~85% odds of another hike Jan 27.
#   Anthropic (ANT) ~$123.21 and SpaceX (SPCX) ~$144.95 (Vistap); Morgan Stanley started ANT at Overweight, $175 target.
# SGX Mon Dec 14 (Business Times via Longbridge): STI +0.9% to 4,821.84 after Friday's -2.7%; turnover S$1.6B; gainers beat losers 352-177.
#   Sembcorp +3.9% to S$6.07 (top STI gainer, no news found); UOB +1.9%, OCBC +0.8%, DBS +0.5%; AEM +5.8% (top Next 50 gainer).
#   Geo Energy joins and CSE Global leaves the iEdge Singapore Next 50 from Dec 28.
P = {}

# ---------- AI & chips ----------
P[('long','ai','US')] = [
 ('AVGO', "Broadcom $351 at Friday's close (+11% on the week) after its beat: revenue +97%, Q1 guide ~$38.7B with AI chips $26B. About 18x forward earnings, 27% off its high. Gave up an early gain Monday (-0.8%).",
  "Custom-chip ramps (OpenAI, Anthropic, Meta); Q1 results (Mar)", "AI funding stress at customers (Nscale pause); thinner margins", (-25,15,45), 'High', 'Leader, results confirmed'),
 ('TSM', "Makes almost every leading AI chip, whoever designs it. Revenue +51% at about 14x forward earnings; 32% off its high.",
  "Q4 results Jan 14", "Taiwan geopolitics; AI spending doubts", (-24,14,36), 'High', 'Core holding'),
 ('MU', "Memory is still the tightest part of AI servers: revenue +379% at about 3.7x forward earnings, 38% off its high. Swung from +6.6% to -2.3% Monday ahead of results.",
  "FQ1 results Thu Dec 17 (consensus EPS ~$38, revenue ~$62B); buybacks", "Memory pricing turns; AI funding scare", (-45,14,55), 'Medium', 'Cycle leader, more risk'),
 ('ASML', "Only maker of the most advanced chip-printing machines; about 20x forward earnings, 34% off its high, 57% analyst upside.",
  "Q4 orders Jan 27", "Machine delays; China export rules", (-22,12,34), 'Medium', 'Quality'),
 ('NVDA', "About 8x forward earnings with revenue +103%, but trust is broken: its 10-Q lists losing Huang as a risk and discloses SEC, DOJ and Commerce probes. 47% off its high.",
  "Probe outcomes; Q4 results (Feb)", "Restatement, fines or leadership change; Lutnick's Senate hearing on export controls Dec 17", (-48,6,48), 'Speculative', 'Cheap, broken trust'),
]
P[('long','ai','SGX')] = [
 ('V03.SI', "Venture: net cash, about 14x earnings, low swings; analysts see 37% upside. +2.3% Monday as the STI bounced.",
  "Analyst upgrades", "Slow revenue growth (+7%)", (-12,11,25), 'High', 'Steady value'),
 ('5DD.SI', "Micro-Mechanics: revenue +45%, about 19x earnings, 42% off its high; flat Monday.",
  "Q1 FY27 results", "Small and thinly traded", (-24,12,36), 'Medium', 'Growth at a discount'),
 ('558.SI', "UMS makes precision parts for chip-equipment makers: revenue +61%, about 15.5x earnings, 45% off its high; +2.6% Monday.",
  "Chip-equipment spending outlook", "Follows US equipment makers (semis -2.9% Monday night)", (-32,11,44), 'Medium', 'Equipment supplier'),
 ('E28.SI', "Frencken builds modules for chip and medical equipment; about 13x earnings, 55% off its high; +3.9% Monday.",
  "Equipment recovery", "Flat revenue", (-26,10,36), 'Medium', 'Recovery'),
 ('AWX.SI', "AEM +5.8% Monday to S$4.74, the top Next 50 gainer, after -24% in five days on the Jefferies cut. Revenue doubled in Q3; about 12x earnings.",
  "Court filings; FY results (Feb)", "Cohu lawsuit; share loss to Advantest", (-45,6,50), 'Speculative', 'Downgraded, legal overhang'),
]
P[('swing','ai','US')] = [
 ('ORCL', "Oracle beat after Monday's close: revenue +38%, cloud infrastructure +146%, contract backlog $638B; ~+3.6% after hours. About 9x forward earnings from a $97 base, 61% off its high.",
  "Target raises after results", "Free cash flow -$24.4B on $30.8B quarterly capex; debt worries", (-15,5,18), 'Medium', 'Post-results rebound'),
 ('AVGO', "+10.6% on the week after its beat while the Nasdaq fell 2.5%; RSI 66. Faded Monday with chips.",
  "Post-results target raises", "AI funding headlines", (-12,4,15), 'Medium', 'Post-results strength'),
 ('MU', "Results Thu Dec 17 fall inside the window (RSI 62).",
  "FQ1 results Dec 17; buybacks", "Sell-the-news; AI funding scare", (-22,4,24), 'Medium', 'Into results'),
 ('ANET', "Arista 13% off its high (RSI 63); network gear gains from custom AI clusters.",
  "Data-centre network orders", "AI hardware selling", (-14,4,14), 'Medium', 'Relative strength'),
 ('COHR', "Coherent +9% in a month (RSI 67); laser shortage supports pricing.",
  "Optical orders; laser pricing", "AI hardware selling", (-16,3,16), 'Medium', 'Relative strength'),
]
P[('swing','ai','SGX')] = [
 ('V03.SI', "Venture +2.3% Monday (RSI 39); least tied to AI hardware.", "Rebound", "Small range", (-5,2.5,7), 'High', 'Defensive'),
 ('558.SI', "UMS +2.6% Monday (RSI 47).", "Catch-up with US chips", "US semis fell 2.9% Monday night", (-10,3,12), 'Medium', 'Pullback'),
 ('5DD.SI', "Micro-Mechanics flat (RSI 50).", "Results", "Thin trading", (-8,3,10), 'Medium', 'Range'),
 ('E28.SI', "Frencken +3.9% (RSI 49).", "Rebound", "Flat revenue", (-9,2.5,10), 'Medium', 'Base building'),
 ('AWX.SI', "AEM +5.8% Monday from deeply oversold (RSI 31).", "Washout bounce", "More downgrades; lawsuit", (-15,3,15), 'Speculative', 'Oversold bounce'),
]
P[('intraday','ai','US')] = [
 ('ORCL', "Beat after Monday's close; ~+3.6% after hours.", "Post-results follow-through", "Cash-burn worries fade the gap", (-5,1,7), 'Medium', 'Post-results'),
 ('MU', "Reversed from +6.6% to -2.3% Monday; results Thursday.", "Run-up into results", "AI funding headlines", (-6,0.3,6), 'Medium', 'Into results'),
 ('AVGO', "Faded from +4.4% to -0.8% Monday.", "Oracle read-across", "Chip selling", (-5,0.3,5), 'Medium', 'Leader'),
 ('NVDA', "Little changed early Monday; semis -2.9% by the close.", "Oracle read-across", "Probe and export headlines before Dec 17", (-6,0,5), 'Speculative', 'Event risk'),
 ('CRWV', "-15% in five days on the Nscale pause; Oracle's backlog is a read-across for GPU clouds.", "Oracle read-across", "More AI funding news", (-9,0,9), 'Speculative', 'Washout watch'),
]
P[('intraday','ai','SGX')] = [
 ('558.SI', "+2.6% Monday; US semis -2.9% overnight.", "Next session", "Follows US chips lower", (-3.5,-0.3,3), 'Medium', 'Range'),
 ('V03.SI', "+2.3% Monday.", "Next session", "Small range", (-2,0.1,2), 'Medium', 'Defensive'),
 ('5DD.SI', "Flat.", "Next session", "Thin trading", (-3,0,3), 'Medium', 'Range'),
 ('E28.SI', "+3.9% Monday.", "Next session", "Profit-taking", (-3.5,-0.2,3), 'Speculative', 'Range'),
 ('AWX.SI', "+5.8% Monday after -24% in five days.", "Next session: follow-through", "US chip selling", (-6,0,6), 'Speculative', 'Bounce'),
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
 ('Q0F.SI', "IHH runs hospitals across Asia; analysts see 39% upside at about 26x earnings. Still sliding (-0.9% Monday on 2.4x volume).", "Q4 results (Feb)", "Currency swings", (-12,10,24), 'Medium', 'Regional leader'),
 ('H02.SI', "Haw Par (Tiger Balm) trades near 10x earnings with a large cash and investment pile; 33% off its high.", "Results (Feb)", "Revenue down 8%", (-12,7,17), 'Medium', 'Value'),
 ('C2PU.SI', "Parkway Life REIT: hospital leases, 7% off its high; +1.3% Monday after +2.3% Friday.", "Dividend; rent reviews", "Rates rise further", (-10,6,15), 'Medium', 'Defensive income'),
 ('AP4.SI', "Riverstone: about 13.5x earnings with 27% analyst upside; new CEO since Dec 1. +1.4% Monday.", "New CEO's plans", "Glove price competition", (-15,8,22), 'Medium', 'Value'),
 ('BSL.SI', "Raffles Medical: Singapore hospital group, 24% off its high, 30% analyst upside.", "Results (Feb)", "Shrinking revenue (-7%)", (-10,7,17), 'Medium', 'Recovery'),
]
P[('swing','hc','US')] = [
 ('LLY', "Defensive leader, 5% off its high (RSI 56).", "Orforglipron news", "Broad selling", (-8,3,10), 'High', 'Defensive'),
 ('REGN', "Regeneron 2% off a record (RSI 77), +8.5% in a month; about 14x forward earnings.", "Pipeline news", "Above the average analyst target", (-9,2.5,9), 'Medium', 'Relative strength'),
 ('ABBV', "AbbVie 3% off its high with low swings (1.4% a day); about 18x forward earnings.", "Defensive rotation", "Drug-price policy", (-7,2.5,8), 'Medium', 'Defensive'),
 ('VRTX', "Vertex 8% off its high (RSI 52), steady.", "Pipeline news", "Valuation", (-7,3,9), 'Medium', 'Steady'),
 ('INSM', "Sanofi agreed to pay $175 cash; the stock was $170.16 Friday, a 2.8% gap. Close expected H1 2027.", "Deal approvals", "Deal breaks (falls back toward ~$120)", (-30,1.5,5), 'Medium', 'Merger arbitrage'),
]
P[('intraday','hc','US')] = [
 ('LLY', "Steady; health care -0.6% Monday, better than the market.", "Defensive bid", "Small range", (-2.5,0.2,2.5), 'High', 'Defensive'),
 ('ABBV', "Low swings, near its high.", "Defensive bid", "Small range", (-2,0.1,2), 'Medium', 'Defensive'),
 ('MRK', "Low swings (1.8% a day).", "Defensive bid", "Small range", (-2,0.1,2), 'Medium', 'Defensive'),
 ('INSM', "Trades under the $175 cash offer.", "Spread narrows", "Deal risk", (-1,0.1,1), 'High', 'Merger arbitrage'),
 ('VKTX', "Viking pulled back after a +34% month (RSI 76).", "Dip buying", "More profit-taking", (-6,0,6), 'Speculative', 'Momentum pullback'),
]
P[('swing','hc','SGX')] = [
 ('C2PU.SI', "Parkway Life REIT +1.3% Monday (RSI 56).", "Defensive bid", "Rates", (-4,2,6), 'Medium', 'Defensive'),
 ('H02.SI', "Haw Par +0.7% (RSI 56); cash-rich.", "Support", "Low growth", (-5,2,6), 'Medium', 'Value'),
 ('BSL.SI', "Raffles Medical +0.6% (RSI 41).", "Support", "Low volume", (-5,2,6), 'Medium', 'Range'),
 ('Q0F.SI', "IHH deeply oversold after a steady slide.", "Results", "Ringgit swings", (-6,3,9), 'Medium', 'Oversold'),
 ('AP4.SI', "Riverstone +1.4% (RSI 37).", "New CEO's plans", "Glove prices", (-8,3,10), 'Medium', 'Oversold'),
]
P[('intraday','hc','SGX')] = [
 ('C2PU.SI', "+1.3% Monday.", "Next session", "Profit-taking", (-1.5,0,1.5), 'Medium', 'Defensive'),
 ('Q0F.SI', "-0.9% on 2.4x volume; deeply oversold.", "Next session: bounce", "More selling", (-2,0.2,2), 'Medium', 'Bounce watch'),
 ('H02.SI', "+0.7%.", "Next session", "Small range", (-1.5,0,1.5), 'Medium', 'Range'),
 ('BSL.SI', "+0.6%.", "Next session", "Small range", (-1.5,0,1.5), 'Medium', 'Range'),
 ('AP4.SI', "+1.4%.", "Next session", "Small range", (-2.5,0,2.5), 'Medium', 'Range'),
]

# ---------- Finance ----------
P[('long','fin','US')] = [
 ('JPM', "Best-run US bank at about 12x forward earnings, 17% off its high (Friday). Fell again Monday (about -2% to -3%) on rate and default worries; the entry case is valuation, not timing.", "Q4 results Jan 14", "Weak jobs data turns into credit losses", (-16,8,22), 'High', 'Core holding'),
 ('V', "Visa: steady growth (+13%), 2% off its high. No crypto or AI exposure.", "Holiday spending", "Card-fee regulation", (-12,6,18), 'High', 'Defensive growth'),
 ('GS', "About 11x forward earnings, 31% off its high; leads the big tech IPOs and deals (Anthropic coverage started Dec 14 at Buy).",
  "Deal fees; Q4 results Jan 19", "Market swings hit deals; IPO window narrowing", (-24,9,28), 'Medium', 'Cyclical value'),
 ('NU', "Nubank: revenue +34% at about 12x forward earnings, 33% off its high.", "Q4 results (Feb)", "Brazil credit; strong dollar", (-30,13,45), 'Medium', 'Growth at a discount'),
 ('SE', "Sea: revenue +43%; $1B buyback. About 15.5x forward earnings, 49% off its high, 75% analyst upside.",
  "Q4 results (Mar)", "Credit costs at Monee; competition", (-30,15,50), 'Medium', 'Oversold growth'),
]
P[('long','fin','SGX')] = [
 ('D05.SI', "DBS S$62.39 (+0.4% Monday, most traded by value), 21% off its high (RSI 22); 81-cent quarterly dividend. Selling was about rates and margins, not credit.",
  "Q4 results (Feb)", "Stronger SGD; slower loan growth; deposit costs", (-10,9,18), 'High', 'Income leader on sale'),
 ('O39.SI', "OCBC +0.7% Monday (RSI 28); the only local bank to beat in Q3 and it raised loan-growth guidance.",
  "Q4 results (Feb)", "Margin squeeze", (-10,8,16), 'Medium', 'Income'),
 ('U11.SI', "UOB +1.4% Monday on 1.6x volume after cutting margin guidance below 1.75%; 24% off its high.", "Fee recovery", "More credit provisions", (-12,7,17), 'Medium', 'Oversold income'),
 ('S68.SI', "SGX +1.2% Monday, 20% off its high; busy, volatile markets lift its volumes.", "Monthly volume data", "Valuation (24x earnings); Nasdaq competition", (-12,8,18), 'Medium', 'Volatility winner'),
 ('AIY.SI', "iFAST: fintech platform, revenue +23%, 35% off its high with 60% analyst upside.", "HK pension business", "Market-driven volumes", (-18,13,36), 'Medium', 'Growth'),
]
P[('swing','fin','US')] = [
 ('V', "Visa 2% off its high (RSI 72); no AI or crypto exposure.", "Holiday spending data; retail sales Wed", "Broad selling", (-7,2.5,7), 'High', 'Steady'),
 ('MA', "Mastercard 2% off its high (RSI 70).", "Holiday spending data; retail sales Wed", "Broad selling", (-7,2.5,7), 'High', 'Steady'),
 ('JPM', "JPMorgan -12% in a month before Monday's further drop.", "Oversold bounce; results Jan 14", "Weak data; risk-off", (-9,2.5,9), 'Medium', 'Oversold quality'),
 ('IBKR', "Interactive Brokers +2.8% in five days; volatile markets lift trading.", "Monthly client metrics", "Market swings", (-11,3,12), 'Medium', 'Volatility winner'),
 ('SCHW', "Schwab: higher rates lift its interest income; RSI 51, low swings.", "Monthly client metrics", "Market swings", (-8,3,9), 'Medium', 'Rate winner'),
]
P[('swing','fin','SGX')] = [
 ('D05.SI', "DBS +0.4% Monday after -4.2% Friday (RSI 22).", "Oversold bounce; dividend support", "Margin worries", (-5,3.5,8), 'High', 'Oversold income'),
 ('O39.SI', "OCBC +0.7% (RSI 28).", "Oversold bounce", "Margin squeeze", (-5,3,8), 'Medium', 'Oversold rebound'),
 ('U11.SI', "UOB +1.4% (RSI 39).", "Rebound", "Further downgrades", (-6,3,8), 'Medium', 'Oversold rebound'),
 ('S68.SI', "SGX +1.2% (RSI 60).", "Volume data", "Valuation", (-6,3,9), 'Medium', 'Pullback'),
 ('AIY.SI', "iFAST +1.4% (RSI 45).", "Rebound", "Market-driven volumes", (-8,3,12), 'Medium', 'Oversold growth'),
]
P[('intraday','fin','US')] = [
 ('V', "Near a record; defensive.", "Defensive bid", "Small range", (-2,0.1,2), 'High', 'Defensive'),
 ('MA', "Near a record; defensive.", "Defensive bid", "Small range", (-2,0.1,2), 'High', 'Defensive'),
 ('JPM', "Banks led Monday's drop; S&P back in correction.", "Oversold bounce", "More selling", (-2.5,0,2.5), 'Medium', 'Bounce watch'),
 ('GS', "Banks fell Monday; IPO and deal fees in focus with Anthropic coverage.", "Bounce", "Risk-off", (-3,0,3), 'Medium', 'Bounce watch'),
 ('COIN', "Bitcoin ~$46.3K, -3% in 24 hours.", "Crypto bounce", "Bitcoin keeps falling", (-7,-0.5,6), 'Speculative', 'Reversal risk'),
]
P[('intraday','fin','SGX')] = [
 ('D05.SI', "+0.4% Monday (RSI 22); US banks fell overnight.", "Next session", "Selling resumes", (-2,0,2), 'High', 'Range'),
 ('O39.SI', "+0.7% Monday.", "Next session", "US bank selling", (-2,0,2), 'Medium', 'Range'),
 ('U11.SI', "+1.4% Monday.", "Next session", "Margin worries", (-2,0,2), 'Medium', 'Range'),
 ('S68.SI', "+1.2%.", "Next session", "Small range", (-2,0.1,2), 'Medium', 'Range'),
 ('AIY.SI', "+1.4%.", "Next session", "Risk-off", (-3,0,3), 'Medium', 'Range'),
]

# IPO tab (6-month view), all markets
P[('ipo','all','US')] = [
 ('SPCX', "SpaceX $144.86 Friday (~$144.95 Monday per Vistap), about 7% above its $135 IPO price and 32% under its high; held up after its main lock-up ended Dec 8.",
  "Starship progress; Colossus 3 data centre; orbital data-centre plans", "Valuation; heavy capex; AI funding scare", (-35,10,45), 'Medium', 'Mega-cap IPO'),
 ('CHYM', "Chime (IPO $27) about 25% above its IPO price, 8% off its high (RSI 66).",
  "Member growth", "Fintech credit cycle; weak jobs data", (-20,7,25), 'Medium', 'Post-IPO uptrend'),
 ('OIG', "Orion180 Insurance (IPO $12) at $9.91: revenue +58%, about 13x forward earnings, 54% analyst upside; little AI or crypto exposure.",
  "Q4 results; storm season off", "Catastrophe losses; small float", (-25,12,38), 'Medium', 'Below IPO price'),
 ('ASBH', "American Savings Bank (IPO $16) up about 18% since listing with low swings for a new stock (RSI 40).",
  "Q4 results", "Bank-sector selling", (-14,5,15), 'Medium', 'Steady post-IPO'),
 ('LYCA', "Lycia Therapeutics (IPO $18) at a record $43.24 (+6% Friday on ~10x volume); +38% in a month.",
  "Pipeline updates", "Extended (RSI 72)", (-38,4,40), 'Speculative', 'Post-IPO momentum'),
]

# ---------- Power & grid (data-center power) ----------
P[('long','pwr','US')] = [
 ('GEV', "GE Vernova: gas turbines and grid gear sold out for years, revenue +27%. 42% off its high with 64% analyst upside; bounced early Monday after the Nscale-pause slide.", "Q4 results Jan 27", "AI-funding doubts; valuation (26x)", (-28,13,40), 'High', 'Quality at a discount'),
 ('CEG', "Constellation beat Q3 and raised 2026 guidance; 40% off its high at about 17x forward earnings. Nuclear power is sold on long contracts.", "New long-term power deals", "Data-centre politics; PJM rules", (-22,12,32), 'High', 'Beat and raise'),
 ('PWR', "Quanta builds the grid: revenue +57%; 24% off its high. Grid work is less tied to any one AI customer.", "Utility capex plans", "Valuation (27x)", (-25,10,32), 'Medium', 'Grid builder'),
 ('ETN', "Eaton: electrical gear for data centres and utilities, 30% off its high at about 19.5x forward earnings.", "Q4 results Feb 2", "Data-centre orders slowing", (-22,11,30), 'Medium', 'Quality at a discount'),
 ('VST', "Vistra about 13x forward earnings with 57% analyst upside. Sells power, not data-centre buildings; utilities were Monday's best sector.", "Power deals", "Power prices", (-25,12,36), 'Medium', 'Value'),
]
P[('long','pwr','SGX')] = [
 ('U96.SI', "Sembcorp +3.9% Monday to S$6.07 on 2.6x volume, the top STI gainer, after Friday's JPMorgan upgrade (target S$6.70); about 9.5x earnings.", "New contracts", "Power prices; 10% below target already", (-12,9,20), 'High', 'Upgraded value'),
 ('BN4.SI', "Keppel: power, data centres and asset management, about 14x earnings with 41% analyst upside; +1.9% Monday.", "M1 deal terms; asset sales", "Execution", (-14,10,25), 'Medium', 'Value'),
 ('DCRU.SI', "Digital Core REIT: US data-centre REIT, about 9x earnings with 61% analyst upside.", "Leasing news", "US data-centre funding scare; Fed hikes", (-18,9,26), 'Medium', 'Deep value'),
 ('AJBU.SI', "Keppel DC REIT: data-centre rents, 16% off its high; +1% Monday.", "Dividend", "Rates", (-10,7,17), 'Medium', 'Income'),
 ('544.SI', "CSE Global: electrification and data-centre work, about 9.5x earnings, 55% off its high; +4.5% Monday but leaves the iEdge Next 50 on Dec 28.", "New orders", "Index-exit selling; small and volatile", (-30,10,45), 'Speculative', 'Recovery'),
]
P[('swing','pwr','US')] = [
 ('NRG', "NRG about 10x forward earnings (RSI 60); 60% analyst upside.", "Power deals", "Power prices", (-13,4,15), 'Medium', 'Trend'),
 ('PWR', "Quanta 2% down in a month while the AI-power group fell harder (RSI 56).", "Utility orders", "Valuation", (-11,3,12), 'Medium', 'Relative strength'),
 ('TLN', "Talen +26% in three months (RSI 58); about 11x forward earnings.", "Capacity deals", "Data-centre politics", (-14,3,15), 'Medium', 'Pullback'),
 ('NEE', "NextEra: lowest swings in the group (1.2% a day); RSI 36. Utilities led Monday (+0.8%).", "Defensive rotation", "Rates stay high", (-6,2,7), 'Medium', 'Oversold defensive'),
 ('CEG', "Constellation RSI 44 after -9% in five days.", "Power deals", "Data-centre politics", (-12,3,13), 'Medium', 'Oversold'),
]
P[('swing','pwr','SGX')] = [
 ('U96.SI', "Sembcorp +5.7% in five days on heavy volume (RSI 68).", "Target S$6.70", "Profit-taking", (-6,3,8), 'High', 'Upgrade momentum'),
 ('BN4.SI', "Keppel +1.9% Monday (RSI 52).", "Deal details; asset sales", "Execution", (-7,3,10), 'Medium', 'Rebound'),
 ('AJBU.SI', "Keppel DC REIT +1% (RSI 42).", "Oversold bounce", "Rates", (-5,2,6), 'Medium', 'Oversold'),
 ('DCRU.SI', "Digital Core REIT +1.2% (RSI 41).", "Support", "US data-centre worries", (-9,2,8), 'Medium', 'Range'),
 ('544.SI', "CSE Global +4.5% Monday (RSI 56); index exit Dec 28.", "New orders", "Index-exit selling", (-15,1,14), 'Speculative', 'Base building'),
]
P[('intraday','pwr','US')] = [
 ('NEE', "Utilities were Monday's best sector.", "Defensive bid", "Rates", (-1.5,0.2,1.5), 'Medium', 'Defensive'),
 ('GEV', "-12.7% in five days to Friday; jumped ~4% at Monday's open.", "Oracle capex read-across", "More AI-power selling", (-5,0.3,5), 'Medium', 'Bounce watch'),
 ('CEG', "-9% in five days.", "Bounce", "AI power selling", (-4,0,4), 'Medium', 'Range'),
 ('VST', "-4.7% Friday on 1.5x volume.", "Bounce", "AI power selling", (-4,0,4), 'Medium', 'Range'),
 ('BE', "Bloom Energy -18% in five days; 9% daily swings.", "Oracle capex read-across", "More AI-power selling", (-10,0,10), 'Speculative', 'Washout watch'),
]
P[('intraday','pwr','SGX')] = [
 ('U96.SI', "+3.9% Monday, top STI gainer.", "Next session: follow-through", "Profit-taking", (-2,0.2,2), 'Medium', 'Momentum'),
 ('AJBU.SI', "+1%.", "Next session", "Rate worries for REITs", (-1.2,0.1,1.2), 'Medium', 'Range'),
 ('DCRU.SI', "+1.2%.", "Next session", "US data-centre selling", (-2.5,0,2), 'Medium', 'Range'),
 ('BN4.SI', "+1.9%.", "Next session", "Trend down", (-2,0,2), 'Medium', 'Range'),
 ('544.SI', "+4.5%; leaving the Next 50.", "Next session", "Index selling", (-4,-0.3,4), 'Speculative', 'Range'),
]

# ---------- Defence & industrials ----------
P[('long','def','US')] = [
 ('GE', "GE Aerospace: jet-engine services boom, revenue +16%, 9% off its high. Cheaper jet fuel helps airline customers.", "Q4 results Jan 21", "Valuation (37x)", (-16,10,26), 'High', 'Quality'),
 ('RTX', "RTX: missiles and engines, revenue +11%, steady; 11% analyst upside. Tanker attacks near Hormuz keep air-defence demand high.", "Q4 results Jan 26", "Engine issues; Mideast easing", (-12,9,23), 'High', 'Core defence'),
 ('HWM', "Howmet: jet-engine parts, revenue +29%; 20% off its high with 26% analyst upside.", "Aerospace build rates", "Valuation (35x)", (-20,12,32), 'Medium', 'Growth at a discount'),
 ('LHX', "L3Harris: space and missile sensors, 30% off its high, 24% analyst upside.", "Golden Dome contracts", "Budget fights", (-15,12,30), 'Medium', 'Value'),
 ('AVAV', "AeroVironment +30% in five days after a beat and raise: backlog $2.0B (+80%). Still 65% off its high.", "Drone and counter-drone orders", "Volatile; growth must catch up", (-32,12,45), 'Speculative', 'Turnaround confirmed'),
]
P[('long','def','SGX')] = [
 ('S63.SI', "ST Engineering: record S$37.7B order book and nine-month revenue +10%; 21% off its high with 27% analyst upside; +1.9% Monday.", "Contract wins; FY results (Feb)", "Valuation (23x)", (-12,12,26), 'High', 'Quality on a dip'),
 ('BS6.SI', "Yangzijiang Shipbuilding: about 7.4x earnings, revenue +36%; 16% off its high. Reported ~US$3B CMA CGM order for 12 LNG-fuelled boxships (Dec 4).", "New ship orders", "US port fees on Chinese ships; tariffs", (-18,13,32), 'Medium', 'Value'),
 ('S59.SI', "SIA Engineering: aircraft maintenance, 25% off its high, 34% analyst upside.", "Air travel", "Revenue falling (-11%)", (-10,10,24), 'Medium', 'Recovery'),
 ('C52.SI', "ComfortDelGro +2.6% Monday after Friday's unexplained -4.9%; about 13x earnings.", "Overseas contracts", "Slow growth", (-10,7,16), 'Medium', 'Steady'),
 ('H22.SI', "Hong Leong Asia: engines and building materials at about 7x earnings, 56% off its high; +3.6% Monday.", "Results (Feb)", "China demand; no floor yet", (-28,14,50), 'Speculative', 'Deep value'),
]
P[('swing','def','US')] = [
 ('GD', "General Dynamics 6% off its high (RSI 78); subs and Gulfstream jets.", "Defence budget; jet deliveries", "Overbought", (-6,2.5,8), 'Medium', 'Trend'),
 ('RTX', "RTX RSI 83, low swings (1.2% a day).", "Air-defence orders", "Overbought", (-6,2,7), 'Medium', 'Steady'),
 ('LMT', "Lockheed RSI 70, low swings.", "Defensive rotation", "F-35 issues", (-6,2.5,8), 'Medium', 'Rotation'),
 ('HWM', "Howmet +5.5% Friday on 1.3x volume (RSI 68).", "Aerospace build rates", "Profit-taking", (-9,3,10), 'Medium', 'Momentum'),
 ('AVAV', "+30% in five days on results (RSI 81); big gaps often consolidate.", "Target upgrades", "Gap fills", (-20,3,20), 'Speculative', 'Post-results'),
]
P[('swing','def','SGX')] = [
 ('S63.SI', "ST Engineering +1.9% Monday (RSI 67).", "Contract wins", "Holder selling", (-6,4,10), 'Medium', 'Trend'),
 ('BS6.SI', "Yangzijiang +3.5% in five days (RSI 63).", "Orders", "Trade fees", (-8,4,12), 'Medium', 'Momentum'),
 ('S59.SI', "SIA Engineering +1.1% Monday (RSI 50).", "Air travel; cheaper fuel", "Slow growth", (-6,2.5,7), 'Medium', 'Recovery'),
 ('C52.SI', "ComfortDelGro +2.6% Monday (RSI 48).", "Rebound", "Unexplained selling", (-6,2,6), 'Medium', 'Rebound'),
 ('H22.SI', "Hong Leong Asia +3.6% (RSI 41).", "Bounce", "China demand", (-12,3,14), 'Speculative', 'Base building'),
]
P[('intraday','def','US')] = [
 ('LMT', "Near its high; defence is a hiding place.", "Defensive bid", "Small range", (-2,0.1,2), 'Medium', 'Defensive'),
 ('NOC', "Low swings.", "Defensive bid", "Small range", (-2,0.1,2), 'Medium', 'Defensive'),
 ('RTX', "Low swings; Iran struck another tanker Monday.", "Defensive bid", "Small range", (-2,0.1,2), 'High', 'Defensive'),
 ('HWM', "+5.5% Friday.", "Follow-through", "Fade", (-3,0.2,3), 'Medium', 'Momentum'),
 ('AVAV', "+30% in five days.", "Upgrades", "Profit-taking", (-9,-0.5,8), 'Speculative', 'Post-results'),
]
P[('intraday','def','SGX')] = [
 ('S63.SI', "+1.9%.", "Next session", "Small range", (-2,0,2), 'Medium', 'Range'),
 ('BS6.SI', "+0.9%.", "Next session", "Trade headlines", (-2.5,0,2.5), 'Medium', 'Range'),
 ('S59.SI', "+1.1%.", "Next session", "Small range", (-1.5,0.1,1.5), 'Medium', 'Range'),
 ('C52.SI', "+2.6% after Friday's drop.", "Next session", "Selling resumes", (-2,0.1,2), 'Medium', 'Rebound'),
 ('H22.SI', "+3.6%.", "Next session", "Thin trading", (-3,0,3), 'Speculative', 'Range'),
]

# ---------- Energy (oil and gas) ----------
P[('long','nrg','US')] = [
 ('LNG', "Cheniere: US gas exports on long contracts, so less tied to crude; joins the S&P 500 before the Dec 21 open. 6% off its high.", "S&P 500 inclusion; new export capacity", "Gas price swings", (-15,7,20), 'High', 'Steady'),
 ('XOM', "Exxon: steady cash flow, about 12x earnings, 21% analyst upside after -5.3% Friday. Oil steadied Monday (WTI $77.52) as Iran hit another tanker.", "Buybacks", "Oil keeps falling if Mideast risk eases", (-17,6,20), 'Medium', 'Core energy'),
 ('CVX', "Chevron: revenue +35%, about 12x earnings, 16% off its high after -5.6% Friday.", "Hess integration; buybacks", "Oil keeps falling if Mideast risk eases", (-18,6,22), 'Medium', 'Core energy'),
 ('EOG', "EOG: about 8x earnings, revenue +43%, 15% off its high.", "Buybacks", "Oil price drop", (-20,6,22), 'Medium', 'Value'),
 ('FANG', "Diamondback: low-cost Permian producer at about 8x earnings, 39% analyst upside.", "Buybacks", "Oil price drop", (-24,8,30), 'Speculative', 'Value, oil-sensitive'),
]
P[('long','nrg','SGX')] = [
 ('BN4.SI', "Keppel: energy infrastructure, data centres and asset management at about 14x earnings; 41% analyst upside.", "Asset sales; M1 deal terms", "Execution", (-13,10,22), 'Medium', 'Value'),
 ('5E2.SI', "Seatrium S$1.30 (RSI 37), -29% in a month; JPMorgan upgraded to Neutral (Dec 8) and it won a TenneT charter for two jack-ups (Dec 11). About 9x earnings, 74% analyst upside.", "New orders; offshore wind work", "Lower oil slows rig orders; contract delays", (-24,8,30), 'Speculative', 'Recovery attempt'),
 ('RE4.SI', "Geo Energy S$0.43 (+3.6% Monday); joins the iEdge Next 50 on Dec 28. About 6.6x earnings, 94% analyst upside.", "Index buying; firm coal prices", "Indonesian policy risk; volatile", (-35,7,40), 'Speculative', 'Index add'),
 ('5LY.SI', "Marco Polo Marine S$0.097 after a profit warning; about 10x earnings.", "FY results", "Profit falling; thin trading", (-30,3,30), 'Speculative', 'Broken growth'),
 ('5WH.SI', "Rex International in a long downtrend (-78% from its high). No setup.", "None", "Further losses", (-32,-6,20), 'Speculative', 'Avoid'),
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
 ('XOM', "Oil steady Monday after Friday's -6%.", "Bounce", "Oil keeps falling", (-2.5,0.1,2.5), 'Medium', 'Bounce watch'),
 ('CVX', "Oil steady Monday.", "Bounce", "Oil keeps falling", (-2.5,0.1,2.5), 'Medium', 'Bounce watch'),
 ('PSX', "Lower crude helps refining margins.", "Refining bid", "Fuel demand", (-2.5,0.1,2.5), 'Medium', 'Range'),
 ('HAL', "-8% Friday on 2x volume (RSI 34).", "Washout bounce", "Oil keeps falling", (-5,0,5), 'Speculative', 'Washout watch'),
]
P[('swing','nrg','SGX')] = [
 ('RE4.SI', "Geo Energy +3.6% Monday; Next 50 inclusion Dec 28.", "Index buying", "Gives back after inclusion", (-15,4,18), 'Speculative', 'Index add'),
 ('BN4.SI', "Keppel +1.9% (RSI 52).", "Deal details", "Execution", (-7,3,10), 'Medium', 'Rebound'),
 ('5E2.SI', "Seatrium +1.6% Monday (RSI 37); new TenneT charter.", "Oversold bounce; orders", "Oil falls further", (-12,4,14), 'Speculative', 'Oversold bounce'),
 ('5LY.SI', "Marco Polo Marine +1% (RSI 58).", "Results detail", "More selling", (-15,2,15), 'Speculative', 'Post-warning'),
 ('5WH.SI', "Rex International: penny stock, no setup.", "None", "Further losses", (-12,-2,8), 'Speculative', 'Avoid'),
]
P[('intraday','nrg','SGX')] = [
 ('RE4.SI', "+3.6% on the index news.", "Next session", "Volatile", (-6,0,6), 'Speculative', 'Index add'),
 ('BN4.SI', "+1.9%.", "Next session", "Trend down", (-2,0,2), 'Medium', 'Range'),
 ('5E2.SI', "+1.6%.", "Next session", "Oil weakness", (-4,0,4), 'Speculative', 'Range'),
 ('5LY.SI', "+1%.", "Next session", "Thin trading", (-5,0,5), 'Speculative', 'Range'),
 ('5WH.SI', "Penny stock in a downtrend; avoid.", "None", "Further losses", (-5,-1,4), 'Speculative', 'Avoid'),
]

IPO_LIST = [
 # sym, name, ipo_date, ipo_price, sector, status
 ('ANT','Anthropic (Nasdaq: ANT; priced $83; ~$123.21 on Dec 14 per Vistap; up to 303M insider shares unlock Dec 15, next release Jan 5; Morgan Stanley Overweight $175, Goldman Buy $164; not in our price feed)','2026-11-19',83.00,'ai','Listed'),
 ('RGNA','RegenLab USA (Nasdaq; 2.5M shares at $6-8; ~$18M; StoneX; the only deal on the Renaissance calendar this week, date TBA)','2026-12-14',None,'hc','Expected'),
 ('TRCX','Tracx Logis (terms filed: $18-22, 1.0M shares, ~$20M, Nasdaq; not scheduled)','2026-12-07',None,'ai','Filed'),
 ('YHTE','Primagrove (terms filed: $4-6, 6.3M shares, ~$31M, Nasdaq; Renaissance shows nothing set to price after this week)','2026-12-21',None,'fin','Filed'),
 ('RACV','Research Alliance Corp. V (SPAC; $10; Leerink; +3% day one, $10.42 on Dec 9)','2026-12-02',10.00,'hc','Listed'),
 ('FBLL','Football Manager SPAC (units at $10; ~$80M; Nasdaq; flat day one)','2026-12-04',10.00,'fin','Listed'),
 ('SBE','SB Energy (AI infrastructure; ~$5B on Nasdaq; filed, no terms; can launch any time per Renaissance)','2026-12-15',None,'pwr','Filed'),
 ('AGKO','Aggreko (power for AI infrastructure; ~$1.5B on NYSE; filed, no terms)','2026-12-15',None,'pwr','Filed'),
 ('WELA','Wella (beauty; ~$500M on NYSE; filed, no terms)','2026-12-15',None,'hc','Filed'),
 ('TFP','TFP Group (specialty insurance MGA; ~$350M on NYSE; filed, no terms)','2026-12-15',None,'fin','Filed'),
 ('DODC','DayOne Data Centers (delayed on AI-buildout concerns; reportedly looking to early 2027 per Renaissance)','2027-01-15',None,'ai','Postponed'),
 ('NSCL','Nscale (IPO delayed to 2027 per Reuters; West Virginia build paused Dec 10, restart aimed for Q1 2027)','2027-01-15',None,'ai','Postponed'),
 ('ABGC','American Barrick Gold (Barrick gold carve-out; ~$6B on NYSE; refreshed financials week of Dec 7, not launched)','2026-12-01',None,'nrg','Filed'),
 ('CORE','Core Specialty (specialty P&C insurer; ~$250M on NYSE; not launched)','2026-12-01',None,'fin','Filed'),
 ('KACQ.U','Kartoon Studios Acquisition (SPAC; NYSE; 20M units at $10, cut 33% on Nov 23; scheduled, no date)','2026-12-01',10.00,'fin','Expected'),
 ('RZRA','Rezera ($11-13 range; ~$200M; postponed Nov 13)','2026-11-12',None,'hc','Postponed'),
 ('VVVV','vVardis (dental tech; NYSE; priced below range, -8% on day one)','2026-11-13',18.00,'hc','Listed'),
 ('WWB','Windward Bio (Nasdaq; priced at midpoint, +68% on day one)','2026-11-13',17.00,'hc','Listed'),
 ('AGLT','Agility Robotics (merger listing with Churchill Capital XI; holders approved Nov 2; close not confirmed)','2026-11-05',None,'ai','Expected'),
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
 ('SPCX','SpaceX (main lock-up ended Dec 8; ~$144.95 on Dec 14 per Vistap)','2026-06-12',135.00,'ai','Listed'),
 ('KLAR','Klarna','2025-09-10',40.00,'fin','Listed'),
 ('FIG','Figma','2025-07-31',33.00,'ai','Listed'),
 ('CHYM','Chime','2025-06-12',27.00,'fin','Listed'),
 ('CRCL','Circle','2025-06-05',31.00,'fin','Listed'),
 ('CRWV','CoreWeave','2025-03-28',40.00,'ai','Listed'),
]

SERENITY = {'NVDA','SPCX','AXTI','LITE','COHR','NBIS','MU','AVGO','AAOI','AEHR','GLW','SNDK','POET','IREN','TSEM','MRVL','AMD','ARM','INTC','TSM','CRDO','CRWV','ORCL','HOOD'}

# Dec 15 SGT run: x.com can't be fetched. trackserenity.com still shows "Updated Dec 6, 2026, 10:34 PM UTC". Newer posts come from the
# Bullpen.News source page (bullpen.news/source/423, read Dec 14 ~18:41 UTC; dates only, no times) and match Sotwe's listing.
# Posts shown as "3-11h ago" on that page are dated Dec 14 (UTC). Summaries are our own words; tickers are the tracker's tags.
X_POSTS = [
 ('2026-12-14','AGLT IAM', "Via tracker: says the rough market is punishing big order announcements, while Agility Robotics and Iambic have held up."),
 ('2026-12-14','RKLB VSAT', "Via tracker: reacts to Rocket Lab's reported $591M Flatellite order from Viasat."),
 ('2026-12-14','AAOI NVDA LITE COHR', "Via tracker: criticises AAOI's repeated at-the-market share sales and points to how NVDA, LITE and COHR financed growth instead."),
 ('2026-12-14','AXTI COHR AAOI', "Via tracker: argues AXT's substrate demand and pricing can keep rising into 2028; puts it near 14x annualised Q4 earnings."),
 ('2026-12-14','ANT NVDA', "Via tracker: discusses OpenAI's biotech and humanoid-robot acquisitions and the private funding behind them."),
 ('2026-12-14','LITE COHR MRVL', "Via tracker: makes the case for Sivers' laser capacity while lasers stay the bottleneck."),
 ('2026-12-14','SNDK TSLA', "Via tracker: expects component bottlenecks for humanoid robots and promises more research in 2027."),
 ('2026-12-12','GOOGL AMZN', "Via tracker: cites Musk on superintelligence by 2028 and expects an era of compute and component shortages."),
 ('2026-12-11','ANT', "Via tracker: rates OpenAI's newest model highly for financial research and ties the IPO mood to market conditions."),
 ('2026-12-10','MU', "Via tracker: argues memory prices may stay high longer than the market expects, citing long-term supply deals."),
 ('2026-12-09','AAOI', "Via tracker: summarises AAOI's conference remarks on demand and take-or-pay contracts, and lists what it must deliver for the stock to rise."),
 ('2026-12-09','SPCX AXTI', "Via tracker: cites a Bloomberg report that SpaceX looked at buying ATEX and ties it to his supply-bottleneck thesis."),
 ('2026-12-09','LITE COHR', "Via tracker: predicts hyperscalers will lock up more lower-power lasers."),
 ('2026-12-08','AXTI LITE', "Via tracker: says China's push on high-purity red phosphorus is a new constraint on the InP supply chain."),
 ('2026-12-07','AXTI', "Via tracker: predicts a gallium arsenide substrate squeeze that could hit optical programmes."),
 ('2026-12-07','MU', "Via tracker: lists price and supply trends for memory, hard drives, MLCCs, ABF substrates and CPUs."),
]

EVENTS = [
 ('2026-12-11','Energy','Oil -6%: WTI $77.20, Brent $84.77, lowest WTI since August', "US House voted to curb military action against Iran; Eisenkot replaced Netanyahu in Israel. Energy worst S&P sector (HAL -8%, XOM -5%)."),
 ('2026-12-11','Macro','S&P +0.3% to 7,066, Nasdaq +1.1%; week S&P -3.2%', "Chip index +4.2% (Broadcom +8.7%, Micron +6.6%); GPU clouds fell on the Nscale pause (IREN -12%, CoreWeave -7%)."),
 ('2026-12-11','SGX','STI -2.7% to 4,777 as banks slide 4-5%', "DBS -4.2%, OCBC -4.8%, UOB -4.0%, SGX -4.8% on Fed-hike and margin worries. Sembcorp +2.1% on a JPMorgan upgrade."),
 ('2026-12-14','SGX','STI +0.9% to 4,821.84; Sembcorp +3.9%, AEM +5.8%', "Banks bounced (UOB +1.9%, OCBC +0.8%, DBS +0.5%). Turnover S$1.6B. Geo Energy joins and CSE Global leaves the iEdge Next 50 from Dec 28."),
 ('2026-12-14','Macro','S&P -1.2% to 6,984.58, back in correction; Nasdaq -1.2%, Dow -1.0%', "Early ~1% gain reversed: banks (JPM ~-2% to -3%) and chips (semis -2.9%) led the drop; weak housing data. Utilities +0.8% best. VIX ~24.5; 10-yr 4.86%."),
 ('2026-12-14','Energy','Iran hits another tanker off Oman; WTI $77.52, Brent $84.78', "Hormuz still effectively shut; US asked shipowners to send more tankers through."),
 ('2026-12-14','AI','Oracle beats: adj. EPS $2.04, revenue $22.09B (+38%), cloud infrastructure +146%, backlog $638B', "Free cash flow -$24.4B on $30.8B capex; FY27 capex $90-95B kept. Shares ~+3.6% after hours."),
 ('2026-12-14','IPO','Wall Street starts Anthropic coverage', "Morgan Stanley Overweight $175, TD Cowen Buy $175, Goldman Buy $164, Cantor $160, RBC $154, Bernstein $140."),
 ('2026-12-15','IPO','Anthropic lock-up: up to 303M insider shares unlock', "About $27B of stock; next same-size release Jan 5."),
 ('2026-12-15','Macro','US PPI (Nov) and Empire State survey; Fed\'s Bowman to Senate Banking, Williams speaks', "Data 8:30am ET."),
 ('2026-12-15','IPO','RegenLab USA (RGNA) may price this week', "$6-8, ~$18M; the only US IPO on the calendar. Nothing set to price after this week."),
 ('2026-12-16','Macro','US retail sales, industrial production, flash PMIs; Jabil and Lennar results', "Data 8:30am ET; Lennar after the close."),
 ('2026-12-17','AI','Micron FQ1 results; Lutnick before Senate Banking on Nvidia export controls', "Consensus EPS ~$38.3 on revenue ~$62B. Also Accenture, Nike results; ECB and Bank of England decisions (both expected to hike)."),
 ('2026-12-17','SGX','Singapore November exports (NODX)', "October NODX was +79.8% y/y."),
 ('2026-12-18','Macro','Bank of Japan decision; December options expiry; Darden, Carnival results', ""),
 ('2026-12-21','Energy','Cheniere joins the S&P 500 before the open', "Roivant also joins."),
 ('2026-12-28','SGX','iEdge Singapore Next 50 changes take effect', "Geo Energy, Bumitama Agri and Hutchison Port Holdings Trust in; CSE Global, UltraGreen.ai and Top Glove out."),
 ('2027-01-27','Macro','Fed meeting', "FedWatch ~85% odds of another 25bp hike (Fed funds now 4.00-4.25%)."),
]
