# Analyst picks for 2026-12-15 SGT, run Wed Dec 16 (snapshot 2026-12-15 15:55 UTC: SGX = Tue Dec 15 near the close (16:55 SGT);
# US = Tue Dec 15 at 10:55am ET, about 85 minutes into the session). Tuesday's US close is described from news below, not from the feed.
# Fields: sym, thesis, catalyst, risk, (low, base, high) % expected move, conviction, setup
# Horizons: long = 12 months, swing = ~4 weeks, intraday = rest of session (US) / next session (SGX), ipo = 6 months.
# Tue Dec 15 US close (AP via Yahoo; Around Prague citing TradingNEWS/Kotak Neo/24/7 Wall St./Motley Fool; Motley Fool midday):
#   S&P 500 -1.30% to 6,893.46; Dow -1.62% to 47,713.51; Nasdaq -0.87% to 23,106.43; Russell 2000 -1.34% to 2,585.55.
#   Nov PPI headline -0.1% m/m on cheaper energy, but underlying prices kept rising ("hot PPI keeps hike alive" headline);
#   CME FedWatch ~80% odds of another quarter-point hike Jan 27 (Fed at 4.00-4.25%). 10-yr ~4.84%. VIX ~25.3. WTI ~$75.93 (-2%).
#   Gold +1%; bitcoin ~$45.1K (-2.7%). Oracle +9.5% to +9.9% (sources differ; ~$108) on its beat and upbeat guidance, but the rally faded
#   with the market. Nvidia -3.6% to ~$119.22, first close under $120 since May 2025: four senators asked Commerce to suspend China-bound
#   licences (letter Dec 14); Reuters says Nvidia halted four China-compliant chips; Lutnick testifies Thu Dec 17 9am ET.
#   AMD +1.8%, Broadcom +0.5%, Palantir +1.2%; Exxon -3.0%; Visa -2.7%; JPM -1.25%. Cloudflare ~+9.5% on an $8.6B AI deal (midday).
# SGX Tue Dec 15 (Business Times via Longbridge): STI -1.3% to 4,759.52 with the region (Kospi -2.4%, Nikkei -0.8%, Hang Seng -0.9%);
#   losers beat gainers 276-215; DBS -2.2% to S$61.03, OCBC -1.6% to S$24.60, UOB -1.7% to S$33.84; SATS +2.2% top STI gainer.
# Anthropic (ANT, not in our feed): closed $121.64 Fri Dec 11, fell ~2.6% early Dec 14 (GuruFocus); 303M shares unlocked Dec 15,
#   joins the Nasdaq-100 before the Dec 21 open (JPMorgan est. ~$12.7B index buying); next 303M unlock Jan 5.
P = {}

# ---------- AI & chips ----------
P[('long','ai','US')] = [
 ('AVGO', "Broadcom $352 Tuesday morning, +13% in five days after its beat: revenue +97%, Q1 AI-chip guide $26B. About 11.5x forward earnings, 27% off its high; held up Tuesday (+0.5% close) while Nvidia fell.",
  "Custom-chip ramps (OpenAI, Anthropic, Meta); Q1 results (Mar)", "AI funding stress at customers (Nscale pause); thinner margins", (-25,15,45), 'High', 'Leader, results confirmed'),
 ('TSM', "Makes almost every leading AI chip, whoever designs it. Revenue +51% at about 14x forward earnings; 34% off its high (RSI 39).",
  "Q4 results Jan 14", "Taiwan geopolitics; AI spending doubts", (-24,14,36), 'High', 'Core holding'),
 ('MU', "Memory is still the tightest part of AI servers: revenue +379% at about 3.7x forward earnings, 37% off its high. +15% in five days and +3.5% Tuesday morning into results.",
  "FQ1 results Thu Dec 17 (consensus EPS ~$38, revenue ~$62B); buybacks", "Memory pricing turns; sell-the-news after the run", (-45,14,55), 'Medium', 'Cycle leader, more risk'),
 ('ASML', "Only maker of the most advanced chip-printing machines; about 20x forward earnings, 35% off its high, 53% analyst upside.",
  "Q4 orders Jan 27", "Machine delays; China export rules", (-22,12,34), 'Medium', 'Quality'),
 ('ORCL', "Oracle jumped ~9.5% Tuesday to ~$108 after its beat: revenue +38%, cloud infrastructure +146%, backlog $638B. Still about 10x forward earnings and 57% off its high.",
  "Backlog turning into revenue; target raises", "Free cash flow -$24B a quarter; debt-funded capex", (-30,12,45), 'Medium', 'Results turned the tape'),
]
P[('long','ai','SGX')] = [
 ('V03.SI', "Venture: net cash, about 14x earnings, low swings; analysts see 39% upside. -1% Tuesday with the STI.",
  "Analyst upgrades", "Slow revenue growth (+7%)", (-12,11,25), 'High', 'Steady value'),
 ('5DD.SI', "Micro-Mechanics: revenue +45%, about 19x earnings, 41% off its high; +0.4% Tuesday on light volume.",
  "Q1 FY27 results", "Small and thinly traded", (-24,12,36), 'Medium', 'Growth at a discount'),
 ('558.SI', "UMS makes precision parts for chip-equipment makers: revenue +61%, about 15.5x earnings, 47% off its high; -2.5% Tuesday.",
  "Chip-equipment spending outlook", "Follows US equipment makers", (-32,11,44), 'Medium', 'Equipment supplier'),
 ('E28.SI', "Frencken builds modules for chip and medical equipment; about 13x earnings, 56% off its high; -2.5% Tuesday.",
  "Equipment recovery", "Flat revenue", (-26,10,36), 'Medium', 'Recovery'),
 ('AWX.SI', "AEM gave back 2.7% Tuesday to S$4.62 after Monday's +5.8%; -20% in five days on the Jefferies cut. Revenue doubled in Q3; about 12x earnings.",
  "Court filings; FY results (Feb)", "Cohu lawsuit; share loss to Advantest", (-45,6,50), 'Speculative', 'Downgraded, legal overhang'),
]
P[('swing','ai','US')] = [
 ('ORCL', "Post-results gap: ~+9.5% Tuesday on 1.4x volume by mid-morning, but it faded from the high with the market (RSI 47).",
  "Target raises after results", "Gap fills if cash-burn worries return", (-14,4,16), 'Medium', 'Post-results follow-through'),
 ('AVGO', "+13% in five days after its beat while the Nasdaq fell; RSI 70.",
  "Post-results target raises", "Overbought; AI funding headlines", (-12,3,14), 'Medium', 'Post-results strength'),
 ('MU', "Results Thu Dec 17 fall inside the window; +15% in five days (RSI 63).",
  "FQ1 results Dec 17; buybacks", "Sell-the-news after the run", (-22,3,22), 'Medium', 'Into results'),
 ('COHR', "Coherent +10% in five days, +16% in a month (RSI 68); laser shortage supports pricing.",
  "Optical orders; laser pricing", "AI hardware selling", (-16,3,16), 'Medium', 'Relative strength'),
 ('ANET', "Arista 11% off its high (RSI 67); network gear gains from custom AI clusters.",
  "Data-centre network orders", "AI hardware selling", (-14,3,14), 'Medium', 'Relative strength'),
]
P[('swing','ai','SGX')] = [
 ('V03.SI', "Venture -1% Tuesday (RSI 42) on 1.3x volume; least tied to AI hardware.", "Rebound", "Small range", (-5,2.5,7), 'High', 'Defensive'),
 ('5DD.SI', "Micro-Mechanics +0.4% (RSI 56).", "Results", "Thin trading", (-8,3,10), 'Medium', 'Range'),
 ('558.SI', "UMS -2.5% Tuesday (RSI 48).", "Catch-up with US chips", "Equipment makers weak", (-10,3,12), 'Medium', 'Pullback'),
 ('E28.SI', "Frencken -2.5% (RSI 52).", "Rebound", "Flat revenue", (-9,2.5,10), 'Medium', 'Base building'),
 ('AWX.SI', "AEM -2.7% Tuesday (RSI 33) after Monday's bounce.", "Washout bounce", "More downgrades; lawsuit", (-15,2,15), 'Speculative', 'Oversold bounce'),
]
P[('intraday','ai','US')] = [
 ('ORCL', "~+9.5% Tuesday on its beat; watch whether the gap holds.", "Follow-through buying", "Gap fades with the market", (-5,0.5,6), 'Medium', 'Post-results'),
 ('MU', "+3.5% Tuesday morning; results Thursday after the close.", "Run-up into results", "Profit-taking before the print", (-6,0.3,6), 'Medium', 'Into results'),
 ('AVGO', "Held up Tuesday (+0.5%) while Nvidia fell 3.6%.", "Relative strength", "Chip selling", (-5,0.3,5), 'Medium', 'Leader'),
 ('NVDA', "-3.6% to ~$119, a 19-month low (RSI 21); senators want China licences pulled; Lutnick testifies Thursday 9am ET.", "Oversold bounce", "Export-control and probe headlines", (-6,0,6), 'Speculative', 'Event risk'),
 ('ARM', "+5.7% Tuesday morning on low volume after -16% in a month.", "Bounce", "Fades with the market", (-7,0,7), 'Speculative', 'Bounce watch'),
]
P[('intraday','ai','SGX')] = [
 ('V03.SI', "-1% Tuesday.", "Next session", "Small range", (-2,0.1,2), 'Medium', 'Defensive'),
 ('558.SI', "-2.5% Tuesday; US chips mixed overnight (Nvidia -3.6%, AMD +1.8%).", "Next session", "Follows US equipment makers", (-3.5,0,3), 'Medium', 'Range'),
 ('5DD.SI', "+0.4%.", "Next session", "Thin trading", (-3,0,3), 'Medium', 'Range'),
 ('E28.SI', "-2.5%.", "Next session", "Profit-taking", (-3.5,0,3), 'Speculative', 'Range'),
 ('AWX.SI', "-2.7% after Monday's +5.8%.", "Next session", "US chip selling", (-6,0,6), 'Speculative', 'Bounce failed'),
]

# ---------- Health ----------
P[('long','hc','US')] = [
 ('LLY', "Obesity-drug leader: revenue +39%, 6.5% off its high; health care is a natural hiding place when rates rise. Little analyst upside left (13%), so the base case is modest.",
  "Orforglipron launch; Q4 results (Feb)", "Drug-price policy", (-16,8,25), 'High', 'Defensive growth'),
 ('MDGL', "Madrigal's liver drug Rezdiffra is growing fast (revenue +50%); 23% off its high with 49% analyst upside.",
  "Script data; EU rollout", "Competition from GLP-1 drugs", (-22,15,45), 'Medium', 'Growth'),
 ('VRTX', "Vertex: steady growth (+12%), 7% off its high, low swings (RSI 35).",
  "Pain-drug launch; kidney data", "Valuation (26x)", (-14,8,22), 'Medium', 'Steady growth'),
 ('MRK', "Merck: about 15x forward earnings, 13.5% off its high, 19% analyst upside; -2.6% Tuesday morning.",
  "Keytruda subcutaneous rollout", "Keytruda patent cliff (2028)", (-14,7,19), 'Medium', 'Value'),
 ('ARGX', "argenx 6% off its record after the EMPASSION Phase 3 win; revenue +52%.",
  "Target upgrades; filings for the new drug", "Overbought (RSI 71)", (-20,6,25), 'Medium', 'Growth leader'),
]
P[('long','hc','SGX')] = [
 ('Q0F.SI', "IHH runs hospitals across Asia; analysts see 38% upside at about 26x earnings. Deeply oversold (RSI 9) but still drifting.", "Q4 results (Feb)", "Currency swings", (-12,10,24), 'Medium', 'Regional leader'),
 ('H02.SI', "Haw Par (Tiger Balm) trades near 9.5x earnings with a large cash and investment pile; 33% off its high.", "Results (Feb)", "Revenue down 8%", (-12,7,17), 'Medium', 'Value'),
 ('C2PU.SI', "Parkway Life REIT: hospital leases, 6.5% off its high, low swings; flat Tuesday as the STI fell 1.3%.", "Dividend; rent reviews", "Rates rise further", (-10,6,15), 'Medium', 'Defensive income'),
 ('AP4.SI', "Riverstone: about 14x earnings with 26% analyst upside; new CEO since Dec 1. +1.4% Tuesday.", "New CEO's plans", "Glove price competition", (-15,8,22), 'Medium', 'Value'),
 ('BSL.SI', "Raffles Medical: Singapore hospital group, 24% off its high, 29% analyst upside.", "Results (Feb)", "Shrinking revenue (-7%)", (-10,7,17), 'Medium', 'Recovery'),
]
P[('swing','hc','US')] = [
 ('LLY', "Defensive leader, 6.5% off its high (RSI 37).", "Orforglipron news", "Broad selling", (-8,3,10), 'High', 'Defensive pullback'),
 ('REGN', "Regeneron 3.5% off a record (RSI 60), +7% in a month; about 14x forward earnings.", "Pipeline news", "Above the average analyst target", (-9,2,9), 'Medium', 'Relative strength'),
 ('ABBV', "AbbVie 6% off its high, low swings, now oversold (RSI 25); about 17.5x forward earnings.", "Defensive rotation", "Drug-price policy", (-7,3,9), 'Medium', 'Oversold defensive'),
 ('VRTX', "Vertex 7% off its high (RSI 35), steady.", "Pipeline news", "Valuation", (-7,3,9), 'Medium', 'Steady'),
 ('INSM', "Sanofi agreed to pay $175 cash; the stock is ~$170.4, a 2.7% gap. Close expected H1 2027.", "Deal approvals", "Deal breaks (falls back toward ~$120)", (-30,1.5,5), 'Medium', 'Merger arbitrage'),
]
P[('intraday','hc','US')] = [
 ('LLY', "Steady, low swings (1.6% a day).", "Defensive bid", "Small range", (-2.5,0.2,2.5), 'High', 'Defensive'),
 ('ABBV', "Oversold (RSI 25), low swings.", "Defensive bid", "Small range", (-2,0.2,2), 'Medium', 'Defensive'),
 ('INSM', "Trades under the $175 cash offer.", "Spread narrows", "Deal risk", (-1,0.1,1), 'High', 'Merger arbitrage'),
 ('VKTX', "Viking +32% in five days to near its high (RSI 74).", "Momentum", "Profit-taking", (-7,0,7), 'Speculative', 'Momentum'),
 ('PFE', "-4.3% Tuesday morning on full volume; no news found. About 9x forward earnings.", "Bounce", "Unknown seller keeps going", (-3,0,3), 'Speculative', 'Unexplained drop'),
]
P[('swing','hc','SGX')] = [
 ('C2PU.SI', "Parkway Life REIT flat Tuesday (RSI 52).", "Defensive bid", "Rates", (-4,2,6), 'Medium', 'Defensive'),
 ('H02.SI', "Haw Par -0.7% (RSI 51); cash-rich.", "Support", "Low growth", (-5,2,6), 'Medium', 'Value'),
 ('BSL.SI', "Raffles Medical +0.6% (RSI 37).", "Support", "Low volume", (-5,2,6), 'Medium', 'Range'),
 ('Q0F.SI', "IHH deeply oversold (RSI 9) after a steady slide.", "Results", "Ringgit swings", (-6,3,9), 'Medium', 'Oversold'),
 ('AP4.SI', "Riverstone +1.4% (RSI 34).", "New CEO's plans", "Glove prices", (-8,3,10), 'Medium', 'Oversold'),
]
P[('intraday','hc','SGX')] = [
 ('C2PU.SI', "Flat Tuesday while the STI fell.", "Next session", "Rate worries", (-1.5,0,1.5), 'Medium', 'Defensive'),
 ('Q0F.SI', "+0.9% on very light volume; deeply oversold.", "Next session: bounce", "More selling", (-2,0.2,2), 'Medium', 'Bounce watch'),
 ('H02.SI', "-0.7%.", "Next session", "Small range", (-1.5,0,1.5), 'Medium', 'Range'),
 ('BSL.SI', "+0.6%.", "Next session", "Small range", (-1.5,0,1.5), 'Medium', 'Range'),
 ('AP4.SI', "+1.4%.", "Next session", "Small range", (-2.5,0,2.5), 'Medium', 'Range'),
]

# ---------- Finance ----------
P[('long','fin','US')] = [
 ('JPM', "Best-run US bank at about 11x forward earnings, 20% off its high; -1.25% Tuesday, RSI 21. The entry case is valuation, not timing.", "Q4 results Jan 14", "Weak jobs data turns into credit losses; another Fed hike", (-16,8,22), 'High', 'Core holding'),
 ('V', "Visa: steady growth (+13%), 4% off its high. No crypto or AI exposure; -2.7% Tuesday.", "Holiday spending", "Card-fee regulation", (-12,6,18), 'High', 'Defensive growth'),
 ('GS', "About 10.5x forward earnings, 33% off its high; leads the big tech IPOs and deals (Anthropic coverage at Buy).",
  "Deal fees; Q4 results Jan 19", "Market swings hit deals; IPO window narrowing", (-24,9,28), 'Medium', 'Cyclical value'),
 ('NU', "Nubank: revenue +34% at about 12x forward earnings, 32% off its high; +1.2% Tuesday against the tape.", "Q4 results (Feb)", "Brazil credit; strong dollar", (-30,13,45), 'Medium', 'Growth at a discount'),
 ('SE', "Sea: revenue +43%; $1B buyback. About 15.5x forward earnings, 49% off its high, 76% analyst upside (RSI 70 on a base).",
  "Q4 results (Mar)", "Credit costs at Monee; competition", (-30,15,50), 'Medium', 'Oversold growth'),
]
P[('long','fin','SGX')] = [
 ('D05.SI', "DBS -2.2% Tuesday to S$61.03, 22% off its high (RSI 21); 81-cent quarterly dividend. Selling is about rates and margins, not credit.",
  "Q4 results (Feb)", "Stronger SGD; slower loan growth; deposit costs", (-10,9,18), 'High', 'Income leader on sale'),
 ('O39.SI', "OCBC -1.6% Tuesday to S$24.60 (RSI 28); the only local bank to beat in Q3 and it raised loan-growth guidance.",
  "Q4 results (Feb)", "Margin squeeze", (-10,8,16), 'Medium', 'Income'),
 ('U11.SI', "UOB -1.7% Tuesday to S$33.84 after cutting margin guidance below 1.75%; 25% off its high.", "Fee recovery", "More credit provisions", (-12,7,17), 'Medium', 'Oversold income'),
 ('S68.SI', "SGX 22% off its high; busy, volatile markets lift its volumes. -2.5% Tuesday.", "Monthly volume data", "Valuation (24x earnings); Nasdaq competition", (-12,8,18), 'Medium', 'Volatility winner'),
 ('AIY.SI', "iFAST: fintech platform, revenue +23%, 36% off its high with 62% analyst upside.", "HK pension business", "Market-driven volumes", (-18,13,36), 'Medium', 'Growth'),
]
P[('swing','fin','US')] = [
 ('MA', "Mastercard 4% off its high (RSI 50).", "Holiday spending data; retail sales Wed", "Broad selling", (-7,2.5,7), 'High', 'Steady'),
 ('V', "Visa 4% off its high after -2.7% Tuesday (RSI 55).", "Holiday spending data; retail sales Wed", "Broad selling", (-7,2.5,7), 'High', 'Steady'),
 ('JPM', "JPMorgan -16% in a month (RSI 21).", "Oversold bounce; results Jan 14", "Weak data; risk-off", (-9,3,9), 'Medium', 'Oversold quality'),
 ('NU', "Nubank +5.7% in five days (RSI 59) while US banks fell.", "Relative strength", "Brazil credit", (-11,3,12), 'Medium', 'Relative strength'),
 ('SCHW', "Schwab: higher rates lift its interest income; RSI 36, low swings.", "Monthly client metrics", "Market swings", (-8,3,9), 'Medium', 'Rate winner'),
]
P[('swing','fin','SGX')] = [
 ('D05.SI', "DBS -2.2% Tuesday (RSI 21).", "Oversold bounce; dividend support", "Margin worries", (-5,3.5,8), 'High', 'Oversold income'),
 ('O39.SI', "OCBC -1.6% (RSI 28).", "Oversold bounce", "Margin squeeze", (-5,3,8), 'Medium', 'Oversold rebound'),
 ('U11.SI', "UOB -1.7% (RSI 37).", "Rebound", "Further downgrades", (-6,3,8), 'Medium', 'Oversold rebound'),
 ('S68.SI', "SGX -2.5% (RSI 55).", "Volume data", "Valuation", (-6,3,9), 'Medium', 'Pullback'),
 ('AIY.SI', "iFAST -2.1% (RSI 45).", "Rebound", "Market-driven volumes", (-8,3,12), 'Medium', 'Oversold growth'),
]
P[('intraday','fin','US')] = [
 ('MA', "Near its high; defensive.", "Defensive bid", "Small range", (-2,0.1,2), 'High', 'Defensive'),
 ('V', "-2.7% Tuesday; near its high.", "Dip buying", "Small range", (-2,0.2,2), 'High', 'Defensive'),
 ('JPM', "Banks keep sliding; RSI 21.", "Oversold bounce", "More selling", (-2.5,0,2.5), 'Medium', 'Bounce watch'),
 ('NU', "+1.2% Tuesday morning against the tape.", "Relative strength", "Fades", (-3,0.1,3), 'Medium', 'Relative strength'),
 ('COIN', "Bitcoin ~$45.1K (-2.7%); Coinbase -3.8% and Circle -5.3% Tuesday morning.", "Crypto bounce", "Bitcoin keeps falling", (-7,-0.5,6), 'Speculative', 'Reversal risk'),
]
P[('intraday','fin','SGX')] = [
 ('D05.SI', "-2.2% Tuesday (RSI 21); US banks fell again overnight.", "Next session", "Selling resumes", (-2,0,2), 'High', 'Range'),
 ('O39.SI', "-1.6%.", "Next session", "US bank selling", (-2,0,2), 'Medium', 'Range'),
 ('U11.SI', "-1.7%.", "Next session", "Margin worries", (-2,0,2), 'Medium', 'Range'),
 ('S68.SI', "-2.5%.", "Next session", "Small range", (-2,0.1,2), 'Medium', 'Range'),
 ('AIY.SI', "-2.1%.", "Next session", "Risk-off", (-3,0,3), 'Medium', 'Range'),
]

# IPO tab (6-month view), all markets
P[('ipo','all','US')] = [
 ('SPCX', "SpaceX $147.87 Tuesday morning, about 10% above its $135 IPO price, +9% in five days and 30% under its high; held up after its main lock-up ended Dec 8.",
  "Starship progress; Colossus 3 data centre; orbital data-centre plans", "Valuation; heavy capex; AI funding scare", (-35,10,45), 'Medium', 'Mega-cap IPO'),
 ('CHYM', "Chime (IPO $27) about 25% above its IPO price, 8% off its high (RSI 55).",
  "Member growth", "Fintech credit cycle; weak jobs data", (-20,7,25), 'Medium', 'Post-IPO uptrend'),
 ('OIG', "Orion180 Insurance (IPO $12) at $9.56: revenue +58%, about 13x forward earnings, 60% analyst upside; little AI or crypto exposure.",
  "Q4 results; storm season off", "Catastrophe losses; small float", (-25,12,38), 'Medium', 'Below IPO price'),
 ('ASBH', "American Savings Bank (IPO $16) up about 16% since listing with low swings for a new stock (RSI 35).",
  "Q4 results", "Bank-sector selling", (-14,5,15), 'Medium', 'Steady post-IPO'),
 ('IAM', "Iambic Therapeutics (IPO $16) +24% in five days to $21.39; revenue +142%. Called out by @aleabitoreddit (via tracker) as holding up in a rough tape.",
  "Pipeline updates", "Extended (RSI 65); small float", (-38,5,40), 'Speculative', 'Post-IPO momentum'),
]

# ---------- Power & grid (data-center power) ----------
P[('long','pwr','US')] = [
 ('GEV', "GE Vernova: gas turbines and grid gear sold out for years, revenue +27%. 38.5% off its high with 55% analyst upside; +2.7% Tuesday morning on Oracle's capex read-across.", "Q4 results Jan 27", "AI-funding doubts; valuation (27x)", (-28,13,40), 'High', 'Quality at a discount'),
 ('CEG', "Constellation beat Q3 and raised 2026 guidance; 34% off its high at about 18x forward earnings. Nuclear power is sold on long contracts; +3% Tuesday morning.", "New long-term power deals", "Data-centre politics; PJM rules", (-22,12,32), 'High', 'Beat and raise'),
 ('PWR', "Quanta builds the grid: revenue +57%; 24% off its high. Grid work is less tied to any one AI customer.", "Utility capex plans", "Valuation (27x)", (-25,10,32), 'Medium', 'Grid builder'),
 ('VST', "Vistra about 13x forward earnings with 51% analyst upside. Sells power, not data-centre buildings.", "Power deals", "Power prices", (-25,12,36), 'Medium', 'Value'),
 ('ETN', "Eaton: electrical gear for data centres and utilities, 32% off its high at about 19x forward earnings.", "Q4 results Feb 2", "Data-centre orders slowing", (-22,11,30), 'Medium', 'Quality at a discount'),
]
P[('long','pwr','SGX')] = [
 ('U96.SI', "Sembcorp +1.5% Tuesday to S$6.16 on 2x volume while the STI fell 1.3%; +7.6% in five days after the JPMorgan upgrade (target S$6.70). About 10x earnings.", "New contracts", "Power prices; overbought (RSI 81); 8% below target", (-12,8,18), 'High', 'Upgraded value'),
 ('BN4.SI', "Keppel: power, data centres and asset management, about 14x earnings with 42% analyst upside.", "M1 deal terms; asset sales", "Execution", (-14,10,25), 'Medium', 'Value'),
 ('DCRU.SI', "Digital Core REIT: US data-centre REIT, about 9x earnings with 61% analyst upside; +1.2% Tuesday on 1.3x volume.", "Leasing news", "US data-centre funding scare; Fed hikes", (-18,9,26), 'Medium', 'Deep value'),
 ('AJBU.SI', "Keppel DC REIT: data-centre rents, 15% off its high; flat Tuesday.", "Dividend", "Rates", (-10,7,17), 'Medium', 'Income'),
 ('544.SI', "CSE Global: electrification and data-centre work, about 10x earnings, 56% off its high; leaves the iEdge Next 50 on Dec 28.", "New orders", "Index-exit selling; small and volatile", (-30,10,45), 'Speculative', 'Recovery'),
]
P[('swing','pwr','US')] = [
 ('NRG', "NRG +3.7% Tuesday morning, +6.6% in five days (RSI 69); about 11x forward earnings.", "Power deals", "Power prices", (-13,4,15), 'Medium', 'Trend'),
 ('TLN', "Talen +30% in three months (RSI 60); about 12x forward earnings.", "Capacity deals", "Data-centre politics", (-14,3,15), 'Medium', 'Trend'),
 ('PWR', "Quanta 1% down in a month while the AI-power group fell harder (RSI 51).", "Utility orders", "Valuation", (-11,3,12), 'Medium', 'Relative strength'),
 ('CEG', "Constellation +3% Tuesday morning (RSI 49).", "Power deals", "Data-centre politics", (-12,3,13), 'Medium', 'Rebound'),
 ('NEE', "NextEra: lowest swings in the group (1.2% a day); RSI 31.", "Defensive rotation", "Rates stay high", (-6,2,7), 'Medium', 'Oversold defensive'),
]
P[('swing','pwr','SGX')] = [
 ('U96.SI', "Sembcorp +7.6% in five days on heavy volume (RSI 81).", "Target S$6.70", "Overbought; profit-taking", (-6,2,7), 'High', 'Upgrade momentum'),
 ('BN4.SI', "Keppel -0.4% Tuesday (RSI 54).", "Deal details; asset sales", "Execution", (-7,3,10), 'Medium', 'Rebound'),
 ('DCRU.SI', "Digital Core REIT +1.2% (RSI 44).", "Support", "US data-centre worries", (-9,2,8), 'Medium', 'Range'),
 ('AJBU.SI', "Keppel DC REIT flat (RSI 44).", "Oversold bounce", "Rates", (-5,2,6), 'Medium', 'Oversold'),
 ('544.SI', "CSE Global -1.9% (RSI 58); index exit Dec 28.", "New orders", "Index-exit selling", (-15,1,14), 'Speculative', 'Base building'),
]
P[('intraday','pwr','US')] = [
 ('NRG', "+3.7% Tuesday morning.", "Follow-through", "Fades with the market", (-4,0.2,4), 'Medium', 'Momentum'),
 ('GEV', "+2.7% Tuesday morning on Oracle's capex read-across.", "Oracle read-across", "More AI-power selling", (-5,0.2,5), 'Medium', 'Bounce'),
 ('CEG', "+3% Tuesday morning.", "Bounce", "AI power selling", (-4,0,4), 'Medium', 'Bounce'),
 ('NEE', "Low swings, oversold (RSI 31).", "Defensive bid", "Rates", (-1.5,0.2,1.5), 'Medium', 'Defensive'),
 ('BE', "Bloom Energy +3.1% Tuesday morning; 9% daily swings.", "Oracle capex read-across", "More AI-power selling", (-10,0,10), 'Speculative', 'Bounce watch'),
]
P[('intraday','pwr','SGX')] = [
 ('U96.SI', "+1.5% on 2x volume against a falling STI.", "Next session: follow-through", "Overbought (RSI 81)", (-2,0.1,2), 'Medium', 'Momentum'),
 ('AJBU.SI', "Flat.", "Next session", "Rate worries for REITs", (-1.2,0.1,1.2), 'Medium', 'Range'),
 ('DCRU.SI', "+1.2%.", "Next session", "US data-centre selling", (-2.5,0,2), 'Medium', 'Range'),
 ('BN4.SI', "-0.4%.", "Next session", "Trend down", (-2,0,2), 'Medium', 'Range'),
 ('544.SI', "-1.9%; leaving the Next 50.", "Next session", "Index selling", (-4,-0.3,4), 'Speculative', 'Range'),
]

# ---------- Defence & industrials ----------
P[('long','def','US')] = [
 ('GE', "GE Aerospace: jet-engine services boom, revenue +16%, 12% off its high. Cheaper jet fuel helps airline customers.", "Q4 results Jan 21", "Valuation (36x)", (-16,10,26), 'High', 'Quality'),
 ('RTX', "RTX: missiles and engines, revenue +11%, steady; 9% off its high, 11% analyst upside. Tanker attacks near Hormuz keep air-defence demand high.", "Q4 results Jan 26", "Engine issues; Mideast easing", (-12,9,23), 'High', 'Core defence'),
 ('HWM', "Howmet: jet-engine parts, revenue +29%; 18% off its high with 23% analyst upside.", "Aerospace build rates", "Valuation (36x)", (-20,12,32), 'Medium', 'Growth at a discount'),
 ('LHX', "L3Harris: space and missile sensors, 30% off its high, 24% analyst upside.", "Golden Dome contracts", "Budget fights", (-15,12,30), 'Medium', 'Value'),
 ('AVAV', "AeroVironment +28% in five days after a beat and raise: backlog $2.0B (+80%). Still 66% off its high.", "Drone and counter-drone orders", "Volatile; growth must catch up", (-32,12,45), 'Speculative', 'Turnaround confirmed'),
]
P[('long','def','SGX')] = [
 ('S63.SI', "ST Engineering: record S$37.7B order book and nine-month revenue +10%; 22% off its high with 28.5% analyst upside.", "Contract wins; FY results (Feb)", "Valuation (23x)", (-12,12,26), 'High', 'Quality on a dip'),
 ('BS6.SI', "Yangzijiang Shipbuilding: about 7.6x earnings, revenue +36%; +2.5% Tuesday on 1.4x volume while the STI fell. Reported ~US$3B CMA CGM order (Dec 4).", "New ship orders", "US port fees on Chinese ships; overbought (RSI 81)", (-18,12,30), 'Medium', 'Value with momentum'),
 ('S59.SI', "SIA Engineering: aircraft maintenance, 26% off its high, 36% analyst upside.", "Air travel", "Revenue falling (-11%)", (-10,10,24), 'Medium', 'Recovery'),
 ('C52.SI', "ComfortDelGro flat Tuesday on 1.8x volume; about 13.5x earnings.", "Overseas contracts", "Slow growth", (-10,7,16), 'Medium', 'Steady'),
 ('H22.SI', "Hong Leong Asia: engines and building materials at about 7x earnings, 55% off its high; +1.2% Tuesday.", "Results (Feb)", "China demand; no floor yet", (-28,14,50), 'Speculative', 'Deep value'),
]
P[('swing','def','US')] = [
 ('RTX', "RTX 9% off its high (RSI 74), low swings (1.1% a day).", "Air-defence orders", "Overbought", (-6,2,7), 'Medium', 'Steady'),
 ('GD', "General Dynamics 7% off its high (RSI 68); subs and Gulfstream jets.", "Defence budget; jet deliveries", "Overbought", (-6,2.5,8), 'Medium', 'Trend'),
 ('HWM', "Howmet +5% in five days (RSI 75).", "Aerospace build rates", "Profit-taking", (-9,3,10), 'Medium', 'Momentum'),
 ('KTOS', "Kratos +11.5% in five days, +4.2% Tuesday morning (RSI 74); 109% analyst upside after a -74% slide.", "Drone contracts", "Gap fills; dilution", (-18,4,20), 'Speculative', 'Rebound'),
 ('AVAV', "+28% in five days on results (RSI 77); big gaps often consolidate.", "Target upgrades", "Gap fills", (-20,3,20), 'Speculative', 'Post-results'),
]
P[('swing','def','SGX')] = [
 ('BS6.SI', "Yangzijiang +2.5% Tuesday on 1.4x volume (RSI 81).", "Orders", "Overbought; trade fees", (-8,3,10), 'Medium', 'Momentum'),
 ('S63.SI', "ST Engineering -1.5% Tuesday (RSI 67).", "Contract wins", "Holder selling", (-6,3.5,10), 'Medium', 'Trend'),
 ('S59.SI', "SIA Engineering -1.1% (RSI 46).", "Air travel; cheaper fuel", "Slow growth", (-6,2.5,7), 'Medium', 'Recovery'),
 ('C52.SI', "ComfortDelGro flat on 1.8x volume (RSI 45).", "Rebound", "Unexplained selling", (-6,2,6), 'Medium', 'Rebound'),
 ('H22.SI', "Hong Leong Asia +1.2% (RSI 45).", "Bounce", "China demand", (-12,3,14), 'Speculative', 'Base building'),
]
P[('intraday','def','US')] = [
 ('LHX', "Low swings (1.2% a day); flat Tuesday.", "Defensive bid", "Small range", (-2,0.1,2), 'Medium', 'Defensive'),
 ('NOC', "Low swings.", "Defensive bid", "Small range", (-2,0.1,2), 'Medium', 'Defensive'),
 ('RTX', "Low swings; Hormuz still tense.", "Defensive bid", "Small range", (-2,0.1,2), 'High', 'Defensive'),
 ('KTOS', "+4.2% Tuesday morning.", "Follow-through", "Fade", (-5,0.2,5), 'Speculative', 'Momentum'),
 ('AVAV', "+3.3% Tuesday morning; +28% in five days.", "Upgrades", "Profit-taking", (-9,-0.5,8), 'Speculative', 'Post-results'),
]
P[('intraday','def','SGX')] = [
 ('BS6.SI', "+2.5% on 1.4x volume.", "Next session", "Overbought", (-2.5,0,2.5), 'Medium', 'Momentum'),
 ('S63.SI', "-1.5%.", "Next session", "Small range", (-2,0,2), 'Medium', 'Range'),
 ('S59.SI', "-1.1%.", "Next session", "Small range", (-1.5,0.1,1.5), 'Medium', 'Range'),
 ('C52.SI', "Flat on 1.8x volume.", "Next session", "Selling resumes", (-2,0,2), 'Medium', 'Range'),
 ('H22.SI', "+1.2%.", "Next session", "Thin trading", (-3,0,3), 'Speculative', 'Range'),
]

# ---------- Energy (oil and gas) ----------
P[('long','nrg','US')] = [
 ('LNG', "Cheniere: US gas exports on long contracts, so less tied to crude; joins the S&P 500 before the Dec 21 open. 6% off its high.", "S&P 500 inclusion; new export capacity", "Gas price swings", (-15,7,20), 'High', 'Steady'),
 ('XOM', "Exxon: steady cash flow, about 12x earnings, 24% analyst upside; -3% Tuesday as WTI slipped 2% to ~$76 (RSI 30).", "Buybacks", "Oil keeps falling if Mideast risk eases", (-17,6,20), 'Medium', 'Core energy'),
 ('CVX', "Chevron: revenue +35%, about 12x earnings, 18% off its high (RSI 26).", "Hess integration; buybacks", "Oil keeps falling if Mideast risk eases", (-18,6,22), 'Medium', 'Core energy'),
 ('EOG', "EOG: about 8x earnings, revenue +43%, 17% off its high.", "Buybacks", "Oil price drop", (-20,6,22), 'Medium', 'Value'),
 ('FANG', "Diamondback: low-cost Permian producer at about 8x earnings, 41% analyst upside.", "Buybacks", "Oil price drop", (-24,8,30), 'Speculative', 'Value, oil-sensitive'),
]
P[('long','nrg','SGX')] = [
 ('BN4.SI', "Keppel: energy infrastructure, data centres and asset management at about 14x earnings; 42% analyst upside.", "Asset sales; M1 deal terms", "Execution", (-13,10,22), 'Medium', 'Value'),
 ('5E2.SI', "Seatrium S$1.32 (RSI 45), -27% in a month; JPMorgan upgraded to Neutral (Dec 8) and it won a TenneT charter (Dec 11). About 9.4x earnings, 71% analyst upside.", "New orders; offshore wind work", "Lower oil slows rig orders; contract delays", (-24,8,30), 'Speculative', 'Recovery attempt'),
 ('RE4.SI', "Geo Energy S$0.445 (+3.5% Tuesday); joins the iEdge Next 50 on Dec 28. About 7x earnings, 88% analyst upside.", "Index buying; firm coal prices", "Indonesian policy risk; volatile", (-35,7,40), 'Speculative', 'Index add'),
 ('5LY.SI', "Marco Polo Marine S$0.096 after a profit warning; about 10x earnings.", "FY results", "Profit falling; thin trading", (-30,3,30), 'Speculative', 'Broken growth'),
 ('5WH.SI', "Rex International in a long downtrend (-78% from its high). No setup.", "None", "Further losses", (-32,-6,20), 'Speculative', 'Avoid'),
]
P[('swing','nrg','US')] = [
 ('LNG', "Cheniere RSI 60; index buying before Dec 21.", "S&P 500 inclusion", "Gas price swings", (-7,3,9), 'Medium', 'Index add'),
 ('PSX', "Phillips 66: refiners gain when crude falls faster than fuel prices (revenue +46%); RSI 42.", "Refining margins", "Demand slowdown", (-9,3,11), 'Medium', 'Refiner'),
 ('XOM', "Exxon RSI 30 after -8.6% in five days; low swings.", "Oversold bounce", "Oil keeps falling", (-7,2,7), 'Medium', 'Oversold quality'),
 ('CVX', "Chevron RSI 26 after -8.6% in five days.", "Oversold bounce", "Oil keeps falling", (-7,2,7), 'Medium', 'Oversold quality'),
 ('COP', "ConocoPhillips RSI 29; about 11x earnings.", "Oversold bounce", "Oil keeps falling", (-9,2,9), 'Medium', 'Oversold'),
]
P[('intraday','nrg','US')] = [
 ('LNG', "Index buying ahead.", "Index add", "Gas price swings", (-2.5,0.2,2.5), 'Medium', 'Index add'),
 ('XOM', "-3% Tuesday as WTI fell 2%.", "Bounce", "Oil keeps falling", (-2.5,0,2.5), 'Medium', 'Bounce watch'),
 ('CVX', "-1.4% Tuesday morning; RSI 26.", "Bounce", "Oil keeps falling", (-2.5,0,2.5), 'Medium', 'Bounce watch'),
 ('PSX', "-2.3% Tuesday morning.", "Refining bid", "Fuel demand", (-2.5,0.1,2.5), 'Medium', 'Range'),
 ('HAL', "-15% in five days (RSI 28); flat Tuesday morning.", "Washout bounce", "Oil keeps falling", (-5,0,5), 'Speculative', 'Washout watch'),
]
P[('swing','nrg','SGX')] = [
 ('RE4.SI', "Geo Energy +3.5% Tuesday; Next 50 inclusion Dec 28.", "Index buying", "Gives back after inclusion", (-15,4,18), 'Speculative', 'Index add'),
 ('BN4.SI', "Keppel -0.4% (RSI 54).", "Deal details", "Execution", (-7,3,10), 'Medium', 'Rebound'),
 ('5E2.SI', "Seatrium +0.8% Tuesday (RSI 45); new TenneT charter.", "Oversold bounce; orders", "Oil falls further", (-12,4,14), 'Speculative', 'Oversold bounce'),
 ('5LY.SI', "Marco Polo Marine -2% (RSI 67).", "Results detail", "More selling", (-15,2,15), 'Speculative', 'Post-warning'),
 ('5WH.SI', "Rex International: penny stock, no setup.", "None", "Further losses", (-12,-2,8), 'Speculative', 'Avoid'),
]
P[('intraday','nrg','SGX')] = [
 ('RE4.SI', "+3.5% on the index news.", "Next session", "Volatile", (-6,0,6), 'Speculative', 'Index add'),
 ('BN4.SI', "-0.4%.", "Next session", "Trend down", (-2,0,2), 'Medium', 'Range'),
 ('5E2.SI', "+0.8%; oil -2% overnight.", "Next session", "Oil weakness", (-4,-0.2,4), 'Speculative', 'Range'),
 ('5LY.SI', "-2%.", "Next session", "Thin trading", (-5,0,5), 'Speculative', 'Range'),
 ('5WH.SI', "Penny stock in a downtrend; avoid.", "None", "Further losses", (-5,-1,4), 'Speculative', 'Avoid'),
]

IPO_LIST = [
 # sym, name, ipo_date, ipo_price, sector, status
 ('ANT','Anthropic (Nasdaq: ANT; priced $83; $121.64 on Dec 11, ~-2.6% early Dec 14 per GuruFocus; 303M insider shares unlocked Dec 15, next 303M Jan 5; joins the Nasdaq-100 Dec 21, JPMorgan est. ~$12.7B index buying; not in our price feed)','2026-11-19',83.00,'ai','Listed'),
 ('RGNA','RegenLab USA (Nasdaq; 2.5M shares at $6-8; ~$18M; StoneX; still "TBA" on IPOScoop Dec 15; the only deal on the Renaissance calendar this week)','2026-12-14',None,'hc','Expected'),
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
 ('SPCX','SpaceX (main lock-up ended Dec 8)','2026-06-12',135.00,'ai','Listed'),
 ('KLAR','Klarna','2025-09-10',40.00,'fin','Listed'),
 ('FIG','Figma','2025-07-31',33.00,'ai','Listed'),
 ('CHYM','Chime','2025-06-12',27.00,'fin','Listed'),
 ('CRCL','Circle','2025-06-05',31.00,'fin','Listed'),
 ('CRWV','CoreWeave','2025-03-28',40.00,'ai','Listed'),
]

SERENITY = {'NVDA','SPCX','AXTI','LITE','COHR','NBIS','MU','AVGO','AAOI','AEHR','GLW','SNDK','POET','IREN','TSEM','MRVL','AMD','ARM','INTC','TSM','CRDO','CRWV','ORCL','HOOD'}

# Dec 16 run: x.com can't be fetched and bullpen.news could not be read this time. trackserenity.com (copy of Dec 15 02:45 UTC) still shows
# "Updated Dec 6, 2026, 10:34 PM UTC". No posts newer than Dec 14 could be confirmed, so the list below is unchanged from the Dec 15 run
# (Dec 7-14 posts from Bullpen.News / Sotwe listings). Summaries are our own words; tickers are the tracker's tags.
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
 ('2026-12-14','SGX','STI +0.9% to 4,821.84; Sembcorp +3.9%, AEM +5.8%', "Banks bounced (UOB +1.9%, OCBC +0.8%, DBS +0.5%). Turnover S$1.6B. Geo Energy joins and CSE Global leaves the iEdge Next 50 from Dec 28."),
 ('2026-12-14','Macro','S&P -1.2% to 6,984.58, back in correction; Nasdaq -1.2%, Dow -1.0%', "Early ~1% gain reversed: banks and chips (semis -2.9%) led the drop; weak housing data. Utilities +0.8% best. VIX ~24.5; 10-yr 4.86%."),
 ('2026-12-14','AI','Oracle beats: adj. EPS $2.04, revenue $22.09B (+38%), cloud infrastructure +146%, backlog $638B', "Free cash flow -$24.4B on $30.8B capex; FY27 capex $90-95B kept."),
 ('2026-12-14','AI','Four senators ask Commerce to suspend Nvidia China licences', "Warren, Kim, Banks and Kennedy also ask whether Nvidia's statements to regulators were accurate (TradingKey, citing the Washington Post)."),
 ('2026-12-15','Macro','S&P -1.3% to 6,893.46; Dow -1.6%, Nasdaq -0.9%, Russell 2000 -1.3%', "Nov PPI -0.1% on cheaper energy but underlying prices still rising; ~80% odds of a Jan hike. VIX ~25.3; 10-yr ~4.84%; WTI ~$75.93 (-2%); bitcoin ~$45.1K."),
 ('2026-12-15','AI','Oracle ~+9.5% to ~$108; Nvidia -3.6% to ~$119, lowest close since May 2025', "Oracle's gain faded with the market. Reuters: Nvidia halted four China-compliant chips. AMD +1.8%, Broadcom +0.5%."),
 ('2026-12-15','SGX','STI -1.3% to 4,759.52 with the region', "DBS -2.2%, OCBC -1.6%, UOB -1.7%; SATS +2.2% top gainer. Losers beat gainers 276-215; Kospi -2.4%."),
 ('2026-12-15','IPO','Anthropic lock-up: up to 303M insider shares unlocked', "Next same-size release Jan 5. RegenLab (RGNA, $6-8) still unpriced; nothing else on the US calendar."),
 ('2026-12-16','Macro','US retail sales (Nov), flash PMIs; UK CPI; Lennar and Jabil results', "Data 8:30am ET; Lennar after the close."),
 ('2026-12-17','AI','Micron FQ1 results; Lutnick before Senate Banking on export controls (9am ET)', "Micron consensus EPS ~$38.3 on revenue ~$62B. Also Nike results; US jobless claims."),
 ('2026-12-17','Macro','ECB and Bank of England decisions', "Goldman expects a BoE hike, then a hold into 2027. Also Norges Bank, Banxico."),
 ('2026-12-17','SGX','Singapore November exports (NODX)', "October NODX was +79.8% y/y."),
 ('2026-12-18','Macro','Bank of Japan decision; quad witching', "Ueda speaks after the decision."),
 ('2026-12-21','IPO','Anthropic joins the Nasdaq-100 before the open', "JPMorgan estimates ~$12.7B of index buying."),
 ('2026-12-21','Energy','Cheniere joins the S&P 500 before the open', "Roivant also joins."),
 ('2026-12-28','SGX','iEdge Singapore Next 50 changes take effect', "Geo Energy, Bumitama Agri and Hutchison Port Holdings Trust in; CSE Global, UltraGreen.ai and Top Glove out."),
 ('2027-01-05','IPO','Anthropic: next ~303M-share lock-up release', ""),
 ('2027-01-27','Macro','Fed meeting', "FedWatch ~80% odds of another 25bp hike (Fed funds now 4.00-4.25%)."),
]
