# Analyst picks for 2026-12-01 SGT (snapshot 2026-11-30 19:45 UTC: US Mon Nov 30 at 2:45pm ET, SGX close Mon Nov 30). Fields: sym, thesis, catalyst, risk, (low, base, high) % expected move, conviction, setup
# Horizons: long = 12 months, swing = ~4 weeks, intraday = rest of session (US) / next session (SGX), ipo = 6 months.
# US one-day moves below are from the 2:45pm ET snapshot; the final close may differ slightly.
# Fri Nov 27 half-day: S&P +1.6% to 7,297.49, Nasdaq +2.3% to 24,129.50, Dow +1.2% to 50,774.94; VIX 24.
# Mon Nov 30 close: S&P +0.65% to 7,344.73, Nasdaq +1.45% to 24,479.21, Dow +0.1% to 50,823.73; VIX 21.7; 10-yr ~4.92%; WTI ~$83.
# Still the worst November for the S&P and Nasdaq since 2008. Memory and storage led Monday (MU, WDC, STX +8-10%) after a KB note on AI memory demand;
# Anthropic (ANT) ~+10%, back above $100; software fell after Amodei said Anthropic will replace many outside tools with its own.
# Summit's ivonescimab beat Keytruda + chemo in a Phase 3 lung trial (SMMT +80-90%). OPEC pushed its output decision to June 2027.
# Week ahead: ISM and job openings Tue; Huang briefs three House committees Tue and testifies to Senate Banking Thu; Marvell and Credo report Tue;
# November jobs Fri Dec 4 (~80k expected); Fed Dec 9 with a 25bp hike priced.
# SGX Mon: STI -0.1% to 4,988.56 (324 up / 248 down). AEM -10.8% to S$5.43 after Cohu sued over alleged trade-secret theft (AEM says the claims lack
# merit and kept FY2026 guidance). Seatrium -3.9% to S$1.24 (worst STI stock again); Jardine Matheson +2.7%; UMS +4.3%; banks flat to slightly up.
# Base cases still discount analyst targets heavily: many were set before the November slide.
P = {}

# ---------- AI & chips ----------
P[('long','ai','US')] = [
 ('TSM', "Makes almost every leading AI chip, whoever designs it. Revenue +51% at about 15x forward earnings; up 15% in five days but still 24% below its high.",
  "November sales (~Dec 10); Q4 results Jan 14", "Taiwan geopolitics; US chip-access rules", (-20,15,36), 'High', 'Core holding'),
 ('AVGO', "Custom AI chips plus networking: revenue +86% at about 16x forward earnings, 32% off its high. Rose ~5% Monday ahead of results.",
  "Q4 results Dec 9", "Lumpy custom-chip orders", (-24,16,42), 'High', 'Leader at a discount'),
 ('NVDA', "About 9x forward earnings after revenue +103%; up 20% in five days but flat Monday as Huang heads to Congress (RSI 39).",
  "Estimate upgrades; CES and GTC news", "Huang hearings this week; board probe; export rules", (-28,18,50), 'High', 'Leader, cheap'),
 ('MU', "Memory is still the tightest part of AI servers: revenue +379% at about 3x forward earnings. +8.5% Monday after a KB note said HBM will take about a third of DRAM wafers.",
  "FQ1 results Dec 17", "Softer NAND pricing in 2027; 8-9% daily swings", (-42,15,55), 'Medium', 'Cycle leader, more risk'),
 ('COHR', "Coherent: ~$20B multi-year optics deals and a $2B buyback; about 14x forward earnings. Up 30% in five days, now 43% off its high.",
  "Buyback; FQ2 results (Feb)", "9% daily swings; gives back the bounce", (-35,15,52), 'Medium', 'Optics leader'),
]
P[('long','ai','SGX')] = [
 ('V03.SI', "Venture: net cash, about 15x earnings, low volatility; analysts see about 33% upside. Eased 1% Monday.",
  "Analyst upgrades", "Slow revenue growth (+7%)", (-12,11,25), 'High', 'Steady value'),
 ('558.SI', "UMS makes precision parts for chip-equipment makers: revenue +61%, about 16x earnings. +4-5% Monday, the best Next 50 stock, as US chips rebounded.",
  "Chip-equipment spending outlook", "Still 41% off its high; follows US equipment makers", (-30,13,45), 'Medium', 'Equipment supplier'),
 ('5DD.SI', "Micro-Mechanics: revenue +45%, 41% off its high, about 19x earnings.",
  "Q1 FY27 results", "Small and thinly traded", (-24,12,36), 'Medium', 'Growth at a discount'),
 ('AWX.SI', "AEM fell ~11% Monday to about S$5.40 after Cohu sued, alleging trade-secret theft tied to former staff including its CEO. AEM says the claims lack merit and kept FY2026 guidance. Revenue doubled in Q3; about 16x earnings.",
  "Court filings; FY results (Feb)", "Lawsuit could drag on or seek an injunction; one large customer", (-45,10,55), 'Speculative', 'Legal overhang'),
 ('E28.SI', "Frencken builds modules for chip and medical equipment; 55% off its high at about 13x earnings. +1.9% Monday.",
  "Equipment recovery", "Flat revenue", (-26,10,36), 'Medium', 'Recovery'),
]
P[('swing','ai','US')] = [
 ('AVGO', "+~5% Monday into its Dec 9 results; less stretched than memory after the rebound (RSI 52).",
  "Q4 results Dec 9", "Results disappoint", (-13,6,18), 'Medium', 'Into results'),
 ('MU', "Leads the memory rebound (+18% in five days); results Dec 17 fall inside the window.",
  "FQ1 results Dec 17", "Memory pricing worries return", (-20,7,25), 'Medium', 'Into results'),
 ('TSM', "+15% in five days, RSI 45; chips are excluded from the proposed tariffs.", "November sales ~Dec 10", "Chip selling returns", (-11,5,15), 'Medium', 'Quality'),
 ('NVDA', "Flat Monday while peers rose; Huang's House briefing (Tue) and Senate hearing (Thu) could clear the air or add risk.",
  "Hearings pass quietly; upgrades", "Hearing headlines", (-15,6,20), 'Medium', 'Laggard catch-up'),
 ('MRVL', "+4-7% Monday into results Tuesday after the close; 54% off its high.", "Results Dec 1", "Guide disappoints", (-20,5,22), 'Speculative', 'Into results'),
]
P[('swing','ai','SGX')] = [
 ('V03.SI', "Venture RSI 46; the steadiest name in the group.", "Analyst upgrades", "Low growth", (-6,3,9), 'High', 'Range'),
 ('558.SI', "UMS +4-5% Monday (RSI 52) after a 23% one-month drop.", "Equipment read-across", "US chips fade again", (-15,5,16), 'Medium', 'Rebound'),
 ('5DD.SI', "Micro-Mechanics RSI 55; eased 1.7% Monday.", "Results", "Thin trading", (-10,4,12), 'Medium', 'Support'),
 ('E28.SI', "Frencken +1.9% Monday (RSI 41).", "Bounce", "Flat revenue", (-12,4,14), 'Speculative', 'Oversold rebound'),
 ('AWX.SI', "AEM -11% on the Cohu lawsuit; near its Nov 20 low of S$5.56.", "Holds the low; company rebuttal", "More legal headlines", (-20,3,20), 'Speculative', 'Washout watch'),
]
P[('intraday','ai','US')] = [
 ('MU', "+8.5% Monday on the KB memory note.", "Momentum carries", "Profit-taking after +18% in five days", (-5,0.3,5), 'Medium', 'Momentum'),
 ('WDC', "+10% Monday, +23% in five days (RSI 57).", "Storage momentum", "Gap fades", (-5,0.2,5), 'Speculative', 'Momentum'),
 ('MRVL', "Reports after the close today; ran up Monday.", "Pre-results positioning", "Sell-the-news ahead of print", (-4,0.2,4), 'Speculative', 'Into results'),
 ('NVDA', "Flat Monday while chips rose; Huang briefs House committees today.", "Catch-up if the briefing is quiet", "Hearing headlines", (-4,0.2,4), 'Medium', 'Laggard'),
 ('SNDK', "Fell ~4% Monday while other memory names jumped (RSI 29).", "Catch-up bounce", "NAND price worries", (-6,0,6), 'Speculative', 'Laggard, oversold'),
]
P[('intraday','ai','SGX')] = [
 ('558.SI', "Rose 4-5% Monday with US chips.", "Next session: follow-through", "Fades", (-4,0.4,4), 'Medium', 'Momentum'),
 ('E28.SI', "Rose 1.9%.", "Next session", "Thin trading", (-3,0.3,3), 'Medium', 'Bounce'),
 ('V03.SI', "Eased 1% (RSI 46).", "Next session", "Small range", (-2,0.2,2), 'Medium', 'Range'),
 ('5DD.SI', "Eased 1.7%.", "Next session", "Thin trading", (-3,0.2,3), 'Medium', 'Range'),
 ('AWX.SI', "Fell ~11% on 60x normal volume after the Cohu lawsuit.", "Next session: dead-cat bounce", "More selling on legal news", (-7,0.3,6), 'Speculative', 'Washout watch'),
]

# ---------- Health ----------
P[('long','hc','US')] = [
 ('LLY', "Obesity-drug leader: revenue +39%, 3% off its high. Little analyst upside left, so the base case is modest.",
  "Orforglipron launch; Q4 results (Feb)", "Drug-price policy", (-16,8,25), 'High', 'Defensive growth'),
 ('ARGX', "argenx: revenue +52% from Vyvgart, 6.5% off its high, 16% analyst upside; low daily swings (2%).",
  "New indications in 2027", "Competition in myasthenia gravis", (-15,10,28), 'Medium', 'Growth leader'),
 ('MDGL', "Madrigal's liver drug Rezdiffra is growing fast (revenue +50%); 28% off its high with 59% analyst upside; up 14% in five days.",
  "Script data; EU rollout", "Competition from GLP-1 drugs", (-22,18,45), 'Medium', 'Takeover-era growth'),
 ('VRTX', "Vertex: steady growth (+12%), 8% off its high after -2.7% Monday; about 27x earnings.",
  "Pain-drug launch; kidney data", "Valuation", (-14,8,22), 'Medium', 'Steady growth'),
 ('MRK', "Merck: about 16x forward earnings, 9% off its high. Summit's drug beat Keytruda + chemo in a lung trial Monday, a long-term threat; Merck still rose 1%.",
  "Keytruda subcutaneous rollout", "Keytruda patent cliff (2028); Summit/Akeso rival", (-14,6,18), 'Medium', 'Value'),
]
P[('long','hc','SGX')] = [
 ('Q0F.SI', "IHH runs hospitals across Asia; analysts see 36% upside at about 27x earnings.", "Q3 results", "Currency swings", (-12,11,24), 'Medium', 'Regional leader'),
 ('C2PU.SI', "Parkway Life REIT: steady hospital and nursing-home rents, 7% off its high.", "Dividend", "US rates (10-yr ~4.9%)", (-8,7,15), 'High', 'Income'),
 ('AP4.SI', "Riverstone: Q3 revenue at a 3-year high; about 15x earnings with 18% analyst upside; RSI 73.", "New CEO from Dec 1", "Glove price competition; overbought", (-15,8,22), 'Medium', 'Value with momentum'),
 ('BSL.SI', "Raffles Medical: Singapore hospital group, 22% off its high, steady.", "Results (Feb)", "Shrinking revenue (-7%)", (-10,8,18), 'Medium', 'Recovery'),
 ('H02.SI', "Haw Par (Tiger Balm) trades near 9.7x earnings with a large cash and investment pile; +1% Monday, 31% off its high.", "Results (Feb)", "Revenue down 8%", (-12,6,16), 'Medium', 'Value'),
]
P[('swing','hc','US')] = [
 ('LLY', "Defensive leader, 3% off its high.", "Orforglipron news", "Rotation back into tech", (-8,3,10), 'High', 'Defensive'),
 ('MDGL', "Up 14% in five days (RSI 50); 59% analyst upside.", "Script data; deal talk", "Biotech risk-off", (-12,5,18), 'Medium', 'Momentum'),
 ('VKTX', "Up 30% in five days and 20% in a month (RSI 60); obesity-pill data are the driver.", "Data and deal talk", "Gives back the run", (-20,5,22), 'Speculative', 'Momentum'),
 ('INSM', "Sanofi agreed to pay $175 cash; the stock is ~$170.6, a 2.6% gap. Close expected H1 2027.", "Deal approvals; rival bid", "Deal breaks (falls back toward ~$120)", (-30,1.5,5), 'Medium', 'Merger arbitrage'),
 ('UNH', "RSI 33 after the CMS audit-proposal drop; about 15x forward earnings.",
  "2027 outlook; comments to Jan 19", "Rule finalised as written", (-15,4,18), 'Speculative', 'Policy-shock rebound'),
]
P[('intraday','hc','US')] = [
 ('MRNA', "+5.2% Monday, +23% in five days.", "Momentum", "Profit-taking", (-5,0.3,5), 'Speculative', 'Momentum'),
 ('RXRX', "+5.7% (RSI 28).", "Bounce extends", "Volatile", (-6,0.2,6), 'Speculative', 'Bounce'),
 ('BEAM', "+4.3%, +20% in five days.", "Gene-editing momentum", "Profit-taking", (-5,0.2,5), 'Speculative', 'Momentum'),
 ('VKTX', "+2.2%, +30% in five days.", "Momentum", "Profit-taking", (-5,0.2,5), 'Speculative', 'Momentum'),
 ('INSM', "Trades ~2.6% under the $175 cash offer.", "Spread narrows", "Deal risk", (-1,0.1,1), 'High', 'Merger arbitrage'),
]
P[('swing','hc','SGX')] = [
 ('AP4.SI', "Riverstone up 5% in a month (RSI 73).", "New CEO Dec 1", "Overbought; glove prices", (-8,3,10), 'Medium', 'Momentum'),
 ('Q0F.SI', "IHH RSI 48, flat over a week.", "Q3 results", "Results miss; ringgit swings", (-6,3,9), 'Medium', 'Earnings'),
 ('C2PU.SI', "Parkway Life REIT: lowest-volatility name in the group.", "Dividend", "Rates", (-4,2,6), 'High', 'Range'),
 ('H02.SI', "Haw Par +1% Monday (RSI 50); cash-rich.", "Bounce", "Low growth", (-5,2,6), 'Medium', 'Value'),
 ('BSL.SI', "Raffles Medical eased 0.6% Monday (RSI 45).", "Support", "Low volume", (-5,2,6), 'Medium', 'Range'),
]
P[('intraday','hc','SGX')] = [
 ('H02.SI', "Rose 1%.", "Next session: follow-through", "Small range", (-1.2,0.2,1.5), 'Medium', 'Momentum'),
 ('AP4.SI', "Flat (RSI 73).", "Next session: new CEO starts", "Overbought", (-2.5,0.2,2.5), 'Medium', 'Momentum'),
 ('Q0F.SI', "Eased 0.4%.", "Next session", "Small range", (-2,0.2,2), 'Medium', 'Range'),
 ('C2PU.SI', "Eased 0.3%.", "Next session", "Small range", (-1,0.2,1), 'Medium', 'Range'),
 ('BSL.SI', "Eased 0.6%.", "Next session", "Small range", (-1.5,0.2,1.5), 'Medium', 'Range'),
]

# ---------- Finance ----------
P[('long','fin','US')] = [
 ('JPM', "Best-run US bank, 11% off its high at about 12.6x forward earnings. Higher rates support interest income.", "Q4 results Jan 14", "Credit cycle; market swings", (-15,8,22), 'High', 'Core holding'),
 ('V', "Visa: steady growth (+13%), 2% off its high; little AI exposure.", "Holiday spending", "Card-fee regulation", (-12,6,18), 'High', 'Defensive growth'),
 ('GS', "About 11x forward earnings, 28% off its high; led Anthropic's record IPO, which is now back above $100. +2% Monday.",
  "Deal fees; Q4 results Jan 19", "Volatility hits deals and trading", (-20,10,28), 'Medium', 'Cyclical value'),
 ('NU', "Nubank: revenue +34% at about 12x forward earnings, 31% off its high; up 15% in five days.", "Q4 results (Feb)", "Brazil credit; strong dollar", (-30,15,45), 'Medium', 'Growth at a discount'),
 ('SE', "Sea: revenue +43%; $1B buyback. About 14.5x forward earnings, 51% off its high; up 12% in five days.",
  "Q4 results (Mar)", "Credit costs at Monee; competition", (-30,17,50), 'Medium', 'Oversold growth'),
]
P[('long','fin','SGX')] = [
 ('D05.SI', "DBS kept its 81-cent quarterly dividend and says interest income has bottomed; 16% off its high (RSI 30).",
  "Q4 results Feb", "Margins if rates fall; stronger SGD", (-10,8,16), 'High', 'Income leader'),
 ('O39.SI', "OCBC was the only local bank to beat in Q3 and raised loan-growth guidance.",
  "Q4 results (Feb)", "Margin squeeze", (-10,7,15), 'Medium', 'Income'),
 ('U11.SI', "UOB missed Q3 and cut its margin guidance; 20% off its high (RSI 38).", "Fee recovery", "More credit provisions", (-12,7,17), 'Medium', 'Oversold income'),
 ('S68.SI', "SGX gains from volatile, busy markets; +2% Monday. From Jan 2027 its RegCo takes over IPO prospectus reviews.", "Monthly volume data", "Already priced (24x earnings)", (-12,8,18), 'Medium', 'Volatility winner'),
 ('AIY.SI', "iFAST: fintech platform, revenue +23%, 32% off its high with 53% analyst upside.", "HK pension business", "Market-driven volumes", (-18,14,36), 'Medium', 'Growth'),
]
P[('swing','fin','US')] = [
 ('MA', "Mastercard 1% off its high (RSI 55); holiday spending in focus.", "Holiday spending data", "Rotation into tech", (-6,2.5,7), 'High', 'Steady'),
 ('NU', "Nubank up 15% in five days (RSI 55).", "Momentum", "Brazil swings", (-10,4,12), 'Medium', 'Momentum'),
 ('GS', "Goldman +2% Monday (RSI 34) as IPO and deal sentiment improved.", "Deal news", "Market swings", (-9,4,11), 'Medium', 'Oversold quality'),
 ('SCHW', "Schwab RSI 57, up 6% in a month; about 12x forward earnings.", "Monthly client metrics", "Market swings", (-8,3,10), 'Medium', 'Relative strength'),
 ('APO', "Apollo up 5% in a month (RSI 53); about 11.6x forward earnings.", "Private-credit flows", "Credit worries", (-10,3,11), 'Medium', 'Relative strength'),
]
P[('swing','fin','SGX')] = [
 ('S68.SI', "SGX +2% Monday (RSI 50); busy markets lift volumes.", "Volume data", "Valuation", (-5,3,8), 'Medium', 'Volatility winner'),
 ('D05.SI', "DBS RSI 30; flat Monday.", "Dividend support", "Margin worries", (-4,3,7), 'High', 'Oversold income'),
 ('U11.SI', "UOB RSI 38; flat Monday.", "Rebound", "Further downgrades", (-5,3,8), 'Medium', 'Oversold rebound'),
 ('O39.SI', "OCBC +0.3% Monday (RSI 40).", "Post-results recovery", "Margin squeeze", (-4,2,6), 'Medium', 'Pullback'),
 ('AIY.SI', "iFAST +0.8% Monday (RSI 37).", "Rebound", "Market-driven", (-8,3,10), 'Medium', 'Oversold rebound'),
]
P[('intraday','fin','US')] = [
 ('GS', "+2.1% Monday.", "Follow-through on deal sentiment", "Market swings", (-2.5,0.2,2.5), 'Medium', 'Momentum'),
 ('AFRM', "+2.1%, +17% in five days.", "Holiday-spending momentum", "Profit-taking", (-4,0.2,4), 'Speculative', 'Momentum'),
 ('HOOD', "+1.5% (RSI 31).", "Bounce", "Crypto weakness (bitcoin ~-1.5%)", (-5,0.2,5), 'Speculative', 'Bounce'),
 ('IBKR', "+1.4%, +11.5% in five days.", "Momentum", "Small range", (-3,0.2,3), 'Medium', 'Momentum'),
 ('NU', "+0.5%, +15% in five days.", "Momentum", "Profit-taking", (-3.5,0.2,3.5), 'Medium', 'Momentum'),
]
P[('intraday','fin','SGX')] = [
 ('S68.SI', "Rose 2%.", "Next session: follow-through", "Small range", (-1.5,0.3,1.8), 'Medium', 'Momentum'),
 ('G07.SI', "Great Eastern rose 1%.", "Next session", "Small range", (-1.5,0.2,1.5), 'Medium', 'Momentum'),
 ('AIY.SI', "Rose 0.8% (RSI 37).", "Next session", "Market-driven", (-2.5,0.2,2.5), 'Medium', 'Bounce watch'),
 ('O39.SI', "Rose 0.3%.", "Next session", "Small range", (-1.3,0.2,1.5), 'Medium', 'Range'),
 ('D05.SI', "Flat (RSI 30).", "Next session", "Trend down", (-1.3,0.2,1.5), 'High', 'Bounce watch'),
]

# IPO tab (6-month view), all markets
P[('ipo','all','US')] = [
 ('SPCX', "SpaceX (IPO $135) is back above its IPO price at about $136, +7% in five days but 35% under its high. Reports say a Tesla merger is getting closer.",
  "Merger news; Starship progress; lock-up expiries", "Valuation; heavy capex; Musk headlines", (-35,12,45), 'Medium', 'Mega-cap IPO'),
 ('CHYM', "Chime (IPO $27) trades about 24% above its IPO price, 3% off its high (RSI 55).",
  "Member growth", "Fintech credit cycle", (-18,8,25), 'Medium', 'Post-IPO uptrend'),
 ('CTY', "City Therapeutics (IPO $18) jumped ~17% Monday to a new high near $24.50, +27% in five days; 52% analyst upside.",
  "Pipeline updates", "Biotech swings (8% daily); overbought", (-35,10,45), 'Speculative', 'Post-IPO momentum'),
 ('IAM', "Iambic (IPO $16) rose 11% Monday to about $17, +30% in five days; AI-designed drugs.",
  "Pipeline data", "11% daily swings", (-40,10,50), 'Speculative', 'Post-IPO momentum'),
 ('ASBH', "American Savings Bank (IPO $16) is up 24% since listing with low swings for a new stock.",
  "Q4 results", "Bank-sector selling", (-12,5,15), 'Medium', 'Steady post-IPO'),
]

# ---------- Power & grid (data-center power) ----------
P[('long','pwr','US')] = [
 ('GEV', "GE Vernova: gas turbines and grid gear sold out for years, revenue +27%. +4.8% Monday, still 34% off its high with 49% analyst upside.", "Q4 results Jan 27", "Data-centre policy; valuation (28x)", (-25,15,40), 'High', 'Quality at a discount'),
 ('PWR', "Quanta builds the grid: revenue +57%, 25% off its high, RSI 50.", "Utility capex plans", "Data-centre policy", (-25,12,34), 'Medium', 'Grid builder'),
 ('CEG', "Constellation beat Q3 and raised 2026 guidance; 37% off its high (RSI 32), lagging Monday's bounce.", "New long-term power deals", "Data-centre politics; PJM rules", (-22,13,32), 'High', 'Beat and raise'),
 ('ETN', "Eaton: electrical gear for data centres and utilities, 28% off its high at about 20x forward earnings.", "Q4 results Feb 2", "Data-centre orders slowing", (-20,12,32), 'Medium', 'Quality at a discount'),
 ('VRT', "Vertiv: data-centre cooling and power, revenue +61% at about 18x forward earnings, 50% off its high; +4% Monday.", "Order backlog updates", "Most exposed to a data-centre slowdown", (-35,17,52), 'Medium', 'Oversold growth'),
]
P[('long','pwr','SGX')] = [
 ('U96.SI', "Sembcorp: power and renewables at about 9x earnings, 22% off its high.", "New contracts", "Power prices", (-12,8,18), 'Medium', 'Value'),
 ('BN4.SI', "Keppel: power, data centres and asset management, about 14x earnings with 43% analyst upside; RSI 26 after -5% in five days.", "M1 deal terms; asset sales", "Execution; SG data-centre chip rule", (-14,11,25), 'Medium', 'Value'),
 ('DCRU.SI', "Digital Core REIT: US data-centre REIT, about 9x earnings with 55% analyst upside.", "Leasing news", "Tenant concentration; US rates", (-14,10,26), 'Medium', 'Deep value'),
 ('AJBU.SI', "Keppel DC REIT: data-centre rents, 13% off its high (RSI 30).", "Dividend", "Rates", (-10,7,17), 'Medium', 'Income'),
 ('544.SI', "CSE Global: electrification and data-centre work, about 9.6x earnings, 55% off its high; +13% in five days.", "New orders", "Small and volatile", (-30,13,45), 'Speculative', 'Recovery'),
]
P[('swing','pwr','US')] = [
 ('GEV', "GE Vernova +4.8% Monday (RSI 42), +10% in five days.", "Order news", "AI capex fears", (-14,5,18), 'Medium', 'Rebound'),
 ('TLN', "Talen RSI 53, up 26% in three months; about 11x forward earnings.", "Capacity deals", "Data-centre politics", (-13,5,16), 'Medium', 'Relative strength'),
 ('PWR', "Quanta RSI 50; the steadiest name in AI power.", "Utility capex", "Data-centre policy", (-10,4,13), 'Medium', 'Trend'),
 ('VRT', "Vertiv +4% Monday, +12% in five days (RSI 44).", "Data-centre rebound", "AI hardware selling", (-15,5,18), 'Medium', 'Rebound'),
 ('BE', "Bloom Energy +7.8% Monday, +23.5% in five days; on-site fuel-cell power for data centres.", "Data-centre deals", "9% daily swings", (-22,6,25), 'Speculative', 'Momentum'),
]
P[('swing','pwr','SGX')] = [
 ('544.SI', "CSE Global +1.9% Monday, +13% in five days.", "New orders", "Volatile", (-15,4,16), 'Speculative', 'Base building'),
 ('BN4.SI', "Keppel RSI 26 after a 5% five-day drop.", "Deal details; asset sales", "Execution", (-7,3,10), 'Medium', 'Oversold rebound'),
 ('U96.SI', "Sembcorp RSI 41; flat over five days.", "Contracts", "Power prices", (-5,2.5,7), 'Medium', 'Pullback'),
 ('AJBU.SI', "Keppel DC REIT RSI 30.", "Support", "Rates", (-5,1.5,6), 'Medium', 'Range'),
 ('DCRU.SI', "Digital Core REIT RSI 40.", "Support", "US data-centre worries", (-7,2,8), 'Medium', 'Range'),
]
P[('intraday','pwr','US')] = [
 ('BE', "+7.8% Monday.", "Momentum", "9% daily swings", (-6,0.3,6), 'Speculative', 'Momentum'),
 ('GEV', "+4.8%.", "Follow-through", "AI power selling", (-3.5,0.2,3.5), 'Medium', 'Momentum'),
 ('VRT', "+4.1%.", "Follow-through", "AI hardware selling", (-5,0.2,5), 'Medium', 'Momentum'),
 ('OKLO', "+5.1% (RSI 32).", "Nuclear bounce", "8% daily swings", (-6,0,6), 'Speculative', 'Bounce'),
 ('SMR', "+5.6% (RSI 20).", "Oversold bounce", "84% off its high; volatile", (-6,0,6), 'Speculative', 'Bounce'),
]
P[('intraday','pwr','SGX')] = [
 ('544.SI', "Rose 1.9%.", "Next session: follow-through", "Volatile", (-5,0.3,5), 'Speculative', 'Momentum'),
 ('U96.SI', "Eased 0.5%.", "Next session", "Small range", (-1.5,0.2,1.8), 'Medium', 'Range'),
 ('BN4.SI', "Eased 0.7% (RSI 26).", "Next session", "More selling", (-2,0.3,2.5), 'Medium', 'Bounce watch'),
 ('AJBU.SI', "Eased 0.5%.", "Next session", "Small range", (-1.2,0.2,1.2), 'Medium', 'Range'),
 ('DCRU.SI', "Eased 1.1%.", "Next session", "Small range", (-1.5,0.2,1.5), 'Medium', 'Range'),
]

# ---------- Defence & industrials ----------
P[('long','def','US')] = [
 ('GE', "GE Aerospace: jet-engine services boom, revenue +16%, 13% off its high; up 6% in a month.", "Q4 results Jan 21", "Valuation (35x)", (-15,10,26), 'High', 'Quality'),
 ('RTX', "RTX: missiles and engines, revenue +11%, steady; 15% analyst upside.", "Q4 results Jan 26", "Engine issues", (-12,10,24), 'High', 'Core defence'),
 ('HWM', "Howmet: jet-engine parts, revenue +29%, 24% off its high with 34% analyst upside; up 7% in a month.", "Aerospace build rates", "Valuation (33x)", (-20,13,32), 'Medium', 'Growth at a discount'),
 ('LHX', "L3Harris: space and missile sensors, 30% off its high, 26% analyst upside.", "Golden Dome contracts", "Budget fights", (-15,12,30), 'Medium', 'Value'),
 ('NOC', "Northrop: B-21 and missile defence, about 19x earnings, 27% off its high; RSI 61.", "Golden Dome contracts", "Budget fights", (-15,10,27), 'Medium', 'Value'),
]
P[('long','def','SGX')] = [
 ('S63.SI', "ST Engineering: record S$37.7B order book and nine-month revenue +10%; 24% off its high (RSI 37) with 32% analyst upside.", "Contract wins; FY results (Feb)", "Valuation (22x)", (-12,12,26), 'High', 'Quality on a dip'),
 ('BS6.SI', "Yangzijiang Shipbuilding: about 7x earnings, revenue +36%; 20% off its high.", "New ship orders", "US port fees on Chinese ships; new tariffs", (-18,13,32), 'Medium', 'Value'),
 ('S59.SI', "SIA Engineering: aircraft maintenance, 25% off its high, 34% analyst upside.", "Air travel", "Revenue falling (-11%)", (-10,10,24), 'Medium', 'Recovery'),
 ('C52.SI', "ComfortDelGro: steady transport earnings at about 13.5x; eased 1.6% Monday.", "Overseas contracts", "Slow growth", (-8,7,15), 'Medium', 'Steady'),
 ('H22.SI', "Hong Leong Asia: engines and building materials at about 7.6x earnings, 51% off its high; +1.6% Monday.", "Results (Feb)", "China demand; no floor yet", (-28,15,50), 'Speculative', 'Deep value'),
]
P[('swing','def','US')] = [
 ('AXON', "Axon +25% in five days (RSI 71), still 43% off its high; 48% analyst upside.", "Analyst updates", "Overbought; gives back the bounce", (-18,5,20), 'Speculative', 'Post-earnings rebound'),
 ('NOC', "Northrop RSI 61; defence holding up.", "Golden Dome news", "Rotation back to tech", (-6,3,9), 'Medium', 'Relative strength'),
 ('LMT', "Lockheed RSI 58, +7.5% in five days.", "Defensive rotation", "F-35 issues", (-6,3,9), 'Medium', 'Rotation'),
 ('HWM', "Howmet up 7% in a month (RSI 54).", "Aerospace data", "Valuation", (-8,4,11), 'Medium', 'Trend'),
 ('CAT', "Caterpillar +2.4% Monday, +13% in five days; power-generation gear for data centres.", "Data-centre power orders", "46% off its high; cyclical", (-12,5,15), 'Medium', 'Rebound'),
]
P[('swing','def','SGX')] = [
 ('S63.SI', "ST Engineering RSI 37 after a 15% one-month drop.", "Contract wins", "Holder selling", (-6,4,10), 'Medium', 'Oversold rebound'),
 ('BS6.SI', "Yangzijiang RSI 44; eased 0.5% Monday.", "Orders", "Trade fees", (-8,4,12), 'Medium', 'Support'),
 ('H22.SI', "Hong Leong Asia +1.6% Monday (RSI 40).", "Bounce", "China demand", (-12,4,14), 'Speculative', 'Base building'),
 ('S59.SI', "SIA Engineering RSI 38; +0.4% Monday.", "Air travel", "Slow growth", (-6,2,7), 'Medium', 'Oversold'),
 ('C52.SI', "ComfortDelGro RSI 26 after -1.6% Monday.", "Support", "Slow growth", (-4,1.5,5), 'Medium', 'Oversold'),
]
P[('intraday','def','US')] = [
 ('AVAV', "+4.1% Monday (RSI 26); results Dec 8 (per Yahoo).", "Bounce extends", "Volatile", (-5,0.2,5), 'Speculative', 'Bounce'),
 ('BA', "+2.6%, +10% in five days.", "Momentum", "Small range", (-2.5,0.2,2.5), 'Medium', 'Momentum'),
 ('CAT', "+2.4%.", "Data-centre power theme", "Cyclical selling", (-3,0.2,3), 'Medium', 'Momentum'),
 ('GE', "+2.2%.", "Follow-through", "Small range", (-2.5,0.2,2.5), 'Medium', 'Momentum'),
 ('KTOS', "+1.7% (RSI 28), +15% in five days.", "Drone theme", "Volatile", (-5,0.2,5), 'Speculative', 'Bounce'),
]
P[('intraday','def','SGX')] = [
 ('H22.SI', "Rose 1.6%.", "Next session: follow-through", "Thin trading", (-3,0.3,3), 'Speculative', 'Momentum'),
 ('S59.SI', "Rose 0.4%.", "Next session", "Small range", (-1.5,0.2,1.5), 'Medium', 'Range'),
 ('S63.SI', "Eased 0.5% (RSI 37).", "Next session", "Trend down", (-2.5,0.3,3), 'Medium', 'Bounce watch'),
 ('BS6.SI', "Eased 0.5%.", "Next session", "Tariff headlines", (-2.5,0.3,2.5), 'Medium', 'Range'),
 ('C52.SI', "Fell 1.6% (RSI 26).", "Next session", "More selling", (-1.5,0.2,1.5), 'Medium', 'Bounce watch'),
]

# ---------- Energy (oil and gas) ----------
P[('long','nrg','US')] = [
 ('CVX', "Chevron: revenue +35%, about 12.9x earnings, 10% off its high; oil fell in November.", "Hess integration; buybacks", "Oil keeps falling", (-16,8,24), 'High', 'Core energy'),
 ('XOM', "Exxon: steady cash flow, about 12.8x earnings, 14% analyst upside.", "Buybacks", "Oil price drop", (-15,7,21), 'High', 'Core energy'),
 ('LNG', "Cheniere: US gas exports on long contracts; less tied to oil. 6% off its high (RSI 74).", "New export capacity", "Gas price swings; overbought", (-15,7,22), 'Medium', 'Steady'),
 ('FANG', "Diamondback: low-cost Permian producer at about 8.4x earnings, 29% analyst upside.", "Buybacks", "Oil price drop", (-22,12,32), 'Medium', 'Value'),
 ('EOG', "EOG: about 8.7x earnings, revenue +43%, 9% off its high.", "Buybacks", "Oil price drop", (-16,7,22), 'Medium', 'Value'),
]
P[('long','nrg','SGX')] = [
 ('BN4.SI', "Keppel: energy infrastructure, data centres and asset management at about 14x earnings; RSI 26.", "Asset sales; M1 deal terms", "Execution", (-13,10,22), 'Medium', 'Value'),
 ('5E2.SI', "Seatrium fell another 3.9% Monday to S$1.24 (worst STI stock again) after job cuts; down 20% in five days, RSI 9. About 9x earnings, 85% analyst upside, but no floor yet.", "New orders", "Order book shrinking; contract delays", (-22,8,30), 'Speculative', 'Recovery, falling knife'),
 ('RE4.SI', "Geo Energy fell 5.5% Monday, giving back part of last week's bounce; about 7x earnings.", "Q3 update", "Indonesian policy risk", (-35,8,40), 'Speculative', 'Rebound'),
 ('5LY.SI', "Marco Polo Marine rose 5% Monday after a profit-warning sell-off; about 8x earnings.", "FY results", "Profit falling; thin trading", (-30,5,30), 'Speculative', 'Broken growth'),
 ('5WH.SI', "Rex International is in a long downtrend (-77% from its high); no setup.", "None", "Further losses", (-30,-5,20), 'Speculative', 'Avoid'),
]
P[('swing','nrg','US')] = [
 ('DVN', "Devon +2.4% Monday (RSI 56); about 8x earnings, 36% analyst upside.", "Oil stabilises", "Oil price drop", (-10,4,12), 'Medium', 'Relative strength'),
 ('FANG', "Diamondback RSI 58.", "Buybacks", "Oil price drop", (-10,4,12), 'Medium', 'Value'),
 ('COP', "ConocoPhillips RSI 57, 10% off its high.", "Oil stabilises", "Oil price drop", (-8,3,10), 'Medium', 'Steady'),
 ('LNG', "Cheniere RSI 74; gas exports, not crude.", "Export capacity", "Overbought", (-8,2,9), 'Medium', 'Relative strength'),
 ('HAL', "Halliburton +7% in five days (RSI 55).", "Service pricing", "Oil price drop", (-10,4,12), 'Medium', 'Rebound'),
]
P[('intraday','nrg','US')] = [
 ('DVN', "+2.4%.", "Follow-through", "Oil reverses", (-3,0.2,3), 'Medium', 'Momentum'),
 ('MPC', "+2.1%.", "Refining margins", "Small range", (-3,0.2,3), 'Medium', 'Momentum'),
 ('LNG', "+1.9%, near its high.", "Momentum", "Overbought", (-2.5,0.2,2.5), 'Medium', 'Momentum'),
 ('OXY', "+1.9%.", "Follow-through", "Oil reverses", (-2.5,0.2,2.5), 'Medium', 'Momentum'),
 ('EOG', "+1.7%.", "Follow-through", "Small range", (-2,0.2,2), 'Medium', 'Range'),
]
P[('swing','nrg','SGX')] = [
 ('BN4.SI', "Keppel RSI 26.", "Merger details", "Execution", (-7,3,10), 'Medium', 'Oversold rebound'),
 ('5E2.SI', "Seatrium RSI 9 after a 20% five-day drop.", "Oversold bounce; orders", "More selling", (-12,3,14), 'Speculative', 'Oversold, falling'),
 ('5LY.SI', "Marco Polo Marine +5% Monday after the profit-warning sell-off.", "Results detail", "More selling", (-15,2,15), 'Speculative', 'Post-warning'),
 ('RE4.SI', "Geo Energy -5.5% Monday after a 12% bounce last week.", "Support", "Bounce fails", (-20,2,20), 'Speculative', 'Pullback'),
 ('5WH.SI', "Rex International: no setup.", "None", "Further losses", (-12,-2,8), 'Speculative', 'Avoid'),
]
P[('intraday','nrg','SGX')] = [
 ('5E2.SI', "Fell 3.9% (RSI 9).", "Next session: oversold bounce", "More selling", (-4,0.3,4), 'Speculative', 'Bounce watch'),
 ('5LY.SI', "Rose 5%.", "Next session", "Bounce fades", (-5,0,5), 'Speculative', 'Post-warning'),
 ('BN4.SI', "Eased 0.7%.", "Next session", "More selling", (-2,0.3,2.5), 'Medium', 'Bounce watch'),
 ('RE4.SI', "Fell 5.5%.", "Next session", "More selling", (-6,0.3,6), 'Speculative', 'Pullback'),
 ('5WH.SI', "Penny stock in a downtrend; avoid.", "None", "Further losses", (-5,-1,4), 'Speculative', 'Avoid'),
]

IPO_LIST = [
 # sym, name, ipo_date, ipo_price, sector, status
 ('ANT','Anthropic (Nasdaq: ANT; priced $83, record ~$81B raised; ~+10% Mon Nov 30 to back above $100 after Amodei said next-model pretraining is delayed at least six weeks for safety; 303M more insider shares unlock Dec 15)','2026-11-19',83.00,'ai','Listed'),
 ('ABGC','American Barrick Gold (Barrick gold carve-out; ~$6B est.; filed, eligible to launch, no terms yet)','2026-12-01',None,'nrg','Filed'),
 ('CORE','Core Specialty (specialty P&C insurer; filed, eligible to launch, no terms yet)','2026-12-01',None,'fin','Filed'),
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
 ('SPCX','SpaceX','2026-06-12',135.00,'ai','Listed'),
 ('KLAR','Klarna','2025-09-10',40.00,'fin','Listed'),
 ('FIG','Figma','2025-07-31',33.00,'ai','Listed'),
 ('CHYM','Chime','2025-06-12',27.00,'fin','Listed'),
 ('CRCL','Circle','2025-06-05',31.00,'fin','Listed'),
 ('CRWV','CoreWeave','2025-03-28',40.00,'ai','Listed'),
]

SERENITY = {'NVDA','SPCX','AXTI','LITE','COHR','NBIS','MU','AVGO','AAOI','AEHR','GLW','SNDK','POET','IREN','TSEM','MRVL','AMD','ARM','INTC','TSM','CRDO','CRWV','ORCL','HOOD'}

# Nov 29-30 posts come from trackserenity.com (read Nov 30) and from X post titles shown in web search; older ones from earlier tracker reads.
X_POSTS = [
 ('2026-11-30','', "From X (search result): on Sivers' results, highlights management saying Glasgow plus partners can support $1.5-2B of annual laser revenue, and talks with a hyperscaler and another module maker for capacity; says he will give Sivers time."),
 ('2026-11-30T13:49','', "Via tracker: won't tell followers what to buy; has new ideas to share in January and is waiting for his optical and storage holdings to recover."),
 ('2026-11-30T13:01','', "Via tracker (in Chinese): compares 2024 and 2026 AI incident reports and says he stays bullish on AI."),
 ('2026-11-30T09:24','', "Via tracker (in Japanese): notes Leopold Aschenbrenner's Situational Awareness fund holds Kioxia as its largest position by value."),
 ('2026-11-29T18:40','AXTI', "Via tracker: still likes AXT, citing a Bernstein co-packaged-optics note from this month."),
 ('2026-11-29T17:34','IREN CRWV', "Via tracker: defends IREN near $13, citing a $20B+ backlog (about two-thirds investment-grade customers) and a $4B+ revenue-run-rate target."),
 ('2026-11-29T17:16','AXTI', "Via tracker: says AXT has the cleanest upward earnings path among optical stocks."),
 ('2026-11-29T16:09','AXTI LITE COHR', "Via tracker: says AXT supplies about 40% of the indium-phosphide chain that Lumentum and Coherent depend on."),
 ('2026-11-29T15:56','AXTI AAOI', "Via tracker: says the AI crash doesn't make AI a bubble; calls it the most consequential technology, not one that ends in 2027."),
 ('2026-11-29T13:15','', "Via tracker: long post on Sivers - possible Nasdaq listing, takeover potential and co-packaged optics - ahead of its results."),
 ('2026-11-24T19:47','SNDK', "Via tracker: calls the memory sell-off indiscriminate and says the market simply does not trust long-term supply deals, SanDisk's included."),
 ('2026-11-24T13:16','AAOI', "Via tracker: likes Applied Optoelectronics' position but stays bearish on the shares near term because of ongoing at-the-market share sales (~$550M)."),
 ('2026-11-25','', "Via tracker: notes the Fear & Greed index at 9 (extreme fear) and cites backtests where the S&P was higher 12 months later most of the time after readings under 25."),
 ('2026-11-25','HPE DELL', "Via tracker: cites HPE and Dell executives and a JPMorgan note - DRAM stays tight, NAND spot is weaker near term, enterprise NAND looks resilient."),
 ('2026-11-24','NBIS', "Via tracker: says Databricks picked Nebius as the neocloud it trusts for its workloads."),
]

EVENTS = [
 ('2026-11-27','Macro','US half-day: S&P +1.6% to 7,297.49, Nasdaq +2.3% to 24,129.50, Dow +1.2% to 50,774.94', "AI stocks led the rebound; VIX fell to 24. Tesla +5%, SpaceX +5% (still just under its $135 IPO price)."),
 ('2026-11-30','Macro','S&P +0.65% to 7,344.73, Nasdaq +1.45% to 24,479.21, Dow +0.1% to 50,823.73', "Worst November for the S&P and Nasdaq since 2008. Memory led (MU, WDC, STX +8-10%); Anthropic ~+10% back above $100; software fell. VIX 21.7; 10-yr ~4.92%; WTI ~$83."),
 ('2026-11-30','Health','Summit Therapeutics +80-90%', "Its ivonescimab plus chemo beat Keytruda plus chemo in a Phase 3 lung-cancer trial (PFS +4 months)."),
 ('2026-11-30','Energy','OPEC pushes its output decision to June 2027', "Oil had its first monthly fall since June."),
 ('2026-11-30','SGX','STI -0.1% to 4,988.56', "AEM -10.8% to S$5.43 after Cohu's trade-secret lawsuit (AEM says the claims lack merit, keeps FY2026 guidance). Seatrium -3.9%; Jardine Matheson +2.7%; UMS +4.3%. Breadth 324 up / 248 down."),
 ('2026-12-01','Macro','ISM manufacturing and October job openings', ""),
 ('2026-12-01','AI','Huang closed-door briefing to three House committees', "Public Senate Banking hearing follows on Thursday."),
 ('2026-12-01','AI','Marvell and Credo results', "After the US close."),
 ('2026-12-01','IPO','No US IPOs scheduled this week', "American Barrick Gold (~$6B) and Core Specialty have filed and could launch."),
 ('2026-12-03','AI','Huang testifies to the Senate Banking Committee', ""),
 ('2026-12-04','Macro','US November jobs report', "Consensus about +80,000."),
 ('2026-12-06','Macro','NYSE and Nasdaq start near-continuous trading', ""),
 ('2026-12-08','Defence','AeroVironment results (date per Yahoo)', ""),
 ('2026-12-09','Macro','Fed rate decision (Dec 8-9)', "A 25bp hike is priced. Broadcom reports the same day."),
 ('2026-12-10','AI','Ciena results; TSMC November sales', ""),
 ('2026-12-14','AI','Oracle results (date per Yahoo)', ""),
 ('2026-12-15','IPO','Anthropic lock-up: ~303M more insider shares', "Per the prospectus, as reported."),
 ('2026-12-17','AI','Micron FQ1 results (date per Yahoo)', ""),
]
