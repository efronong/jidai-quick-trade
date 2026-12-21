# Analyst picks for 2026-12-22 SGT, run Tue Dec 22 06:12 SGT (snapshot 2026-12-21 21:10 UTC: SGX = Mon Dec 21 close (16:55 SGT);
# US = Mon Dec 21 at 3:55pm ET, five minutes before the close). No runs on Dec 19-21, so this covers Fri Dec 18 and Mon Dec 21.
# Analyst fields (targets, ratings, revenue growth, forward P/E, earnings dates) are back in the snapshot today; figures below are from it.
# Fields: sym, thesis, catalyst, risk, (low, base, high) % expected move, conviction, setup
# Horizons: long = 12 months, swing = ~4 weeks, intraday = rest of session (US) / next session (SGX), ipo = 6 months.
# Fri Dec 18 US close (NDAQ): S&P 500 +1.46% to 7,301.33; Dow +1.23% to 49,574.63; Nasdaq +1.92% to 24,888.18; Russell 2000 +0.72%; VIX 17.39 (-14.7%).
#   Week: Nasdaq +5.5%, S&P +3.3%. Record ~$7.6T quad-witching expiry plus S&P and Nasdaq-100 rebalances at the close.
#   Micron -6.2% to $806.37 after flagging export-licence pressure on NAND demand; Sandisk -4.4%, WDC -3.9%; Nvidia +2.5% to $141.22. Nike -6.7% on a miss.
#   Bank of Japan raised its rate 25bp to 1.5% (7-2 vote), highest since 1995. 10-yr ~4.98%.
# Mon Dec 21 US close (AP via BNN Bloomberg): S&P 500 +0.7% to 7,349.16 (fourth straight gain); Dow +0.5% to 49,799.83; Nasdaq +0.5% to 25,017.28.
#   10-yr 5.01% (from 4.98%). Brent $90.61 (+0.7%); oil extended last week's ~6% gain as Iran stepped up attacks and Houthis targeted a Saudi port (Yahoo).
#   GM +7.4% (joined the Nasdaq-100); Anthropic -4.2% on its first Nasdaq-100 day after ~+13% Friday; Cars.com +32% on a $17/share Capital One bid.
#   Vistra +6.5% as it studies adding nuclear at Shippingport, PA, with power that could go to Amazon (X-Energy +9.3%). Broadcom +2.4%, AMD -1.5%, Nvidia +0.2%.
#   Senate passed a bill tightening chip exports to China. Viking Therapeutics -28% after AbbVie licensed a rival obesity drug from Raynovent (~$2.2B), denting takeover hopes.
#   Nebius -6.4% after a Cantor Fitzgerald downgrade. Yahoo (intraday): bitcoin ~$44.6K (-4%), gold ~$3,633 (-1.2%), VIX ~17.
# SGX: Fri Dec 18 STI +0.65% to 4,718.21 (Longbridge); Mon Dec 21 STI up about 49 points per a Business Today headline (article not readable).
#   Monday in our snapshot: DBS +2.1% to S$60.52, UOB +1.4%, OCBC +1%; CSE Global +6.6%, UMS +4.9%, Frencken +3.8%, Venture +3.5%.
# This week: US GDP/PCE Wed Dec 23; US early close Thu Dec 24; US and SGX shut Fri Dec 25. Markets price ~80% odds of a 25bp Fed hike on Jan 27 (Newsquawk).
P = {}

# ---------- AI & chips ----------
P[('long','ai','US')] = [
 ('TSM', "Makes almost every leading AI chip, whoever designs it. ~$358, 26% off its high, about 15x forward earnings; analysts see ~65% upside.",
  "Q4 results Jan 14", "Taiwan geopolitics; new US chip-export bill", (-24,13,36), 'High', 'Core holding'),
 ('AVGO', "Broadcom ~$400 (+2.4% Monday), 17% off its high; revenue +97%. Report that it will back much of the funding for OpenAI's custom chips.",
  "Custom-chip ramps (OpenAI, Anthropic, Meta); Q1 results (Mar 3)", "Overbought (RSI 72); customer funding stress", (-25,12,40), 'High', 'Leader, results confirmed'),
 ('NVDA', "Nvidia ~$141.5, 41% off its high at about 8.5x forward earnings; revenue +103%. Up ~25% in six sessions, but some big investors (Dan Niles) are skipping it for 2027.",
  "China licence clarity; CES (Jan); Q4 results Feb 24", "Senate chip-export bill; export probe headlines", (-35,15,50), 'Medium', 'Oversold leader rebounding'),
 ('MU', "Micron ~$801 after -6.2% Friday: beat and raised (revenue +366%), but flagged export-licence pressure on NAND demand. About 4x forward earnings.",
  "HBM sold out for 2027; $36B more buyback", "Memory pricing turns; demand-outlook warning", (-45,11,50), 'Medium', 'Cycle leader, more risk'),
 ('ASML', "Only maker of the most advanced chip-printing machines; ~$1,409, 29% off its high, about 22x forward earnings. -1.8% Monday.",
  "Q4 orders Jan 27", "Machine delays; China export rules", (-22,10,32), 'Medium', 'Quality'),
]
P[('long','ai','SGX')] = [
 ('V03.SI', "Venture +3.5% Monday to S$14.71 (RSI 65), 21% off its high; net cash, low swings. Analysts see ~27% upside.",
  "FY results (Feb 25)", "Slow revenue growth (+7%)", (-12,10,24), 'High', 'Steady value'),
 ('558.SI', "UMS +4.9% Monday to S$1.71, +6% in five days; revenue +61%, 42% off its high. Precision parts for chip-equipment makers.",
  "Chip-equipment spending outlook", "Follows US equipment makers (Lam, AMAT -3% Monday)", (-32,12,44), 'Medium', 'Equipment supplier'),
 ('5DD.SI', "Micro-Mechanics S$2.34 (+1.7% Monday): revenue +45%, 39% off its high.",
  "Q1 FY27 results; US chip rally", "Small and thinly traded", (-24,11,36), 'Medium', 'Growth at a discount'),
 ('E28.SI', "Frencken +3.8% Monday to S$1.66; modules for chip and medical equipment, 53% off its high.",
  "Equipment recovery", "Flat revenue", (-26,10,36), 'Medium', 'Recovery'),
 ('AWX.SI', "AEM +3.1% Monday to S$4.98 but RSI 36 and 56% off its high; revenue doubled in Q3. Analyst targets look stale after the Jefferies cut.",
  "Court filings; FY results (Feb)", "Cohu lawsuit; share loss to Advantest", (-45,6,50), 'Speculative', 'Downgraded, legal overhang'),
]
P[('swing','ai','US')] = [
 ('NVDA', "~25% up in six sessions but RSI only 39 and 41% off its high; the lagging leader of the chip rebound.",
  "CES (Jan); China licence news", "Senate export bill; rally fades", (-15,5,18), 'Medium', 'Rebound'),
 ('AVGO', "+2.4% Monday, +15% in a month (RSI 72); OpenAI chip-funding report.", "Target raises", "Overbought", (-12,2.5,12), 'Medium', 'Post-results strength'),
 ('ORCL', "Oracle +23% in five days (RSI 63), still 51% off its high; rose on the Broadcom-OpenAI funding report.",
  "Backlog conversion; funding clarity", "Cash-burn worries return", (-14,3,15), 'Medium', 'Post-results follow-through'),
 ('MRVL', "Marvell +26% in a month (RSI 64), 45% off its high; ~46% analyst upside.",
  "Custom-chip orders; Q4 results (Mar 4)", "AI hardware selling", (-15,3,15), 'Medium', 'Relative strength'),
 ('COHR', "Coherent +32% in a month (RSI 57); laser shortage supports pricing. -3% Monday.",
  "Optical orders; laser pricing", "AI hardware selling", (-16,3,16), 'Medium', 'Relative strength'),
]
P[('swing','ai','SGX')] = [
 ('V03.SI', "Venture +3.5% (RSI 65), +8% in five days.", "Follow-through", "Profit-taking", (-5,2.5,7), 'High', 'Defensive'),
 ('558.SI', "UMS +4.9% on heavy volume (RSI 44).", "Catch-up with US chips", "Rally fades", (-10,3.5,12), 'Medium', 'Catch-up'),
 ('E28.SI', "Frencken +3.8% on heavy volume (RSI 51).", "Catch-up with US chips", "Flat revenue", (-9,3,10), 'Medium', 'Base building'),
 ('5DD.SI', "Micro-Mechanics +1.7% (RSI 42).", "Results; US chips", "Thin trading", (-8,3,10), 'Medium', 'Range'),
 ('AWX.SI', "AEM +3.1% (RSI 36), still oversold.", "Washout bounce", "More downgrades; lawsuit", (-15,3,16), 'Speculative', 'Oversold bounce'),
]
P[('intraday','ai','US')] = [
 ('AVGO', "+2.4% Monday on the OpenAI chip-funding report (RSI 72).", "Follow-through", "Overbought", (-4,0.2,4), 'Medium', 'Leader'),
 ('NVDA', "Swung between +3.3% and a small loss Monday, ended +0.2%.", "Dip buying", "Export-bill headlines", (-5,0,5), 'Medium', 'Range'),
 ('MU', "-0.8% Monday after -6.2% Friday; about 4x forward earnings.", "Post-results dip buying", "Memory selling continues", (-6,0.2,6), 'Medium', 'Post-results gap'),
 ('ORCL', "+0.4% Monday after +23% in five days.", "Follow-through", "Profit-taking", (-4,0,4), 'Medium', 'Momentum'),
 ('ALAB', "Astera -6.7% Monday (8.6% daily swings); it appears in a Monday headline on JPMorgan's top chip stocks for 2027.", "Bounce", "More selling", (-8,0,8), 'Speculative', 'Bounce watch'),
]
P[('intraday','ai','SGX')] = [
 ('558.SI', "+4.9% Monday on heavy volume; US chip equipment fell ~3% overnight.", "Next session", "Gap fades", (-4,0,4), 'Medium', 'Momentum'),
 ('V03.SI', "+3.5% Monday.", "Next session", "Profit-taking", (-2,0.1,2.5), 'Medium', 'Defensive'),
 ('E28.SI', "+3.8% on heavy volume.", "Next session", "Selling resumes", (-3.5,0,3.5), 'Medium', 'Momentum'),
 ('AWX.SI', "+3.1% Monday; still oversold.", "Next session: bounce", "Lawsuit headlines", (-6,0.3,7), 'Speculative', 'Bounce'),
 ('5DD.SI', "+1.7%.", "Next session", "Thin trading", (-3,0.2,3), 'Medium', 'Range'),
]

# ---------- Health ----------
P[('long','hc','US')] = [
 ('LLY', "Obesity-drug leader: revenue +39%, 9% off its high (RSI 35). AbbVie's entry into obesity (Raynovent deal) adds competition later, not now.",
  "Orforglipron launch; Q4 results (Feb 3)", "Drug-price policy; new rivals", (-16,8,25), 'High', 'Defensive growth'),
 ('VRTX', "Vertex: steady growth (+12%), 7% off its high, low swings; about 26x forward earnings.",
  "Pain-drug launch; kidney data", "Valuation", (-14,8,22), 'Medium', 'Steady growth'),
 ('MRK', "Merck ~$136, about 15x forward earnings, 13% off its high (RSI 38); analysts see ~19% upside.",
  "Keytruda subcutaneous rollout", "Keytruda patent cliff (2028)", (-14,7,19), 'Medium', 'Value'),
 ('MDGL', "Madrigal: liver drug Rezdiffra growing fast (revenue +50%); 24% off its high, +16% in a month (RSI 63). ~51% analyst upside.",
  "Script data; EU rollout", "Competition from GLP-1 drugs", (-22,14,44), 'Medium', 'Growth'),
 ('ARGX', "argenx 5% off its record after the EMPASSION Phase 3 win; revenue +52%, +20% in a month.",
  "Filings for the new drug", "Overbought (RSI 71); little analyst upside", (-20,6,25), 'Medium', 'Growth leader'),
]
P[('long','hc','SGX')] = [
 ('Q0F.SI', "IHH runs hospitals across Asia; analysts see ~45% upside. Deeply oversold (RSI 7), -0.9% Monday.", "Q4 results (Feb 25)", "Currency swings; no floor yet", (-12,10,24), 'Medium', 'Regional leader'),
 ('C2PU.SI', "Parkway Life REIT: hospital leases, 6.5% off its high, lowest swings in the group.", "Dividend; rent reviews", "US 10-yr above 5%", (-10,6,15), 'Medium', 'Defensive income'),
 ('H02.SI', "Haw Par (Tiger Balm) about 10x earnings with a large cash and investment pile; +1.6% Monday, 32% off its high.", "Results (Feb 25)", "Revenue down 8%", (-12,7,17), 'Medium', 'Value'),
 ('AP4.SI', "Riverstone +2.1% Monday on heavy volume (RSI 31); new CEO since Dec 1.", "New CEO's plans", "Glove price competition", (-15,8,22), 'Medium', 'Value'),
 ('BSL.SI', "Raffles Medical +0.6%; 22% off its high.", "Results (Feb 22)", "Shrinking revenue (-7%)", (-10,7,17), 'Medium', 'Recovery'),
]
P[('swing','hc','US')] = [
 ('LLY', "Defensive leader, 9% off its high (RSI 35).", "Orforglipron news", "Money keeps rotating to cyclicals", (-8,3,10), 'High', 'Defensive pullback'),
 ('REGN', "Regeneron 3% off a record (RSI 66), +11.5% in a month.", "Pipeline news", "At the average analyst target", (-9,2,9), 'Medium', 'Relative strength'),
 ('VRTX', "Vertex (RSI 52), steady.", "Pipeline news", "Valuation", (-7,3,9), 'Medium', 'Steady'),
 ('ABBV', "AbbVie (RSI 54) entered obesity with a ~$2.2B Raynovent licence Monday; 4% off its high.", "Deal details", "Drug-price policy", (-7,3,9), 'Medium', 'Defensive'),
 ('INSM', "Sanofi agreed to pay $175 cash; the stock is ~$170.1, a 2.9% gap. Close expected H1 2027.", "Deal approvals", "Deal breaks (falls back toward ~$120)", (-30,1.5,5), 'Medium', 'Merger arbitrage'),
]
P[('intraday','hc','US')] = [
 ('LLY', "Low swings (1.4% a day).", "Defensive bid", "Small range", (-2.5,0.2,2.5), 'High', 'Defensive'),
 ('INSM', "Trades under the $175 cash offer.", "Spread narrows", "Deal risk", (-1,0.1,1), 'High', 'Merger arbitrage'),
 ('ABBV', "+0.7% Monday on its obesity licensing deal.", "Defensive bid", "Small range", (-2,0.1,2), 'Medium', 'Defensive'),
 ('TEM', "Tempus +5.2% Monday, +30% in five days (RSI 65).", "Momentum", "Profit-taking", (-6,0,6), 'Speculative', 'Momentum'),
 ('VKTX', "Viking -28% Monday on 3.7x volume after AbbVie chose a rival obesity drug, denting takeover hopes.", "Dead-cat bounce", "More selling as buyout bets unwind", (-9,0,9), 'Speculative', 'Washout'),
]
P[('swing','hc','SGX')] = [
 ('C2PU.SI', "Parkway Life REIT (RSI 53).", "Defensive bid", "Rates", (-4,2,6), 'Medium', 'Defensive'),
 ('Q0F.SI', "IHH deeply oversold (RSI 7) after a steady slide.", "Results", "Ringgit swings", (-6,3,9), 'Medium', 'Oversold'),
 ('H02.SI', "Haw Par +1.6% (RSI 46); cash-rich.", "Support", "Low growth", (-5,2,6), 'Medium', 'Value'),
 ('BSL.SI', "Raffles Medical (RSI 50).", "Support", "Low growth", (-5,2,6), 'Medium', 'Range'),
 ('AP4.SI', "Riverstone +2.1% on heavy volume (RSI 31).", "New CEO's plans", "Glove prices", (-8,3,10), 'Medium', 'Oversold'),
]
P[('intraday','hc','SGX')] = [
 ('C2PU.SI', "-0.5%.", "Next session", "Rate worries (US 10-yr 5%)", (-1.5,0,1.5), 'Medium', 'Defensive'),
 ('Q0F.SI', "-0.9%; deeply oversold.", "Next session: bounce", "More selling", (-2,0.2,2), 'Medium', 'Bounce watch'),
 ('BSL.SI', "+0.6%.", "Next session", "Small range", (-1.5,0.1,1.5), 'Medium', 'Range'),
 ('H02.SI', "+1.6%.", "Next session", "Small range", (-1.5,0,1.5), 'Medium', 'Range'),
 ('AP4.SI', "+2.1% on heavy volume.", "Next session", "Small range", (-2.5,0,2.5), 'Medium', 'Range'),
]

# ---------- Finance ----------
P[('long','fin','US')] = [
 ('JPM', "Best-run US bank, about 12x forward earnings, 16% off its high (RSI 33); analysts see ~22% upside.", "Q4 results Jan 14", "10-yr above 5%; another Fed hike", (-16,8,22), 'High', 'Core holding'),
 ('V', "Visa: steady growth (+13%), 2% off its high. No crypto or AI exposure.", "Holiday spending", "Card-fee regulation", (-12,6,18), 'High', 'Defensive growth'),
 ('GS', "About 11x forward earnings, 29% off its high. Leads the big tech IPOs and deals.",
  "Q4 results Jan 19; deal fees", "Market swings hit deals", (-24,9,28), 'Medium', 'Cyclical value'),
 ('SE', "Sea: revenue +43%, $1B buyback; +15% in a month (RSI 65) but still 47% off its high. ~70% analyst upside.",
  "Q4 results (Mar 2)", "Credit costs at Monee; competition", (-30,15,50), 'Medium', 'Oversold growth'),
 ('NU', "Nubank: revenue +34%, 31% off its high, about 12x forward earnings.", "Q4 results (Feb 24)", "Brazil credit; strong dollar", (-30,13,45), 'Medium', 'Growth at a discount'),
]
P[('long','fin','SGX')] = [
 ('D05.SI', "DBS +2.1% Monday to S$60.52, back above S$60; RSI 18, 23% off its high, ~27% analyst upside. Selling was about missed results and deposit costs, not credit.",
  "Q4 results (Feb 15); 81-cent quarterly dividend", "Margins keep shrinking; slower loans", (-12,9,18), 'High', 'Income leader on sale'),
 ('O39.SI', "OCBC +1% Monday to S$24.58 (RSI 24); the only local bank to beat in Q3.",
  "Q4 results (Feb 26)", "Margin squeeze", (-11,8,16), 'Medium', 'Income'),
 ('U11.SI', "UOB +1.4% to S$33.99, 24% off its high; cut margin guidance.", "Fee recovery", "More credit provisions", (-12,7,17), 'Medium', 'Oversold income'),
 ('S68.SI', "SGX S$20.18, 21% off its high; volatile markets lift its volumes.", "Monthly volume data", "Valuation (24x earnings)", (-12,8,18), 'Medium', 'Volatility winner'),
 ('AIY.SI', "iFAST: fintech platform, revenue +23%, 35% off its high; ~59% analyst upside.", "HK pension business", "Market-driven volumes", (-18,13,36), 'Medium', 'Growth'),
]
P[('swing','fin','US')] = [
 ('MA', "Mastercard 3% off its high (RSI 48).", "Holiday spending data", "Broad selling", (-7,2.5,7), 'High', 'Steady'),
 ('V', "Visa 2% off its high (RSI 56).", "Holiday spending data", "Broad selling", (-7,2.5,7), 'High', 'Steady'),
 ('JPM', "RSI 33; bank results start Jan 14.", "Oversold bounce", "Rates above 5%", (-9,3,9), 'Medium', 'Oversold quality'),
 ('GS', "RSI 41 into results.", "Results Jan 19", "Risk-off returns", (-10,3,11), 'Medium', 'Rebound'),
 ('SCHW', "Schwab: higher rates lift its interest income; RSI 51, low swings.", "Monthly client metrics", "Market swings", (-8,3,9), 'Medium', 'Rate winner'),
]
P[('swing','fin','SGX')] = [
 ('D05.SI', "DBS RSI 18, bounced 2.1% Monday.", "Oversold bounce; dividend support", "Margin worries", (-6,3.5,8), 'High', 'Oversold income'),
 ('O39.SI', "OCBC RSI 24.", "Oversold bounce", "Margin squeeze", (-6,3,8), 'Medium', 'Oversold rebound'),
 ('U11.SI', "UOB RSI 32.", "Rebound", "Further downgrades", (-6,3,8), 'Medium', 'Oversold rebound'),
 ('S68.SI', "SGX (RSI 44).", "Volume data", "Valuation", (-6,3,9), 'Medium', 'Pullback'),
 ('AIY.SI', "iFAST +1.6% (RSI 39).", "Rebound", "Market-driven volumes", (-8,3,12), 'Medium', 'Oversold growth'),
]
P[('intraday','fin','US')] = [
 ('HOOD', "Robinhood +2.6% Monday, +12% in five days after its bank-charter filing.", "Follow-through", "Bitcoin weakness", (-6,0,6), 'Speculative', 'News momentum'),
 ('V', "Low swings.", "Dip buying", "Small range", (-2,0.1,2), 'High', 'Defensive'),
 ('JPM', "+0.6% Monday; RSI 33.", "Bounce continues", "Rates above 5%", (-2.5,0.2,2.5), 'Medium', 'Bounce'),
 ('GS', "Flat Monday.", "Deal-fee optimism", "Fades", (-3,0.1,3), 'Medium', 'Range'),
 ('COIN', "Coinbase +3.3% Monday even as bitcoin fell ~4% to ~$44.6K.", "Crypto bounce", "Bitcoin keeps falling", (-7,0,6), 'Speculative', 'Reversal attempt'),
]
P[('intraday','fin','SGX')] = [
 ('D05.SI', "+2.1% Monday (RSI 18).", "Next session: follow-through", "Selling resumes", (-2,0.2,2.5), 'High', 'Bounce'),
 ('O39.SI', "+1%.", "Next session", "Margin worries", (-2,0.1,2), 'Medium', 'Bounce'),
 ('U11.SI', "+1.4%.", "Next session", "Margin worries", (-2,0.1,2), 'Medium', 'Bounce'),
 ('S68.SI', "+0.7%.", "Next session", "Small range", (-2,0.1,2), 'Medium', 'Range'),
 ('AIY.SI', "+1.6%.", "Next session", "Risk-off", (-3,0,3), 'Medium', 'Range'),
]

# IPO tab (6-month view), all markets
P[('ipo','all','US')] = [
 ('SPCX', "SpaceX ~$152, 12% above its $135 IPO price, -1.4% Monday (RSI 65); held up after its main lock-up ended Dec 8.",
  "Starship progress; Colossus 3 data centre; orbital data-centre plans", "Valuation (52x); heavy capex; AI funding scare", (-35,9,42), 'Medium', 'Mega-cap IPO'),
 ('CHYM', "Chime (IPO $27) ~$33, 23% above its IPO price, 10% off its high (RSI 44).",
  "Member growth; Q4 results (Feb 24)", "Fintech credit cycle", (-20,7,25), 'Medium', 'Post-IPO uptrend'),
 ('OIG', "Orion180 Insurance (IPO $12) +5.7% Monday to $10.77 on 1.5x volume: revenue +58%, about 14.5x forward earnings.",
  "Q4 results", "Catastrophe losses; small float", (-25,12,38), 'Medium', 'Below IPO price'),
 ('ASBH', "American Savings Bank (IPO $16) at $17.80 (RSI 33); low swings for a new stock, about 10x forward earnings.",
  "Q4 results", "Bank-sector selling", (-14,5,15), 'Medium', 'Steady post-IPO'),
 ('IAM', "Iambic Therapeutics (IPO $16) ~$23.6, +65% in a month; -4.2% Monday as small biotechs sold off with Viking. 10% daily swings.",
  "Pipeline updates", "Spike reverses; small float", (-45,0,40), 'Speculative', 'Parabolic, wait'),
]

# ---------- Power & grid (data-center power) ----------
P[('long','pwr','US')] = [
 ('GEV', "GE Vernova ~$822: gas turbines and grid gear sold out for years, revenue +27%. 30% off its high; ~35% analyst upside.", "Q4 results Jan 27", "AI-funding doubts; valuation (31x)", (-28,11,38), 'High', 'Quality at a discount'),
 ('VST', "Vistra +6.5% Monday to ~$149: studying new nuclear at Shippingport, PA with power that could go to Amazon. About 15x forward earnings, 17% off its high.",
  "Amazon/X-Energy project details; power deals", "Project is only a study; power prices", (-25,11,34), 'High', 'Value with a catalyst'),
 ('CEG', "Constellation ~$281 (+2.6% Monday), +19% in five days; beat Q3 and raised guidance. 23% off its high.", "New long-term power deals", "Data-centre politics; PJM rules", (-22,9,28), 'Medium', 'Beat and raise'),
 ('PWR', "Quanta builds the grid: revenue +57%, 16% off its high. Less tied to any one AI customer.", "Utility capex plans", "Valuation (30x)", (-25,8,30), 'Medium', 'Grid builder'),
 ('ETN', "Eaton: electrical gear for data centres and utilities, 27% off its high; ~30% analyst upside.", "Q4 results Feb 2", "Data-centre orders slowing", (-22,10,28), 'Medium', 'Quality at a discount'),
]
P[('long','pwr','SGX')] = [
 ('U96.SI', "Sembcorp S$6.37 after a run on the JPMorgan upgrade; about 10x earnings, but RSI 85 and only ~6% below analyst targets.", "New contracts", "Overbought; little upside to targets", (-12,6,16), 'High', 'Upgraded value'),
 ('BN4.SI', "Keppel +2.2% Monday to S$8.69: power, data centres and asset management; 34% off its high.", "M1 deal terms; asset sales", "Execution", (-14,10,25), 'Medium', 'Value'),
 ('DCRU.SI', "Digital Core REIT: US data-centre REIT, cheap on earnings; RSI 61.", "Leasing news", "US 10-yr above 5%", (-18,9,26), 'Medium', 'Deep value'),
 ('AJBU.SI', "Keppel DC REIT: data-centre rents, 15% off its high; +1% Monday.", "Dividend", "Rates", (-10,7,17), 'Medium', 'Income'),
 ('544.SI', "CSE Global +6.6% Monday to S$0.805 on heavy volume; electrification and data-centre work, 55% off its high. Leaves the iEdge Next 50 on Dec 28.", "New orders", "Index-exit selling; small and volatile", (-30,10,45), 'Speculative', 'Recovery'),
]
P[('swing','pwr','US')] = [
 ('VST', "Vistra +6.5% Monday on the Amazon nuclear study (RSI 68).", "Project details", "Gap fades", (-12,4,15), 'Medium', 'News momentum'),
 ('NRG', "NRG +16% in a month (RSI 63).", "Power deals", "Power prices", (-13,4,15), 'Medium', 'Trend'),
 ('GEV', "+17% in five days (RSI 53); still 30% off its high.", "AI-power rebound", "Rally fades", (-13,3.5,14), 'Medium', 'Rebound'),
 ('CEG', "+19% in five days (RSI 63).", "Power deals", "Data-centre politics", (-12,3,13), 'Medium', 'Rebound'),
 ('NEE', "NextEra: lowest swings in the group; RSI 37.", "Defensive rotation", "Rates above 5%", (-6,2,7), 'Medium', 'Oversold defensive'),
]
P[('swing','pwr','SGX')] = [
 ('U96.SI', "Sembcorp RSI 85 after the upgrade run.", "Contract news", "Profit-taking", (-6,1,6), 'Medium', 'Upgrade momentum'),
 ('BN4.SI', "Keppel +2.2% (RSI 56).", "Deal details; asset sales", "Execution", (-7,3,10), 'Medium', 'Rebound'),
 ('AJBU.SI', "Keppel DC REIT +1% (RSI 56).", "Dividend support", "Rates", (-5,2,6), 'Medium', 'Range'),
 ('DCRU.SI', "Digital Core REIT +1.2% (RSI 61).", "Support", "US rates", (-9,2,8), 'Medium', 'Rebound'),
 ('544.SI', "CSE Global +6.6% on heavy volume; index exit Dec 28.", "New orders", "Index-exit selling", (-15,1,14), 'Speculative', 'Base building'),
]
P[('intraday','pwr','US')] = [
 ('VST', "+6.5% Monday on 1.5x volume.", "Follow-through", "Gap fade", (-4,0.2,4), 'Medium', 'News momentum'),
 ('CEG', "+2.6% Monday with the nuclear names.", "Follow-through", "AI power selling", (-4,0.1,4), 'Medium', 'Momentum'),
 ('GEV', "+0.5% Monday.", "Dip buying", "Range", (-4,0.1,4), 'Medium', 'Range'),
 ('VRT', "Vertiv +1.7% Monday; 48% off its high.", "AI data-centre rebound", "Gap fade", (-6,0,6), 'Medium', 'Rebound'),
 ('NEE', "Low swings (RSI 37).", "Defensive bid", "Rates", (-1.5,0.1,1.5), 'Medium', 'Defensive'),
]
P[('intraday','pwr','SGX')] = [
 ('U96.SI', "+0.3% on heavy volume; RSI 85.", "Next session", "Overbought", (-2,0,2), 'Medium', 'Momentum'),
 ('BN4.SI', "+2.2%.", "Next session", "Trend down", (-2,0.1,2), 'Medium', 'Range'),
 ('AJBU.SI', "+1%.", "Next session", "Rate worries for REITs", (-1.2,0,1.2), 'Medium', 'Range'),
 ('DCRU.SI', "+1.2%.", "Next session", "Thin trading", (-2.5,0.1,2.5), 'Medium', 'Range'),
 ('544.SI', "+6.6% on heavy volume; leaving the Next 50.", "Next session", "Index selling", (-4,-0.3,4), 'Speculative', 'Range'),
]

# ---------- Defence & industrials ----------
P[('long','def','US')] = [
 ('GE', "GE Aerospace: jet-engine services boom, revenue +16%, 8% off its high; +2.9% Monday.", "Q4 results Jan 21", "Valuation (37x)", (-16,10,26), 'High', 'Quality'),
 ('RTX', "RTX: missiles and engines, revenue +11%, steady; 9% off its high. Iran and Houthi attacks keep air-defence demand high.", "Q4 results Jan 26", "Engine issues; Mideast easing", (-12,9,23), 'High', 'Core defence'),
 ('HWM', "Howmet: jet-engine parts, revenue +29%; 16% off its high, +13% in a month.", "Aerospace build rates", "Valuation (37x)", (-20,11,30), 'Medium', 'Growth at a discount'),
 ('LHX', "L3Harris: space and missile sensors, 28% off its high; +3.2% Monday.", "Golden Dome contracts", "Budget fights", (-15,11,28), 'Medium', 'Value'),
 ('AVAV', "AeroVironment +4.3% Monday, +49% in a month after a beat and raise (backlog $2.0B); still 64% off its high.", "Drone and counter-drone orders", "Overbought (RSI 72); volatile", (-32,10,42), 'Speculative', 'Turnaround confirmed'),
]
P[('long','def','SGX')] = [
 ('S63.SI', "ST Engineering +2.2% Monday to S$9.16: record S$37.7B order book, revenue +11%; 20% off its high.", "Contract wins; FY results (Feb 26)", "Valuation (24x)", (-12,12,26), 'High', 'Quality on a dip'),
 ('BS6.SI', "Yangzijiang Shipbuilding about 7.5x earnings, revenue +36%; RSI 65, 15% off its high.", "New ship orders", "US port fees on Chinese ships", (-18,12,30), 'Medium', 'Value with momentum'),
 ('S59.SI', "SIA Engineering: aircraft maintenance, 25% off its high.", "Air travel", "Revenue falling (-11%)", (-10,10,24), 'Medium', 'Recovery'),
 ('C52.SI', "ComfortDelGro about 13.5x earnings, flat Monday.", "Overseas contracts", "Slow growth", (-10,7,16), 'Medium', 'Steady'),
 ('H22.SI', "Hong Leong Asia: engines and building materials at about 7x earnings, 54% off its high.", "Results (Feb)", "China demand; no floor yet", (-28,14,50), 'Speculative', 'Deep value'),
]
P[('swing','def','US')] = [
 ('RTX', "RTX (RSI 58), low swings; Mideast attacks stepped up.", "Air-defence orders", "Money rotates to tech", (-6,2,7), 'Medium', 'Steady'),
 ('GD', "General Dynamics 5% off its high (RSI 56).", "Defence budget; jet deliveries", "Money rotates to tech", (-6,2.5,8), 'Medium', 'Trend'),
 ('HWM', "Howmet +13% in a month (RSI 69).", "Aerospace build rates", "Profit-taking", (-9,3,10), 'Medium', 'Momentum'),
 ('LMT', "Lockheed (RSI 55); low swings.", "Defence budget", "Budget fights", (-7,2.5,8), 'Medium', 'Range'),
 ('KTOS', "Kratos +3.8% Monday, 73% off its high (RSI 66); ~100% analyst upside.", "Drone contracts", "Dilution", (-18,4,20), 'Speculative', 'Rebound'),
]
P[('swing','def','SGX')] = [
 ('S63.SI', "ST Engineering +2.2% (RSI 63).", "Contract wins", "Holder selling", (-6,3.5,10), 'Medium', 'Trend'),
 ('BS6.SI', "Yangzijiang +0.7% (RSI 65).", "Orders", "Profit-taking; trade fees", (-8,3,10), 'Medium', 'Momentum'),
 ('S59.SI', "SIA Engineering +1.1% (RSI 53).", "Air travel", "Slow growth", (-6,2.5,7), 'Medium', 'Recovery'),
 ('C52.SI', "ComfortDelGro flat (RSI 48).", "Rebound", "Slow growth", (-6,2,6), 'Medium', 'Range'),
 ('H22.SI', "Hong Leong Asia +1.1% (RSI 43).", "Bounce", "China demand", (-12,3,14), 'Speculative', 'Base building'),
]
P[('intraday','def','US')] = [
 ('RTX', "+1.8% Monday as Mideast attacks stepped up.", "Defensive bid", "Small range", (-2,0.1,2), 'High', 'Defensive'),
 ('LHX', "+3.2% Monday; low swings.", "Follow-through", "Small range", (-2,0.1,2), 'Medium', 'Momentum'),
 ('NOC', "+1.1% Monday; low swings.", "Dip buying", "Small range", (-2,0.1,2), 'Medium', 'Defensive'),
 ('AVAV', "+4.3% Monday (8% daily swings).", "Follow-through", "Gap fade", (-9,0,8), 'Speculative', 'Momentum'),
 ('AXON', "Axon +45% in a month (RSI 82).", "Momentum", "Profit-taking", (-5,-0.2,5), 'Speculative', 'Overbought'),
]
P[('intraday','def','SGX')] = [
 ('S63.SI', "+2.2%.", "Next session", "Small range", (-2,0.1,2), 'Medium', 'Momentum'),
 ('BS6.SI', "+0.7%.", "Next session", "Profit-taking", (-2.5,0,2.5), 'Medium', 'Momentum'),
 ('S59.SI', "+1.1%.", "Next session", "Small range", (-1.5,0.1,1.5), 'Medium', 'Range'),
 ('C52.SI', "Flat.", "Next session", "Small range", (-2,0,2), 'Medium', 'Range'),
 ('H22.SI', "+1.1%.", "Next session", "Thin trading", (-3,0,3), 'Speculative', 'Range'),
]

# ---------- Energy (oil and gas) ----------
P[('long','nrg','US')] = [
 ('LNG', "Cheniere: US gas exports on long contracts, so less tied to crude; joined the S&P 500 Monday and rose 2.7%. 5% off its high.", "New export capacity", "Gas price swings; post-inclusion fade", (-15,7,20), 'High', 'Steady'),
 ('XOM', "Exxon ~$156 (RSI 40), about 13x forward earnings; Brent above $90 as Iran stepped up attacks.", "Buybacks", "Oil falls back if Mideast risk eases", (-17,7,20), 'Medium', 'Core energy'),
 ('CVX', "Chevron: revenue +35%, 13% off its high (RSI 38).", "Hess integration; buybacks", "Oil falls back", (-18,7,22), 'Medium', 'Core energy'),
 ('EOG', "EOG: about 9x forward earnings, revenue +43%, 13% off its high (RSI 35).", "Buybacks", "Oil price drop", (-20,6,22), 'Medium', 'Value'),
 ('FANG', "Diamondback: low-cost Permian producer at about 8x forward earnings; ~36% analyst upside.", "Buybacks", "Oil price drop", (-24,8,30), 'Speculative', 'Value, oil-sensitive'),
]
P[('long','nrg','SGX')] = [
 ('BN4.SI', "Keppel: energy infrastructure, data centres and asset management; 34% off its high, +2.2% Monday.", "Asset sales; M1 deal terms", "Execution", (-13,10,22), 'Medium', 'Value'),
 ('5E2.SI', "Seatrium S$1.32 (RSI 65), 47% off its high; -15% in a month. JPMorgan upgraded to Neutral (Dec 8).", "New orders; offshore wind work", "Contract delays", (-24,8,30), 'Speculative', 'Recovery attempt'),
 ('RE4.SI', "Geo Energy S$0.475, +14% in five days; joins the iEdge Next 50 on Dec 28. About 7.5x forward earnings.", "Index buying; firm coal prices", "Indonesian policy risk; volatile", (-35,6,40), 'Speculative', 'Index add'),
 ('5LY.SI', "Marco Polo Marine +4.1% Monday to S$0.101 after a profit warning.", "FY results", "Profit falling; thin trading", (-30,3,30), 'Speculative', 'Broken growth'),
 ('5WH.SI', "Rex International in a long downtrend (-78% from its high). No setup.", "None", "Further losses", (-32,-6,20), 'Speculative', 'Avoid'),
]
P[('swing','nrg','US')] = [
 ('SLB', "SLB +7% in five days (RSI 37), 24% off its high; ~35% analyst upside.", "Oil above $80", "Oil falls back", (-9,3,10), 'Medium', 'Oversold bounce'),
 ('PSX', "Phillips 66: refiner, revenue +46%; RSI 48.", "Refining margins", "Demand slowdown", (-9,3,11), 'Medium', 'Refiner'),
 ('XOM', "Exxon RSI 40; Brent above $90.", "Oil bid", "Oil falls back", (-7,2.5,7), 'Medium', 'Oversold quality'),
 ('CVX', "Chevron RSI 38.", "Oil bid", "Oil falls back", (-7,2.5,7), 'Medium', 'Oversold quality'),
 ('COP', "ConocoPhillips +2% Monday, RSI 37.", "Oil bid", "Oil falls back", (-9,2.5,9), 'Medium', 'Oversold'),
]
P[('intraday','nrg','US')] = [
 ('XOM', "+1% Monday with Brent ~$90.6.", "Oil bid", "Oil reverses", (-2.5,0.1,2.5), 'Medium', 'Momentum'),
 ('CVX', "+1.8% Monday.", "Oil bid", "Oil reverses", (-2.5,0.1,2.5), 'Medium', 'Momentum'),
 ('LNG', "+2.7% on its first S&P 500 day.", "Index demand", "Sell-the-news", (-2.5,0,2.5), 'Medium', 'Index add'),
 ('SLB', "+2.1% Monday (RSI 37).", "Bounce", "Oil reverses", (-4,0.1,4), 'Speculative', 'Bounce'),
 ('HAL', "+2.3% Monday, +12% in five days (RSI 36).", "Bounce", "Oil reverses", (-5,0.1,5), 'Speculative', 'Bounce'),
]
P[('swing','nrg','SGX')] = [
 ('RE4.SI', "Geo Energy flat Monday after +14% in five days; Next 50 inclusion Dec 28.", "Index buying", "Gives back after inclusion", (-15,3,18), 'Speculative', 'Index add'),
 ('BN4.SI', "Keppel +2.2% (RSI 56).", "Deal details", "Execution", (-7,3,10), 'Medium', 'Rebound'),
 ('5E2.SI', "Seatrium +0.8% on heavy volume (RSI 65).", "Orders", "More selling", (-12,4,14), 'Speculative', 'Rebound'),
 ('5LY.SI', "Marco Polo Marine +4.1% (RSI 53).", "Results detail", "More selling", (-15,2,15), 'Speculative', 'Post-warning'),
 ('5WH.SI', "Rex International: penny stock, no setup.", "None", "Further losses", (-12,-2,8), 'Speculative', 'Avoid'),
]
P[('intraday','nrg','SGX')] = [
 ('RE4.SI', "Flat Monday; index add Dec 28.", "Next session", "Profit-taking", (-6,0,6), 'Speculative', 'Index add'),
 ('5E2.SI', "+0.8% on heavy volume; oil firmer overnight.", "Next session", "Selling resumes", (-4,0.2,4), 'Speculative', 'Range'),
 ('BN4.SI', "+2.2%.", "Next session", "Trend down", (-2,0.1,2), 'Medium', 'Range'),
 ('5LY.SI', "+4.1%.", "Next session", "Thin trading", (-5,0,5), 'Speculative', 'Range'),
 ('5WH.SI', "Penny stock in a downtrend; avoid.", "None", "Further losses", (-5,-1,4), 'Speculative', 'Avoid'),
]

IPO_LIST = [
 # sym, name, ipo_date, ipo_price, sector, status
 ('ANT','Anthropic (Nasdaq: ANT; priced $83 vs $70-78 range, +17.1% day one; ~+13% Fri Dec 18 then -4.2% Mon Dec 21, its first day in the Nasdaq-100 (AP); JPMorgan est. ~$12.8B index buying; next ~303M-share lock-up release Jan 5; not in our price feed)','2026-11-19',83.00,'ai','Listed'),
 ('YHTE','Primagrove ($4-6, 6.3M shares, ~$31.5M; MarketBeat dated Dec 21; pricing not confirmed. IPOScoop: no IPOs set to price this week)','2026-12-21',None,'fin','Expected'),
 ('FFM','Fairmount Biotech Opportunities (stock-only SPAC; 7.5M shares at $10, ~$75M; Jefferies; priced, trading from Dec 18 per IPOScoop)','2026-12-18',10.00,'hc','Listed'),
 ('LARSU','Laris Growth Acquisition (SPAC; 15M units at $10, ~$150M; BTIG; priced, trading from Dec 18 per IPOScoop)','2026-12-18',10.00,'fin','Listed'),
 ('LIS','LIS Technologies (Nasdaq; 3.1M shares at $5-7, ~$18.6M; MarketBeat date Dec 16 links a pricing announcement; final price not confirmed by us)','2026-12-16',None,'pwr','Expected'),
 ('KACQ.U','Kartoon Studios Acquisition (SPAC; NYSE; 11.5M units at $10, ~$115M, dated Dec 16 on MarketBeat; pricing not confirmed)','2026-12-16',10.00,'fin','Expected'),
 ('RGNA','RegenLab USA (Nasdaq; 2.5M shares at $6-8; ~$18M; StoneX; no longer on MarketBeat or IPOScoop calendars as of Dec 20-21)','2026-12-14',None,'hc','Expected'),
 ('SOUD','Hacker Interstellar (NYSE; $10.50-11.50; range set Dec 10 per StreetAlpha; no date)','2026-12-10',None,'ai','Filed'),
 ('LSTM','Libertystream Infrastructure Partners (Nasdaq; 2.9M shares at $6-8, ~$20M; Lake Street; range set Dec 8; no date)','2026-12-08',None,'pwr','Filed'),
 ('TRCX','Tracx Logis (terms filed: $18-22, 1.0M shares, ~$20M, Nasdaq; MarketBeat date Dec 7; not confirmed priced)','2026-12-07',None,'ai','Filed'),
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
 ('RZRA','Rezera ($11-13 range; ~$200M; postponed Nov 13; StreetAlpha still lists the range)','2026-11-12',None,'hc','Postponed'),
 ('VVVV','vVardis (dental tech; NYSE; priced below range, -8% on day one)','2026-11-13',18.00,'hc','Listed'),
 ('WWB','Windward Bio (Nasdaq; priced at midpoint, +68% on day one)','2026-11-13',17.00,'hc','Listed'),
 ('AGLT','Agility Robotics (merger listing with Churchill Capital XI; holders approved Nov 2; close not confirmed)','2026-11-05',None,'ai','Expected'),
 ('LYCA','Lycia Therapeutics','2026-10-23',18.00,'hc','Listed'),
 ('CTY','City Therapeutics (-18% Dec 21; no news found)','2026-10-16',18.00,'hc','Listed'),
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

# Dec 22 run: x.com can't be fetched (robots). LunarCrush's creator page (updated Dec 21 00:00 UTC) lists top posts by engagement, newest Dec 19-20;
# trackserenity.com still shows "Updated Dec 6"; semiconstocks.com last checked Dec 15. Earlier items are from previous runs.
# Summaries are our own words; tickers are the trackers' tags. A Dec 20 reply about X view counts (not market-related) is left out.
X_POSTS = [
 ('2026-12-19','HSAI', "Via tracker (LunarCrush): points to Robosense's +309% robotics-lidar growth and Hesai's +51% as a read-through for robot demand; a second post says the 'physical AI' era has arrived, citing a Chinese humanoid robot doing backflips."),
 ('2026-12-17','RMBS', "Via tracker (LunarCrush): shares a 'QC exposure' basket of chip and memory names: Rambus plus Taiwan's Nuvoton, eMemory and Winbond."),
 ('2026-12-16','GOOGL', "Via tracker (LunarCrush): notes Google's new cybersecurity-focused model and expects more domain-specific frontier models."),
 ('2026-12-16','NVDA', "Via tracker (LunarCrush): calls the market depressing as Nvidia sold off with everything else (the day before its +12% rebound)."),
 ('2026-12-16','AMZN', "Via tracker (LunarCrush): names Amazon his favourite Mag 7 stock because AI and physical AI can cut its operating costs."),
 ('2026-12-14','AGLT IAM', "Via tracker: says the rough market is punishing big order announcements, while Agility Robotics and Iambic have held up."),
 ('2026-12-14','AAOI NVDA LITE COHR', "Via tracker: criticises AAOI's repeated at-the-market share sales and points to how NVDA, LITE and COHR financed growth instead."),
 ('2026-12-14','AXTI COHR AAOI', "Via tracker: argues AXT's substrate demand and pricing can keep rising into 2028; puts it near 14x annualised Q4 earnings."),
 ('2026-12-14','LITE COHR MRVL', "Via tracker: makes the case for Sivers' laser capacity while lasers stay the bottleneck."),
 ('2026-12-14','SNDK TSLA', "Via tracker: expects component bottlenecks for humanoid robots and previews a 2027 research push into robotics and biotech."),
 ('2026-12-12','GOOGL AMZN', "Via tracker: cites Musk on superintelligence by 2028 and expects an era of compute and component shortages."),
 ('2026-12-11','MU', "Via tracker: argues the memory upcycle has more staying power than the market expects."),
 ('2026-12-10','MU', "Via tracker: argues memory prices may stay high longer than the market expects, citing long-term supply deals."),
]

EVENTS = [
 ('2026-12-18','Macro','S&P +1.46% to 7,301.33, Nasdaq +1.92%, Dow +1.23%; VIX 17.4', "Record ~$7.6T quad-witching expiry plus index rebalances. Week: Nasdaq +5.5%, S&P +3.3%. 10-yr ~4.98%."),
 ('2026-12-18','Macro','Bank of Japan hikes 25bp to 1.5%, highest since 1995', "7-2 vote; two members wanted to hold."),
 ('2026-12-18','AI','Micron -6.2% to $806 after flagging export-licence pressure on NAND demand', "Sandisk -4.4%, WDC -3.9%; Nvidia +2.5%. Nike -6.7% on a miss."),
 ('2026-12-18','SGX','STI +0.65% to 4,718.21', "DBS +0.3%, OCBC +0.5%, UOB +1.4%; SIA -1.8%."),
 ('2026-12-21','Macro','S&P +0.7% to 7,349.16 (fourth straight gain), Dow +0.5%, Nasdaq +0.5%', "10-yr 5.01%. Brent $90.61 as Iran stepped up attacks and Houthis targeted a Saudi port. Senate passed a bill tightening chip exports to China."),
 ('2026-12-21','Power','Vistra +6.5% on a nuclear study at Shippingport, PA that could supply Amazon', "X-Energy +9.3%."),
 ('2026-12-21','Health','Viking Therapeutics -28% after AbbVie licenses a rival obesity drug from Raynovent (~$2.2B)', "Takeover hopes for Viking fade."),
 ('2026-12-21','IPO','Anthropic -4.2% on its first Nasdaq-100 day; GM +7.4% also joined', "Cheniere joined the S&P 500 (+2.7%). Cars.com +32% on a $17/share Capital One bid."),
 ('2026-12-21','SGX','STI up about 49 points (Business Today headline)', "DBS +2.1% back above S$60; CSE Global +6.6%, UMS +4.9%."),
 ('2026-12-23','Macro','US Q3 GDP (3rd est., ~4.3% expected), Nov PCE (core ~+0.2% m/m), durable goods, new home sales', "8:30am ET = 9:30pm SGT."),
 ('2026-12-24','Macro','US early close for Christmas Eve; US jobless claims; Tokyo CPI', "Tokyo core CPI expected to speed up to ~3.2%."),
 ('2026-12-25','Macro','Christmas: US, UK, European and SGX markets closed', ""),
 ('2026-12-28','SGX','iEdge Singapore Next 50 changes take effect', "Geo Energy, Bumitama Agri and Hutchison Port Holdings Trust in; CSE Global, UltraGreen.ai and Top Glove out."),
 ('2027-01-05','IPO','Anthropic: next ~303M-share lock-up release', ""),
 ('2027-01-14','AI','TSMC Q4 results; JPMorgan, Citi, Wells Fargo, Morgan Stanley, BlackRock results', ""),
 ('2027-01-27','Macro','Fed meeting', "Markets price ~80% odds of another 25bp hike (Newsquawk)."),
]
