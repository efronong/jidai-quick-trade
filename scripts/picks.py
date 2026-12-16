# Analyst picks for 2026-12-17 SGT, run Thu Dec 17 06:11 SGT (snapshot 2026-12-16 19:41 UTC: SGX = Wed Dec 16 near the close (16:55 SGT);
# US = Wed Dec 16 at 2:41pm ET, about 80 minutes before the close). Wednesday's US close is described from news below, not from the feed.
# Fields: sym, thesis, catalyst, risk, (low, base, high) % expected move, conviction, setup
# Horizons: long = 12 months, swing = ~4 weeks, intraday = rest of session (US) / next session (SGX), ipo = 6 months.
# Wed Dec 16 US close (Motley Fool 4:55pm ET; Longbridge top movers; Invezz; TokenPost; Yahoo):
#   S&P 500 +1.17% to ~6,974; Dow +0.43% to ~47,916; Nasdaq +1.48% to ~23,448 (Fool and Longbridge agree; TokenPost shows +0.85%/+0.28%/+1.62%).
#   Philadelphia chip index up nearly 7% (Invezz). Trigger: Chinese state media said Trump and Xi "agreed to cooperate in the chip sector"
#   at a private G20 dinner; no details and no White House account (Yahoo). Micron +7.9% to $801.79 on an $8.5B US-made memory deal with Apple
#   (modem memory, Virginia plant). Closes: CoreWeave +15%, Ciena +13.7%, SanDisk ~+11.8%, Seagate +11.1%, WDC ~+11%, AMD +9.3% (TokenPost +10.3%),
#   Lumentum +8%, Oracle +4.1%, Nvidia +3.4% to +3.75% (~$123.3), Jabil ~+14% on an AI outlook raise. Losers: Pfizer -4.1%, GE Aerospace -2.7%,
#   Coinbase -4%, Strategy -5.4%. KBW regional banks snapped a 12-day losing streak, longest since 2000.
#   Nov retail sales flat (weakest since July) but control group +0.7% vs +0.4% expected. CME FedWatch ~80-83% odds of a Jan hike
#   (Fed at 4.00-4.25%); Goldman moved its last-hike call to January. 10-yr 4.84%. Gold ~$3,674 (-1.7%). Bitcoin ~$43-44K (-3% to -4.5%).
#   Midday: VIX ~24.3, WTI ~$78 (+2.7%). Homebuilder sentiment at a 15-year low.
# SGX Wed Dec 16 (Longbridge via KuCoin): STI -0.10% to 4,754.80 (Business Upturn showed -0.23% to 4,748.80 five minutes before the close);
#   11 up, 17 down. Venture +2.45% top gainer; Sembcorp +1.6%; ST Engineering +1.0%; OCBC +0.6%; UOB +0.5%; DBS -0.4%; SATS -3%; DFI -4%.
# Thu Dec 17: Micron FQ1 after the US close (options imply ~8%); Lutnick on export controls at 9am ET.
P = {}

# ---------- AI & chips ----------
P[('long','ai','US')] = [
 ('AVGO', "Broadcom ~$360, +14% in five days since its beat: revenue +97%, Q1 AI-chip guide $26B. About 12x forward earnings, 25% off its high; analysts see 39% upside.",
  "Custom-chip ramps (OpenAI, Anthropic, Meta); Q1 results (Mar)", "AI funding stress at customers; thinner margins", (-25,15,45), 'High', 'Leader, results confirmed'),
 ('TSM', "Makes almost every leading AI chip, whoever designs it. Revenue +51% at about 14x forward earnings; 32% off its high. +4.5% Wednesday with the chip rally.",
  "Q4 results Jan 14", "Taiwan geopolitics; AI spending doubts", (-24,14,36), 'High', 'Core holding'),
 ('MU', "Micron +7.9% Wednesday to ~$802 on an $8.5B US-made memory deal with Apple. Revenue +379% at about 4x forward earnings; still 34% off its high.",
  "FQ1 results Thu Dec 17 after the close (options imply ~8%); Apple deal", "Sell-the-news after +8% in five days; memory pricing turns", (-45,14,55), 'Medium', 'Cycle leader, more risk'),
 ('ASML', "Only maker of the most advanced chip-printing machines; about 21x forward earnings, 33% off its high, 48% analyst upside. +4% Wednesday.",
  "Q4 orders Jan 27", "Machine delays; China export rules", (-22,12,34), 'Medium', 'Quality'),
 ('ORCL', "Oracle ~$110, +10.6% in five days after its beat: revenue +38%, cloud infrastructure +146%, backlog $638B. About 10x forward earnings, 56% off its high.",
  "Backlog turning into revenue; target raises", "Free cash flow -$24B a quarter; debt-funded capex", (-30,12,45), 'Medium', 'Results turned the tape'),
]
P[('long','ai','SGX')] = [
 ('V03.SI', "Venture +2.5% Wednesday to S$13.79, the STI's top gainer. Net cash, about 15x earnings, low swings; 35% analyst upside.",
  "Analyst upgrades; FY results (Feb 25)", "Slow revenue growth (+7%)", (-12,11,25), 'High', 'Steady value'),
 ('5DD.SI', "Micro-Mechanics: revenue +45%, about 19x earnings, 40% off its high; +1.3% Wednesday.",
  "Q1 FY27 results", "Small and thinly traded", (-24,12,36), 'Medium', 'Growth at a discount'),
 ('558.SI', "UMS makes precision parts for chip-equipment makers: revenue +61%, about 16x earnings, 46% off its high; +0.6% Wednesday.",
  "Chip-equipment spending outlook", "Follows US equipment makers", (-32,11,44), 'Medium', 'Equipment supplier'),
 ('E28.SI', "Frencken builds modules for chip and medical equipment; about 13x earnings, 56% off its high; -0.6% Wednesday.",
  "Equipment recovery", "Flat revenue", (-26,10,36), 'Medium', 'Recovery'),
 ('AWX.SI', "AEM +3.5% Wednesday to S$4.77 on 2.5x average volume, after -25% in a month on the Jefferies cut. Revenue doubled in Q3; about 12.5x earnings.",
  "Court filings; FY results (Feb)", "Cohu lawsuit; share loss to Advantest", (-45,6,50), 'Speculative', 'Downgraded, legal overhang'),
]
P[('swing','ai','US')] = [
 ('MU', "Results Thu Dec 17 after the close; +8% in five days into the print (RSI 70) plus the Apple deal.",
  "FQ1 results; guidance", "Sell-the-news; ~8% implied move", (-20,3,22), 'Medium', 'Into results'),
 ('AMD', "AMD ~+9% Wednesday on the Trump-Xi chip headline; 31% off its high (RSI 58), revenue +45%, 43% analyst upside.",
  "China export clarity; CES (Jan)", "Headline was vague; Lutnick testimony Thursday", (-15,4,17), 'Medium', 'Rebound'),
 ('ORCL', "+10.6% in five days after results; +4% Wednesday (RSI 57).",
  "Target raises after results", "Gap fills if cash-burn worries return", (-14,4,16), 'Medium', 'Post-results follow-through'),
 ('AVGO', "+14% in five days after its beat (RSI 72); lagged Wednesday's rally (+3%).",
  "Post-results target raises", "Overbought; AI funding headlines", (-12,3,14), 'Medium', 'Post-results strength'),
 ('COHR', "Coherent +26% in a month (RSI 69); laser shortage supports pricing.",
  "Optical orders; laser pricing", "AI hardware selling", (-16,3,16), 'Medium', 'Relative strength'),
]
P[('swing','ai','SGX')] = [
 ('V03.SI', "Venture +2.5% Wednesday on 4.9x volume (RSI 49).", "Follow-through", "Small range", (-5,2.5,7), 'High', 'Defensive'),
 ('5DD.SI', "Micro-Mechanics +1.3% (RSI 55).", "Results", "Thin trading", (-8,3,10), 'Medium', 'Range'),
 ('558.SI', "UMS +0.6% (RSI 48) on 11.7x volume; US chip-equipment names +4-8% overnight.", "Catch-up with US chips", "Rally fades", (-10,3,12), 'Medium', 'Catch-up'),
 ('E28.SI', "Frencken -0.6% on 11x volume (RSI 51).", "Catch-up with US chips", "Flat revenue", (-9,2.5,10), 'Medium', 'Base building'),
 ('AWX.SI', "AEM +3.5% on heavy volume (RSI 35).", "Washout bounce", "More downgrades; lawsuit", (-15,3,16), 'Speculative', 'Oversold bounce'),
]
P[('intraday','ai','US')] = [
 ('MU', "Results Thursday after the close after +7.9% Wednesday.", "Run-up into results", "Profit-taking before the print", (-6,0,6), 'Medium', 'Into results'),
 ('AMD', "~+9% Wednesday on the Trump-Xi chip headline.", "Follow-through", "Lutnick testimony 9am ET", (-6,0,6), 'Medium', 'Momentum'),
 ('NVDA', "+3.4% Wednesday to ~$123 but still RSI 26, half its high; Lutnick testifies Thursday 9am ET.", "Export clarity", "Licence headlines", (-6,0.3,6), 'Speculative', 'Event risk'),
 ('CRWV', "CoreWeave +15% Wednesday; 8.5% daily swings.", "Follow-through", "Gap fade", (-9,-0.5,8), 'Speculative', 'Momentum'),
 ('AVGO', "Lagged Wednesday (+3%) after its post-results run.", "Catch-up", "Chip selling", (-4,0.3,4), 'Medium', 'Leader'),
]
P[('intraday','ai','SGX')] = [
 ('558.SI', "+0.6% Wednesday; US chip-equipment names jumped 4-8% overnight.", "Next session: catch-up", "Gap fades", (-3,0.5,4), 'Medium', 'Catch-up'),
 ('AWX.SI', "+3.5% Wednesday; US chips rallied overnight.", "Next session", "Lawsuit headlines", (-6,0.5,7), 'Speculative', 'Bounce'),
 ('V03.SI', "+2.5% Wednesday, top STI gainer.", "Next session", "Profit-taking", (-2,0.1,2), 'Medium', 'Defensive'),
 ('5DD.SI', "+1.3%.", "Next session", "Thin trading", (-3,0.2,3), 'Medium', 'Range'),
 ('E28.SI', "-0.6% on heavy volume.", "Next session: catch-up", "Selling resumes", (-3.5,0.2,3.5), 'Speculative', 'Range'),
]

# ---------- Health ----------
P[('long','hc','US')] = [
 ('LLY', "Obesity-drug leader: revenue +39%, 8% off its high (RSI 36). Little analyst upside left (15%), so the base case is modest.",
  "Orforglipron launch; Q4 results (Feb 3)", "Drug-price policy", (-16,8,25), 'High', 'Defensive growth'),
 ('MDGL', "Madrigal's liver drug Rezdiffra is growing fast (revenue +50%); 23% off its high with 49% analyst upside; +10% in a month.",
  "Script data; EU rollout", "Competition from GLP-1 drugs", (-22,15,45), 'Medium', 'Growth'),
 ('VRTX', "Vertex: steady growth (+12%), 8% off its high, low swings (RSI 34).",
  "Pain-drug launch; kidney data", "Valuation (26x)", (-14,8,22), 'Medium', 'Steady growth'),
 ('MRK', "Merck: about 15x forward earnings, 14% off its high, 20% analyst upside (RSI 35).",
  "Keytruda subcutaneous rollout", "Keytruda patent cliff (2028)", (-14,7,19), 'Medium', 'Value'),
 ('ARGX', "argenx 4.5% off its record after the EMPASSION Phase 3 win; revenue +52%, +20% in a month.",
  "Filings for the new drug", "Overbought (RSI 73); 10% analyst upside", (-20,6,25), 'Medium', 'Growth leader'),
]
P[('long','hc','SGX')] = [
 ('Q0F.SI', "IHH runs hospitals across Asia; analysts see 40% upside at about 26x earnings. Deeply oversold (RSI 8), -1.3% Wednesday.", "Q4 results (Feb 25)", "Currency swings", (-12,10,24), 'Medium', 'Regional leader'),
 ('H02.SI', "Haw Par (Tiger Balm) trades near 9.5x earnings with a large cash and investment pile; 33% off its high.", "Results (Feb 25)", "Revenue down 8%", (-12,7,17), 'Medium', 'Value'),
 ('C2PU.SI', "Parkway Life REIT: hospital leases, 6% off its high, +4% in five days, lowest swings in the group.", "Dividend; rent reviews", "Rates rise further", (-10,6,15), 'Medium', 'Defensive income'),
 ('AP4.SI', "Riverstone: about 14x earnings with 27% analyst upside; new CEO since Dec 1. -1.4% Wednesday.", "New CEO's plans", "Glove price competition", (-15,8,22), 'Medium', 'Value'),
 ('BSL.SI', "Raffles Medical +1.2% Wednesday on 8.6x volume; 23% off its high, 27% analyst upside.", "Results (Feb 22)", "Shrinking revenue (-7%)", (-10,7,17), 'Medium', 'Recovery'),
]
P[('swing','hc','US')] = [
 ('LLY', "Defensive leader, 8% off its high (RSI 36).", "Orforglipron news", "Money rotates back to chips", (-8,3,10), 'High', 'Defensive pullback'),
 ('ABBV', "AbbVie +2.2% Wednesday, 4.5% off its high, low swings (RSI 40).", "Defensive rotation", "Drug-price policy", (-7,3,9), 'Medium', 'Defensive'),
 ('REGN', "Regeneron 3% off a record (RSI 61), +8% in a month; about 14x forward earnings.", "Pipeline news", "Above the average analyst target", (-9,2,9), 'Medium', 'Relative strength'),
 ('VRTX', "Vertex 8% off its high (RSI 34), steady.", "Pipeline news", "Valuation", (-7,3,9), 'Medium', 'Steady'),
 ('INSM', "Sanofi agreed to pay $175 cash; the stock is ~$170, a 2.9% gap. Close expected H1 2027.", "Deal approvals", "Deal breaks (falls back toward ~$120)", (-30,1.5,5), 'Medium', 'Merger arbitrage'),
]
P[('intraday','hc','US')] = [
 ('LLY', "Steady, low swings (1.6% a day); -1% Wednesday as money moved to chips.", "Defensive bid", "Small range", (-2.5,0.2,2.5), 'High', 'Defensive'),
 ('ABBV', "+2.2% Wednesday, low swings.", "Defensive bid", "Small range", (-2,0.1,2), 'Medium', 'Defensive'),
 ('INSM', "Trades under the $175 cash offer.", "Spread narrows", "Deal risk", (-1,0.1,1), 'High', 'Merger arbitrage'),
 ('VKTX', "Viking +14% in five days, 5% off its high (RSI 70).", "Momentum", "Profit-taking", (-7,0,7), 'Speculative', 'Momentum'),
 ('PFE', "-4.1% Wednesday after -4.3% Tuesday, no news found; RSI 23, about 9x forward earnings.", "Bounce", "Unknown seller keeps going", (-3,0,3), 'Speculative', 'Unexplained drop'),
]
P[('swing','hc','SGX')] = [
 ('C2PU.SI', "Parkway Life REIT +0.5% (RSI 57), +4% in five days.", "Defensive bid", "Rates", (-4,2,6), 'Medium', 'Defensive'),
 ('H02.SI', "Haw Par -0.5% (RSI 48); cash-rich.", "Support", "Low growth", (-5,2,6), 'Medium', 'Value'),
 ('BSL.SI', "Raffles Medical +1.2% on heavy volume (RSI 50).", "Support", "Low growth", (-5,2,6), 'Medium', 'Range'),
 ('Q0F.SI', "IHH deeply oversold (RSI 8) after a steady slide.", "Results", "Ringgit swings", (-6,3,9), 'Medium', 'Oversold'),
 ('AP4.SI', "Riverstone -1.4% (RSI 32).", "New CEO's plans", "Glove prices", (-8,3,10), 'Medium', 'Oversold'),
]
P[('intraday','hc','SGX')] = [
 ('C2PU.SI', "+0.5%.", "Next session", "Rate worries", (-1.5,0,1.5), 'Medium', 'Defensive'),
 ('BSL.SI', "+1.2% on 8.6x volume.", "Next session: follow-through", "Small range", (-1.5,0.1,1.5), 'Medium', 'Range'),
 ('Q0F.SI', "-1.3%; deeply oversold.", "Next session: bounce", "More selling", (-2,0.2,2), 'Medium', 'Bounce watch'),
 ('H02.SI', "-0.5%.", "Next session", "Small range", (-1.5,0,1.5), 'Medium', 'Range'),
 ('AP4.SI', "-1.4%.", "Next session", "Small range", (-2.5,0,2.5), 'Medium', 'Range'),
]

# ---------- Finance ----------
P[('long','fin','US')] = [
 ('JPM', "Best-run US bank at about 11x forward earnings, 20% off its high, RSI 23; flat Wednesday as regional banks snapped a 12-day losing streak.", "Q4 results Jan 14", "Weak data turns into credit losses; another Fed hike", (-16,8,22), 'High', 'Core holding'),
 ('V', "Visa: steady growth (+13%), 5% off its high. No crypto or AI exposure; retail sales control group beat (+0.7%).", "Holiday spending", "Card-fee regulation", (-12,6,18), 'High', 'Defensive growth'),
 ('GS', "About 10.7x forward earnings, 31% off its high; +2.2% Wednesday. Leads the big tech IPOs and deals.",
  "Q4 results Jan 19; deal fees", "Market swings hit deals; IPO window narrowing", (-24,9,28), 'Medium', 'Cyclical value'),
 ('NU', "Nubank: revenue +34% at about 12x forward earnings, 34% off its high; -1.9% Wednesday as the dollar hit a 21-month high.", "Q4 results (Feb 24)", "Brazil credit; strong dollar", (-30,13,45), 'Medium', 'Growth at a discount'),
 ('SE', "Sea: revenue +43%; $1B buyback. About 15x forward earnings, 50% off its high, 81% analyst upside; -3% Wednesday.",
  "Q4 results (Mar)", "Credit costs at Monee; competition", (-30,15,50), 'Medium', 'Oversold growth'),
]
P[('long','fin','SGX')] = [
 ('D05.SI', "DBS S$60.87 (-0.3% Wednesday), 23% off its high (RSI 16); 81-cent quarterly dividend. Selling is about rates and margins, not credit.",
  "Q4 results (Feb)", "Stronger SGD; slower loan growth; deposit costs", (-10,9,18), 'High', 'Income leader on sale'),
 ('O39.SI', "OCBC S$24.62 (RSI 23); the only local bank to beat in Q3 and it raised loan-growth guidance.",
  "Q4 results (Feb 26)", "Margin squeeze", (-10,8,16), 'Medium', 'Income'),
 ('U11.SI', "UOB +0.5% Wednesday to S$34.00 after cutting margin guidance below 1.75%; 24% off its high.", "Fee recovery", "More credit provisions", (-12,7,17), 'Medium', 'Oversold income'),
 ('S68.SI', "SGX 21% off its high; busy, volatile markets lift its volumes. +0.9% Wednesday.", "Monthly volume data", "Valuation (24x earnings); Nasdaq competition", (-12,8,18), 'Medium', 'Volatility winner'),
 ('AIY.SI', "iFAST: fintech platform, revenue +23%, 36% off its high with 62% analyst upside.", "HK pension business", "Market-driven volumes", (-18,13,36), 'Medium', 'Growth'),
]
P[('swing','fin','US')] = [
 ('MA', "Mastercard 5% off its high (RSI 40); retail sales control group beat.", "Holiday spending data", "Broad selling", (-7,2.5,7), 'High', 'Steady'),
 ('V', "Visa 5% off its high (RSI 45).", "Holiday spending data", "Broad selling", (-7,2.5,7), 'High', 'Steady'),
 ('JPM', "JPMorgan -14% in a month (RSI 23); regional banks finally bounced Wednesday.", "Oversold bounce; results Jan 14", "Weak data; risk-off", (-9,3,9), 'Medium', 'Oversold quality'),
 ('GS', "Goldman +2.2% Wednesday (RSI 47) as risk appetite returned.", "Results Jan 19", "Risk-off returns", (-10,3,11), 'Medium', 'Rebound'),
 ('SCHW', "Schwab: higher rates lift its interest income; RSI 37, low swings.", "Monthly client metrics", "Market swings", (-8,3,9), 'Medium', 'Rate winner'),
]
P[('swing','fin','SGX')] = [
 ('D05.SI', "DBS -0.3% Wednesday (RSI 16).", "Oversold bounce; dividend support", "Margin worries", (-5,3.5,8), 'High', 'Oversold income'),
 ('O39.SI', "OCBC flat to +0.6% (RSI 23).", "Oversold bounce", "Margin squeeze", (-5,3,8), 'Medium', 'Oversold rebound'),
 ('U11.SI', "UOB +0.5% (RSI 36).", "Rebound", "Further downgrades", (-6,3,8), 'Medium', 'Oversold rebound'),
 ('S68.SI', "SGX +0.9% (RSI 54).", "Volume data", "Valuation", (-6,3,9), 'Medium', 'Pullback'),
 ('AIY.SI', "iFAST +0.3% (RSI 45).", "Rebound", "Market-driven volumes", (-8,3,12), 'Medium', 'Oversold growth'),
]
P[('intraday','fin','US')] = [
 ('MA', "Defensive, low swings.", "Defensive bid", "Small range", (-2,0.1,2), 'High', 'Defensive'),
 ('V', "Low swings; retail sales beat underneath.", "Dip buying", "Small range", (-2,0.1,2), 'High', 'Defensive'),
 ('JPM', "Regional banks broke a 12-day losing streak Wednesday; JPM RSI 23.", "Oversold bounce", "More selling", (-2.5,0.2,2.5), 'Medium', 'Bounce watch'),
 ('GS', "+2.2% Wednesday with risk appetite.", "Follow-through", "Fades", (-3,0.1,3), 'Medium', 'Rebound'),
 ('COIN', "Coinbase -4.5% Wednesday as bitcoin fell to ~$43-44K; RSI 37.", "Crypto bounce", "Bitcoin keeps falling", (-7,-0.5,6), 'Speculative', 'Reversal risk'),
]
P[('intraday','fin','SGX')] = [
 ('D05.SI', "-0.3% (RSI 16); US banks steadied overnight.", "Next session", "Selling resumes", (-2,0.1,2), 'High', 'Range'),
 ('O39.SI', "Flat to +0.6%.", "Next session", "Margin worries", (-2,0,2), 'Medium', 'Range'),
 ('U11.SI', "+0.5%.", "Next session", "Margin worries", (-2,0,2), 'Medium', 'Range'),
 ('S68.SI', "+0.9%.", "Next session", "Small range", (-2,0.1,2), 'Medium', 'Range'),
 ('AIY.SI', "+0.3%.", "Next session", "Risk-off", (-3,0,3), 'Medium', 'Range'),
]

# IPO tab (6-month view), all markets
P[('ipo','all','US')] = [
 ('SPCX', "SpaceX ~$148, about 10% above its $135 IPO price, +7% in five days and 30% under its high (RSI 72); held up after its main lock-up ended Dec 8.",
  "Starship progress; Colossus 3 data centre; orbital data-centre plans", "Valuation; heavy capex; AI funding scare", (-35,10,45), 'Medium', 'Mega-cap IPO'),
 ('CHYM', "Chime (IPO $27) about 24% above its IPO price, 9% off its high (RSI 53).",
  "Member growth", "Fintech credit cycle; weak jobs data", (-20,7,25), 'Medium', 'Post-IPO uptrend'),
 ('OIG', "Orion180 Insurance (IPO $12) at $10.10: revenue +58%, about 14x forward earnings, 51% analyst upside; little AI or crypto exposure.",
  "Q4 results; storm season off", "Catastrophe losses; small float", (-25,12,38), 'Medium', 'Below IPO price'),
 ('ASBH', "American Savings Bank (IPO $16) at $17.58, -3.5% Wednesday (RSI 28); low swings for a new stock.",
  "Q4 results", "Bank-sector selling", (-14,5,15), 'Medium', 'Steady post-IPO'),
 ('IAM', "Iambic Therapeutics (IPO $16) at $18.95, +12% in five days; revenue +142%. Called out by @aleabitoreddit (via tracker) as holding up in a rough tape.",
  "Pipeline updates", "Volatile (8% daily swings); small float", (-38,5,40), 'Speculative', 'Post-IPO momentum'),
]

# ---------- Power & grid (data-center power) ----------
P[('long','pwr','US')] = [
 ('GEV', "GE Vernova +8% Wednesday to ~$763 with the AI rally: gas turbines and grid gear sold out for years, revenue +27%. 35% off its high with 46% analyst upside.", "Q4 results Jan 27", "AI-funding doubts; valuation (29x)", (-28,13,40), 'High', 'Quality at a discount'),
 ('CEG', "Constellation beat Q3 and raised 2026 guidance; 31% off its high at about 19x forward earnings. +3.8% Wednesday.", "New long-term power deals", "Data-centre politics; PJM rules", (-22,12,32), 'High', 'Beat and raise'),
 ('PWR', "Quanta builds the grid: revenue +57%; 24% off its high. Grid work is less tied to any one AI customer.", "Utility capex plans", "Valuation (28x)", (-25,10,32), 'Medium', 'Grid builder'),
 ('VST', "Vistra about 14x forward earnings with 52% analyst upside. Sells power, not data-centre buildings.", "Power deals", "Power prices", (-25,12,36), 'Medium', 'Value'),
 ('ETN', "Eaton: electrical gear for data centres and utilities, 32% off its high at about 19x forward earnings.", "Q4 results Feb 2", "Data-centre orders slowing", (-22,11,30), 'Medium', 'Quality at a discount'),
]
P[('long','pwr','SGX')] = [
 ('U96.SI', "Sembcorp +1.5% Wednesday to S$6.26 on heavy volume; +10.6% in five days after the JPMorgan upgrade (target S$6.70). About 10x earnings.", "New contracts", "Overbought (RSI 83); 7% below target", (-12,7,17), 'High', 'Upgraded value'),
 ('BN4.SI', "Keppel: power, data centres and asset management, about 14x earnings with 44% analyst upside.", "M1 deal terms; asset sales", "Execution", (-14,10,25), 'Medium', 'Value'),
 ('DCRU.SI', "Digital Core REIT: US data-centre REIT, about 9x earnings with 65% analyst upside; -2.4% Wednesday.", "Leasing news", "US data-centre funding scare; Fed hikes", (-18,9,26), 'Medium', 'Deep value'),
 ('AJBU.SI', "Keppel DC REIT: data-centre rents, 16% off its high; -2% Wednesday as REITs fell.", "Dividend", "Rates", (-10,7,17), 'Medium', 'Income'),
 ('544.SI', "CSE Global: electrification and data-centre work, about 10x earnings, 56% off its high; leaves the iEdge Next 50 on Dec 28.", "New orders", "Index-exit selling; small and volatile", (-30,10,45), 'Speculative', 'Recovery'),
]
P[('swing','pwr','US')] = [
 ('NRG', "NRG +10% in a month (RSI 68); about 11x forward earnings.", "Power deals", "Power prices", (-13,4,15), 'Medium', 'Trend'),
 ('GEV', "+8% Wednesday (RSI 56); still 35% off its high.", "AI-power rebound", "Rally fades", (-13,4,15), 'Medium', 'Rebound'),
 ('PWR', "Quanta +2% in a month while the AI-power group fell (RSI 56).", "Utility orders", "Valuation", (-11,3,12), 'Medium', 'Relative strength'),
 ('CEG', "Constellation +3.8% Wednesday (RSI 59).", "Power deals", "Data-centre politics", (-12,3,13), 'Medium', 'Rebound'),
 ('NEE', "NextEra: lowest swings in the group (1.3% a day); RSI 29.", "Defensive rotation", "Rates stay high", (-6,2,7), 'Medium', 'Oversold defensive'),
]
P[('swing','pwr','SGX')] = [
 ('U96.SI', "Sembcorp +10.6% in five days on heavy volume (RSI 83).", "Target S$6.70", "Overbought; profit-taking", (-6,1.5,6), 'High', 'Upgrade momentum'),
 ('BN4.SI', "Keppel -1% Wednesday (RSI 48).", "Deal details; asset sales", "Execution", (-7,3,10), 'Medium', 'Rebound'),
 ('DCRU.SI', "Digital Core REIT -2.4% (RSI 35).", "Support", "US data-centre worries", (-9,2,8), 'Medium', 'Oversold'),
 ('AJBU.SI', "Keppel DC REIT -2% (RSI 40).", "Oversold bounce", "Rates", (-5,2,6), 'Medium', 'Oversold'),
 ('544.SI', "CSE Global -1.9% (RSI 53); index exit Dec 28.", "New orders", "Index-exit selling", (-15,1,14), 'Speculative', 'Base building'),
]
P[('intraday','pwr','US')] = [
 ('GEV', "+8% Wednesday with the AI rally.", "Follow-through", "Gap fade", (-5,0.2,5), 'Medium', 'Momentum'),
 ('VRT', "Vertiv +6.8% Wednesday; 52% off its high.", "AI data-centre rebound", "Gap fade", (-6,0,6), 'Medium', 'Rebound'),
 ('CEG', "+3.8% Wednesday.", "Follow-through", "AI power selling", (-4,0.1,4), 'Medium', 'Rebound'),
 ('NEE', "Low swings, oversold (RSI 29).", "Defensive bid", "Rates", (-1.5,0.2,1.5), 'Medium', 'Defensive'),
 ('BE', "Bloom Energy +6.8% Wednesday; 9% daily swings.", "AI rally", "Gap fade", (-10,0,10), 'Speculative', 'Momentum'),
]
P[('intraday','pwr','SGX')] = [
 ('U96.SI', "+1.5% on heavy volume while the STI slipped.", "Next session: follow-through", "Overbought (RSI 83)", (-2,0,2), 'Medium', 'Momentum'),
 ('AJBU.SI', "-2%.", "Next session: bounce", "Rate worries for REITs", (-1.2,0.1,1.2), 'Medium', 'Range'),
 ('DCRU.SI', "-2.4%; US data-centre names rallied overnight.", "Next session: bounce", "Thin trading", (-2.5,0.3,2.5), 'Medium', 'Range'),
 ('BN4.SI', "-1%.", "Next session", "Trend down", (-2,0,2), 'Medium', 'Range'),
 ('544.SI', "-1.9%; leaving the Next 50.", "Next session", "Index selling", (-4,-0.3,4), 'Speculative', 'Range'),
]

# ---------- Defence & industrials ----------
P[('long','def','US')] = [
 ('GE', "GE Aerospace: jet-engine services boom, revenue +16%, 15% off its high. -2.7% Wednesday as money moved to chips.", "Q4 results Jan 21", "Valuation (35x)", (-16,10,26), 'High', 'Quality'),
 ('RTX', "RTX: missiles and engines, revenue +11%, steady; 12.5% off its high, 15% analyst upside. Tanker attacks near Hormuz keep air-defence demand high.", "Q4 results Jan 26", "Engine issues; Mideast easing", (-12,9,23), 'High', 'Core defence'),
 ('HWM', "Howmet: jet-engine parts, revenue +29%; 19% off its high with 26% analyst upside.", "Aerospace build rates", "Valuation (36x)", (-20,12,32), 'Medium', 'Growth at a discount'),
 ('LHX', "L3Harris: space and missile sensors, 32% off its high, 26% analyst upside.", "Golden Dome contracts", "Budget fights", (-15,12,30), 'Medium', 'Value'),
 ('AVAV', "AeroVironment: backlog $2.0B (+80%) after a beat and raise; gave back 11% in five days but still +13% in a month, 68% off its high.", "Drone and counter-drone orders", "Volatile; growth must catch up", (-32,12,45), 'Speculative', 'Turnaround confirmed'),
]
P[('long','def','SGX')] = [
 ('S63.SI', "ST Engineering: record S$37.7B order book and nine-month revenue +10%; 21% off its high with 28% analyst upside. +0.7% Wednesday.", "Contract wins; FY results (Feb 26)", "Valuation (23x)", (-12,12,26), 'High', 'Quality on a dip'),
 ('BS6.SI', "Yangzijiang Shipbuilding: about 7.5x earnings, revenue +36%; -1.6% Wednesday after a strong run (RSI 70). Reported ~US$3B CMA CGM order (Dec 4).", "New ship orders", "US port fees on Chinese ships", (-18,12,30), 'Medium', 'Value with momentum'),
 ('S59.SI', "SIA Engineering: aircraft maintenance, 26% off its high, 36% analyst upside.", "Air travel", "Revenue falling (-11%)", (-10,10,24), 'Medium', 'Recovery'),
 ('C52.SI', "ComfortDelGro -0.8% Wednesday on 3.3x volume; about 13.5x earnings.", "Overseas contracts", "Slow growth", (-10,7,16), 'Medium', 'Steady'),
 ('H22.SI', "Hong Leong Asia: engines and building materials at about 7x earnings, 55% off its high; +1.2% Wednesday.", "Results (Feb)", "China demand; no floor yet", (-28,14,50), 'Speculative', 'Deep value'),
]
P[('swing','def','US')] = [
 ('RTX', "RTX 12.5% off its high (RSI 52), low swings (1.3% a day).", "Air-defence orders", "Money rotates to tech", (-6,2,7), 'Medium', 'Steady'),
 ('GD', "General Dynamics 9% off its high (RSI 50); subs and Gulfstream jets.", "Defence budget; jet deliveries", "Money rotates to tech", (-6,2.5,8), 'Medium', 'Trend'),
 ('HWM', "Howmet +11% in a month (RSI 71).", "Aerospace build rates", "Profit-taking", (-9,3,10), 'Medium', 'Momentum'),
 ('LMT', "Lockheed -2.2% Wednesday, -7% in five days (RSI 39); low swings.", "Oversold bounce", "Budget fights", (-7,2.5,8), 'Medium', 'Pullback'),
 ('KTOS', "Kratos 76% off its high with 123% analyst upside (RSI 64).", "Drone contracts", "Dilution", (-18,4,20), 'Speculative', 'Rebound'),
]
P[('swing','def','SGX')] = [
 ('S63.SI', "ST Engineering +0.7% (RSI 66).", "Contract wins", "Holder selling", (-6,3.5,10), 'Medium', 'Trend'),
 ('BS6.SI', "Yangzijiang -1.6% on heavy volume (RSI 70).", "Orders", "Profit-taking; trade fees", (-8,3,10), 'Medium', 'Momentum'),
 ('S59.SI', "SIA Engineering -0.4% (RSI 50).", "Air travel", "Slow growth", (-6,2.5,7), 'Medium', 'Recovery'),
 ('C52.SI', "ComfortDelGro -0.8% on heavy volume (RSI 44).", "Rebound", "Unexplained selling", (-6,2,6), 'Medium', 'Rebound'),
 ('H22.SI', "Hong Leong Asia +1.2% (RSI 45).", "Bounce", "China demand", (-12,3,14), 'Speculative', 'Base building'),
]
P[('intraday','def','US')] = [
 ('LHX', "-2% Wednesday; low swings (1.3% a day).", "Dip buying", "Small range", (-2,0.1,2), 'Medium', 'Defensive'),
 ('NOC', "-2% Wednesday; low swings.", "Dip buying", "Small range", (-2,0.1,2), 'Medium', 'Defensive'),
 ('RTX', "-1.2% Wednesday; Hormuz still tense.", "Defensive bid", "Small range", (-2,0.1,2), 'High', 'Defensive'),
 ('KTOS', "-2.1% Wednesday.", "Bounce", "Fade", (-5,0,5), 'Speculative', 'Range'),
 ('AVAV', "-2.7% Wednesday, -11% in five days after its post-results jump.", "Bounce", "Gap keeps filling", (-9,0,8), 'Speculative', 'Post-results'),
]
P[('intraday','def','SGX')] = [
 ('S63.SI', "+0.7%.", "Next session", "Small range", (-2,0.1,2), 'Medium', 'Range'),
 ('BS6.SI', "-1.6% on heavy volume.", "Next session", "Profit-taking", (-2.5,0,2.5), 'Medium', 'Momentum'),
 ('S59.SI', "-0.4%.", "Next session", "Small range", (-1.5,0.1,1.5), 'Medium', 'Range'),
 ('C52.SI', "-0.8% on 3.3x volume.", "Next session", "Selling resumes", (-2,0,2), 'Medium', 'Range'),
 ('H22.SI', "+1.2%.", "Next session", "Thin trading", (-3,0,3), 'Speculative', 'Range'),
]

# ---------- Energy (oil and gas) ----------
P[('long','nrg','US')] = [
 ('LNG', "Cheniere: US gas exports on long contracts, so less tied to crude; joins the S&P 500 before the Dec 21 open. 8.5% off its high.", "S&P 500 inclusion; new export capacity", "Gas price swings", (-15,7,20), 'High', 'Steady'),
 ('XOM', "Exxon: steady cash flow, about 12x earnings, 25% analyst upside; -10% in five days (RSI 28). Flat Wednesday as WTI rose to ~$78.", "Buybacks", "Oil keeps falling if Mideast risk eases", (-17,6,20), 'Medium', 'Core energy'),
 ('CVX', "Chevron: revenue +35%, about 12x earnings, 18.5% off its high (RSI 19).", "Hess integration; buybacks", "Oil keeps falling if Mideast risk eases", (-18,6,22), 'Medium', 'Core energy'),
 ('EOG', "EOG: about 8x earnings, revenue +43%, 19% off its high (RSI 23).", "Buybacks", "Oil price drop", (-20,6,22), 'Medium', 'Value'),
 ('FANG', "Diamondback: low-cost Permian producer at about 8x earnings, 44% analyst upside.", "Buybacks", "Oil price drop", (-24,8,30), 'Speculative', 'Value, oil-sensitive'),
]
P[('long','nrg','SGX')] = [
 ('BN4.SI', "Keppel: energy infrastructure, data centres and asset management at about 14x earnings; 44% analyst upside.", "Asset sales; M1 deal terms", "Execution", (-13,10,22), 'Medium', 'Value'),
 ('5E2.SI', "Seatrium S$1.32 (RSI 51), -23% in a month; JPMorgan upgraded to Neutral (Dec 8) and it won a TenneT charter (Dec 11). About 9.5x earnings, 71% analyst upside.", "New orders; offshore wind work", "Lower oil slows rig orders; contract delays", (-24,8,30), 'Speculative', 'Recovery attempt'),
 ('RE4.SI', "Geo Energy S$0.44, flat Wednesday; joins the iEdge Next 50 on Dec 28. About 7x earnings, 91% analyst upside.", "Index buying; firm coal prices", "Indonesian policy risk; volatile", (-35,7,40), 'Speculative', 'Index add'),
 ('5LY.SI', "Marco Polo Marine S$0.095 after a profit warning; about 10x earnings.", "FY results", "Profit falling; thin trading", (-30,3,30), 'Speculative', 'Broken growth'),
 ('5WH.SI', "Rex International in a long downtrend (-78% from its high). No setup.", "None", "Further losses", (-32,-6,20), 'Speculative', 'Avoid'),
]
P[('swing','nrg','US')] = [
 ('LNG', "Cheniere RSI 50; index buying before Dec 21.", "S&P 500 inclusion", "Gas price swings", (-7,3,9), 'Medium', 'Index add'),
 ('PSX', "Phillips 66: refiners gain when crude falls faster than fuel prices (revenue +46%); RSI 48, +1.6% Wednesday.", "Refining margins", "Demand slowdown", (-9,3,11), 'Medium', 'Refiner'),
 ('XOM', "Exxon RSI 28 after -10% in five days; low swings.", "Oversold bounce", "Oil keeps falling", (-7,2,7), 'Medium', 'Oversold quality'),
 ('CVX', "Chevron RSI 19 after -9.6% in five days.", "Oversold bounce", "Oil keeps falling", (-7,2,7), 'Medium', 'Oversold quality'),
 ('COP', "ConocoPhillips RSI 26; about 11x earnings.", "Oversold bounce", "Oil keeps falling", (-9,2,9), 'Medium', 'Oversold'),
]
P[('intraday','nrg','US')] = [
 ('LNG', "Index buying ahead of Dec 21.", "Index add", "Gas price swings", (-2.5,0.2,2.5), 'Medium', 'Index add'),
 ('XOM', "Flat Wednesday; RSI 28.", "Bounce with oil", "Oil keeps falling", (-2.5,0.1,2.5), 'Medium', 'Bounce watch'),
 ('CVX', "+0.3% Wednesday; RSI 19.", "Bounce", "Oil keeps falling", (-2.5,0.1,2.5), 'Medium', 'Bounce watch'),
 ('PSX', "+1.6% Wednesday.", "Refining bid", "Fuel demand", (-2.5,0.1,2.5), 'Medium', 'Range'),
 ('HAL', "+2.6% Wednesday after -12% in five days (RSI 28).", "Washout bounce", "Oil keeps falling", (-5,0.2,5), 'Speculative', 'Washout bounce'),
]
P[('swing','nrg','SGX')] = [
 ('RE4.SI', "Geo Energy flat Wednesday; Next 50 inclusion Dec 28.", "Index buying", "Gives back after inclusion", (-15,4,18), 'Speculative', 'Index add'),
 ('BN4.SI', "Keppel -1% (RSI 48).", "Deal details", "Execution", (-7,3,10), 'Medium', 'Rebound'),
 ('5E2.SI', "Seatrium flat Wednesday (RSI 51), +2.4% in five days; new TenneT charter.", "Orders", "Oil falls further", (-12,4,14), 'Speculative', 'Oversold bounce'),
 ('5LY.SI', "Marco Polo Marine -1% (RSI 55).", "Results detail", "More selling", (-15,2,15), 'Speculative', 'Post-warning'),
 ('5WH.SI', "Rex International: penny stock, no setup.", "None", "Further losses", (-12,-2,8), 'Speculative', 'Avoid'),
]
P[('intraday','nrg','SGX')] = [
 ('RE4.SI', "Flat; index add Dec 28.", "Next session", "Volatile", (-6,0,6), 'Speculative', 'Index add'),
 ('BN4.SI', "-1%.", "Next session", "Trend down", (-2,0,2), 'Medium', 'Range'),
 ('5E2.SI', "Flat; oil firmer overnight.", "Next session", "Oil weakness", (-4,0.2,4), 'Speculative', 'Range'),
 ('5LY.SI', "-1%.", "Next session", "Thin trading", (-5,0,5), 'Speculative', 'Range'),
 ('5WH.SI', "Penny stock in a downtrend; avoid.", "None", "Further losses", (-5,-1,4), 'Speculative', 'Avoid'),
]

IPO_LIST = [
 # sym, name, ipo_date, ipo_price, sector, status
 ('ANT','Anthropic (Nasdaq: ANT; priced $83 vs $70-78 range, +17.1% day one; $121.64 on Dec 11; 303M insider shares unlocked Dec 15, next 303M Jan 5; joins the Nasdaq-100 Dec 21, JPMorgan est. ~$12.7B index buying; not in our price feed)','2026-11-19',83.00,'ai','Listed'),
 ('RGNA','RegenLab USA (Nasdaq; 2.5M shares at $6-8; ~$18M; StoneX; the only deal on the Renaissance calendar this week, no pricing seen by Dec 16)','2026-12-14',None,'hc','Expected'),
 ('SOUD','Hacker Interstellar (NYSE; $10.50-11.50; range set Dec 10 per StreetAlpha; no date)','2026-12-10',None,'ai','Filed'),
 ('LSTM','Libertystream Infrastructure Partners (Nasdaq; 2.9M shares at $6-8, ~$20M; Lake Street; range set Dec 8; no date)','2026-12-08',None,'pwr','Filed'),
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
 ('RZRA','Rezera ($11-13 range; ~$200M; postponed Nov 13; StreetAlpha still lists the range)','2026-11-12',None,'hc','Postponed'),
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
 ('ETRA','Electra Therapeutics (+23% Dec 16, no news found)','2026-09-18',15.00,'hc','Listed'),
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

# Dec 17 run: x.com can't be fetched (robots). serenitytrades.com/commentary has entries Dec 10-14; serenitystock.com "last seen" stamps end Dec 14;
# trackserenity.com still shows "Updated Dec 6". No posts dated Dec 15-17 could be confirmed. Summaries are our own words; tickers are the trackers' tags.
X_POSTS = [
 ('2026-12-14','AGLT IAM', "Via tracker: says the rough market is punishing big order announcements, while Agility Robotics and Iambic have held up."),
 ('2026-12-14','RKLB VSAT', "Via tracker: reacts to Rocket Lab's reported $591M Flatellite order from Viasat."),
 ('2026-12-14','AAOI NVDA LITE COHR', "Via tracker: criticises AAOI's repeated at-the-market share sales and points to how NVDA, LITE and COHR financed growth instead."),
 ('2026-12-14','AXTI COHR AAOI', "Via tracker: argues AXT's substrate demand and pricing can keep rising into 2028; puts it near 14x annualised Q4 earnings."),
 ('2026-12-14','ANT NVDA', "Via tracker: discusses OpenAI's biotech and humanoid-robot acquisitions and the private funding behind them."),
 ('2026-12-14','LITE COHR MRVL', "Via tracker: makes the case for Sivers' laser capacity while lasers stay the bottleneck."),
 ('2026-12-14','SNDK TSLA', "Via tracker: expects component bottlenecks for humanoid robots and previews a 2027 research push into robotics and biotech."),
 ('2026-12-12','NBIS IREN ANT', "Via tracker: a light day with no new trades; flags signals around an OpenAI IPO and a humanoid-robot moment in Japan."),
 ('2026-12-12','GOOGL AMZN', "Via tracker: cites Musk on superintelligence by 2028 and expects an era of compute and component shortages."),
 ('2026-12-11','MU', "Via tracker: argues the memory upcycle has more staying power than the market expects."),
 ('2026-12-11','ANT', "Via tracker: rates OpenAI's newest model highly for financial research and ties the IPO mood to market conditions."),
 ('2026-12-10','MU', "Via tracker: argues memory prices may stay high longer than the market expects, citing long-term supply deals."),
 ('2026-12-09','AAOI', "Via tracker: summarises AAOI's conference remarks on demand and take-or-pay contracts, and lists what it must deliver for the stock to rise."),
 ('2026-12-09','SPCX AXTI', "Via tracker: cites a Bloomberg report that SpaceX looked at buying ATEX and ties it to his supply-bottleneck thesis."),
 ('2026-12-09','LITE COHR', "Via tracker: predicts hyperscalers will lock up more lower-power lasers."),
 ('2026-12-08','AXTI LITE', "Via tracker: says China's push on high-purity red phosphorus is a new constraint on the InP supply chain."),
 ('2026-12-07','AXTI', "Via tracker: predicts a gallium arsenide substrate squeeze that could hit optical programmes."),
]

EVENTS = [
 ('2026-12-15','Macro','S&P -1.3% to 6,893.46; Dow -1.6%, Nasdaq -0.9%, Russell 2000 -1.3%', "Nov PPI -0.1% on cheaper energy but underlying prices still rising. VIX ~25.3; 10-yr ~4.84%; WTI ~$75.93 (-2%); bitcoin ~$45.1K."),
 ('2026-12-15','AI','Oracle ~+9.5% to ~$108; Nvidia -3.6% to ~$119, lowest close since May 2025', "Reuters: Nvidia halted four China-compliant chips. AMD +1.8%, Broadcom +0.5%."),
 ('2026-12-15','SGX','STI -1.3% to 4,759.52 with the region', "DBS -2.2%, OCBC -1.6%, UOB -1.7%; SATS +2.2% top gainer."),
 ('2026-12-15','IPO','Anthropic lock-up: up to 303M insider shares unlocked', "Next same-size release Jan 5."),
 ('2026-12-16','Macro','S&P +1.2% to ~6,974, Nasdaq +1.5%, Dow +0.4%: best day in weeks', "Nov retail sales flat, but the control group rose 0.7% (0.4% expected). Jan hike odds ~80-83%; Goldman now sees the last hike in January. 10-yr 4.84%; gold -1.7%; bitcoin ~$43-44K. Regional banks ended a 12-day losing streak."),
 ('2026-12-16','AI','Chips surge on Trump-Xi "chip cooperation" report; Micron +7.9% on $8.5B Apple deal', "Philadelphia chip index up nearly 7%. CoreWeave +15%, Ciena +13.7%, SanDisk/Seagate/WDC ~+11%, AMD +9.3%, Nvidia +3.4%. Beijing gave no details; no White House account."),
 ('2026-12-16','SGX','STI -0.1% to 4,754.80 (eighth close below 5,000)', "Venture +2.5% top gainer; Sembcorp +1.6%, ST Engineering +1.0%, OCBC +0.6%; DBS -0.4%; SATS -3%, DFI -4%. 11 up, 17 down."),
 ('2026-12-17','AI','Micron FQ1 results after the close; Lutnick before Senate Banking on export controls (9am ET)', "Micron consensus EPS ~$38.3 on revenue ~$62B; options imply ~8%. Also Nike results; US jobless claims."),
 ('2026-12-17','Macro','ECB and Bank of England decisions', "Goldman expects a BoE hike, then a hold into 2027. Also Norges Bank, Banxico."),
 ('2026-12-17','SGX','Singapore November exports (NODX)', "October NODX was +79.8% y/y."),
 ('2026-12-18','Macro','Bank of Japan decision; quad witching', "Ueda speaks after the decision."),
 ('2026-12-21','IPO','Anthropic joins the Nasdaq-100 before the open', "JPMorgan estimates ~$12.7B of index buying."),
 ('2026-12-21','Energy','Cheniere joins the S&P 500 before the open', "Roivant also joins."),
 ('2026-12-28','SGX','iEdge Singapore Next 50 changes take effect', "Geo Energy, Bumitama Agri and Hutchison Port Holdings Trust in; CSE Global, UltraGreen.ai and Top Glove out."),
 ('2027-01-05','IPO','Anthropic: next ~303M-share lock-up release', ""),
 ('2027-01-14','AI','TSMC Q4 results; JPMorgan, Citi, Wells Fargo, Morgan Stanley, BlackRock results', ""),
 ('2027-01-27','Macro','Fed meeting', "FedWatch ~80-83% odds of another 25bp hike (Fed funds now 4.00-4.25%)."),
]
