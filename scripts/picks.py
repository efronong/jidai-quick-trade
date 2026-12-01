# Analyst picks for 2026-12-02 SGT (snapshot 2026-12-01 10:24 UTC: US prices = final close Mon Nov 30; SGX = close Tue Dec 1). Fields: sym, thesis, catalyst, risk, (low, base, high) % expected move, conviction, setup
# Horizons: long = 12 months, swing = ~4 weeks, intraday = rest of session (US) / next session (SGX), ipo = 6 months.
# The snapshot has no US Tuesday prices; Tuesday moves below come from news reports and are not in the price columns.
# Mon Nov 30 close: S&P +0.65% to 7,344.73, Nasdaq +1.45% to 24,479.21, Dow +0.1% to 50,823.73. Memory led (MU +6.7%, WDC +10%, STX +10.6%); BE +18.6%.
# Tue Dec 1 close (Motley Fool): S&P +0.8% to ~7,405, Nasdaq +1.3% to 24,800, Dow +0.2% to 50,935; 10-yr 4.93%. ISM manufacturing 55.4 (above forecasts);
# October job openings ~7.74M, highest since May 2024 - strong data keeps a Fed hike on Dec 9 priced.
# Oil jumped ~5% Tue (WTI $86.41, Brent $94.79) after Iran's Guards said three tankers hit mines leaving Hormuz and Saudi Arabia intercepted missiles and drones.
# Huang told House committees he did not compromise national security in the Megaspeed affair; Senate Banking hearing Thursday.
# After Tuesday's close: Marvell revenue $3.16B (+52%), Q4 guide ~$3.9B vs $3.73B expected; shares closed +6% at $153.67 then slipped 2-4% after hours.
# It is filing to register its ~$115B all-stock Lumentum purchase (close targeted by end-2027). Credo revenue $540M (+101%), guides $645-655M (+20% q/q).
# Robinhood +6.5% Tue on plans for weekend trading from January. Cardinal Health -5.5% weighed on health.
# SGX Tue: STI +0.2% to 4,998.69 (262 up / 296 down, S$3.2B). AEM +6.1% to S$5.76 (an analyst called the lawsuit sell-off excessive); DBS, UOB +0.6%;
# Hongkong Land +2.5%; Mapletree Logistics -2.9%. Seatrium -1.6% to S$1.22 (RSI near 0, -14% in five days).
# Base cases still discount analyst targets heavily: many were set before the November slide.
P = {}

# ---------- AI & chips ----------
P[('long','ai','US')] = [
 ('TSM', "Makes almost every leading AI chip, whoever designs it. Revenue +51% at about 15.6x forward earnings; up 14.5% in five days but still 25% below its high.",
  "November sales (~Dec 10); Q4 results Jan 14", "Taiwan geopolitics; US chip-access rules", (-20,15,36), 'High', 'Core holding'),
 ('AVGO', "Custom AI chips plus networking: revenue +86% at about 17x forward earnings, 33% off its high. +3.8% Monday ahead of results.",
  "Q4 results Dec 9", "Lumpy custom-chip orders", (-24,16,42), 'High', 'Leader at a discount'),
 ('NVDA', "About 9x forward earnings after revenue +103%; up 21% in five days. Huang told the House he did not compromise security; the Senate hearing is Thursday.",
  "Hearings pass; estimate upgrades; CES and GTC", "Board shake-up talk; export rules", (-28,18,50), 'High', 'Leader, cheap'),
 ('MU', "Memory is still the tightest part of AI servers: revenue +379% at about 3.4x forward earnings. +6.7% Monday, +16% in five days.",
  "FQ1 results Dec 17", "Softer NAND pricing in 2027; 8-9% daily swings", (-42,15,55), 'Medium', 'Cycle leader, more risk'),
 ('COHR', "Coherent: the largest independent laser maker now that Marvell is buying Lumentum. ~$20B multi-year optics deals and a $2B buyback; about 15x forward earnings, 43% off its high.",
  "Buyback; FQ2 results (Feb)", "9% daily swings; gives back the bounce", (-35,15,52), 'Medium', 'Optics leader'),
]
P[('long','ai','SGX')] = [
 ('V03.SI', "Venture: net cash, about 15x earnings, low volatility; analysts see about 35% upside. Eased 0.4% Tuesday.",
  "Analyst upgrades", "Slow revenue growth (+7%)", (-12,11,25), 'High', 'Steady value'),
 ('558.SI', "UMS makes precision parts for chip-equipment makers: revenue +61%, about 18x earnings. +4.7% Tuesday after +4% Monday, still 39% off its high.",
  "Chip-equipment spending outlook", "Follows US equipment makers", (-30,13,45), 'Medium', 'Equipment supplier'),
 ('5DD.SI', "Micro-Mechanics: revenue +45%, 38% off its high, about 20x earnings; +3.5% Tuesday.",
  "Q1 FY27 results", "Small and thinly traded", (-24,12,36), 'Medium', 'Growth at a discount'),
 ('AWX.SI', "AEM bounced 6.1% Tuesday to S$5.76, the best Next 50 stock, after an analyst called the lawsuit sell-off excessive. Revenue doubled in Q3; about 15x earnings.",
  "Court filings; FY results (Feb)", "Cohu lawsuit could drag on or seek an injunction; one large customer", (-45,10,55), 'Speculative', 'Legal overhang'),
 ('E28.SI', "Frencken builds modules for chip and medical equipment; 53% off its high at about 14x earnings. +1.9% Tuesday.",
  "Equipment recovery", "Flat revenue", (-26,10,36), 'Medium', 'Recovery'),
]
P[('swing','ai','US')] = [
 ('AVGO', "+3.8% Monday into its Dec 9 results; less stretched than memory (RSI 51).",
  "Q4 results Dec 9", "Results disappoint", (-13,6,18), 'Medium', 'Into results'),
 ('CRDO', "Credo's revenue doubled to $540M and it guided about 20% higher next quarter. Up 20% in five days into the print, still 60% off its high.",
  "Estimate upgrades after results", "Sell-the-news; 10% daily swings", (-20,8,28), 'Medium', 'Post-results'),
 ('MU', "Leads the memory rebound (+16% in five days); results Dec 17 fall inside the window.",
  "FQ1 results Dec 17", "Memory pricing worries return", (-20,7,25), 'Medium', 'Into results'),
 ('TSM', "+14.5% in five days, RSI 44.", "November sales ~Dec 10", "Chip selling returns", (-11,5,15), 'Medium', 'Quality'),
 ('NVDA', "Rose Tuesday as the House briefing passed; Senate hearing Thursday. RSI 39, 36% off its high.",
  "Hearing passes quietly; upgrades", "Hearing headlines; board changes", (-15,6,20), 'Medium', 'Laggard catch-up'),
]
P[('swing','ai','SGX')] = [
 ('558.SI', "UMS up two days running (RSI 52) after an 18% one-month drop.", "Equipment read-across", "US chips fade again", (-15,5,16), 'Medium', 'Rebound'),
 ('V03.SI', "Venture RSI 40; the steadiest name in the group.", "Analyst upgrades", "Low growth", (-6,3,9), 'High', 'Range'),
 ('AWX.SI', "AEM +6% Tuesday, back to S$5.76 after Monday's lawsuit drop.", "Rebound continues", "More legal headlines", (-20,4,20), 'Speculative', 'Washout rebound'),
 ('5DD.SI', "Micro-Mechanics +3.5% Tuesday (RSI 58).", "Results", "Thin trading", (-10,4,12), 'Medium', 'Support'),
 ('E28.SI', "Frencken +1.9% Tuesday (RSI 40).", "Bounce", "Flat revenue", (-12,4,14), 'Speculative', 'Oversold rebound'),
]
P[('intraday','ai','US')] = [
 ('CRDO', "Revenue +101% and a strong guide after Tuesday's close.", "Post-results gap holds", "Gap fades on profit-taking", (-7,0.5,7), 'Medium', 'Post-results'),
 ('MRVL', "Beat and raised, but slipped 2-4% after hours following a 6% Tuesday rally; Lumentum dilution worries.", "Dip buyers on the strong guide", "Sell-the-news extends", (-5,0,5), 'Speculative', 'Post-results'),
 ('ALAB', "Astera Labs: AI connectivity peer of Credo; +5.9% Monday.", "Read-across from Credo", "Volatile (10% daily)", (-6,0.3,6), 'Speculative', 'Read-across'),
 ('NVDA', "Huang's House briefing passed; Senate hearing Thursday.", "Relief buying", "Hearing headlines", (-4,0.2,4), 'Medium', 'Laggard'),
 ('MU', "+6.7% Monday, +16% in five days.", "Memory momentum", "Profit-taking", (-5,0.2,5), 'Medium', 'Momentum'),
]
P[('intraday','ai','SGX')] = [
 ('AWX.SI', "Rose 6.1% Tuesday after Monday's 11% drop.", "Next session: follow-through", "Legal headlines", (-6,0.4,6), 'Speculative', 'Rebound'),
 ('558.SI', "Rose 4.7%.", "Next session: follow-through", "Fades", (-4,0.3,4), 'Medium', 'Momentum'),
 ('5DD.SI', "Rose 3.5%.", "Next session", "Thin trading", (-3,0.2,3), 'Medium', 'Momentum'),
 ('E28.SI', "Rose 1.9%.", "Next session", "Thin trading", (-3,0.2,3), 'Medium', 'Bounce'),
 ('V03.SI', "Eased 0.4% (RSI 40).", "Next session", "Small range", (-2,0.2,2), 'Medium', 'Range'),
]

# ---------- Health ----------
P[('long','hc','US')] = [
 ('LLY', "Obesity-drug leader: revenue +39%, 3% off its high. Little analyst upside left, so the base case is modest.",
  "Orforglipron launch; Q4 results (Feb)", "Drug-price policy", (-16,8,25), 'High', 'Defensive growth'),
 ('ARGX', "argenx: revenue +52% from Vyvgart, 6% off its high, 15% analyst upside; low daily swings (2%).",
  "New indications in 2027", "Competition in myasthenia gravis", (-15,10,28), 'Medium', 'Growth leader'),
 ('MDGL', "Madrigal's liver drug Rezdiffra is growing fast (revenue +50%); 28% off its high with 59% analyst upside; up 14% in five days.",
  "Script data; EU rollout", "Competition from GLP-1 drugs", (-22,18,45), 'Medium', 'Takeover-era growth'),
 ('VRTX', "Vertex: steady growth (+12%), 8% off its high after -3.2% Monday; about 26x earnings.",
  "Pain-drug launch; kidney data", "Valuation", (-14,8,22), 'Medium', 'Steady growth'),
 ('MRK', "Merck: about 16x forward earnings, 9% off its high. Summit's drug beating Keytruda + chemo is a long-term threat.",
  "Keytruda subcutaneous rollout", "Keytruda patent cliff (2028); Summit/Akeso rival", (-14,6,18), 'Medium', 'Value'),
]
P[('long','hc','SGX')] = [
 ('Q0F.SI', "IHH runs hospitals across Asia; analysts see 30% upside at about 27x earnings.", "Q4 results (Feb)", "Currency swings", (-12,11,24), 'Medium', 'Regional leader'),
 ('C2PU.SI', "Parkway Life REIT: steady hospital and nursing-home rents, 7% off its high.", "Dividend", "US rates (10-yr ~4.9%)", (-8,7,15), 'High', 'Income'),
 ('AP4.SI', "Riverstone: Q3 revenue at a 3-year high; about 15x earnings with 18% analyst upside; RSI 70. New CEO from Dec 1.", "New CEO's plans", "Glove price competition; overbought", (-15,8,22), 'Medium', 'Value with momentum'),
 ('BSL.SI', "Raffles Medical: Singapore hospital group, 23% off its high, steady; -1.8% Tuesday.", "Results (Feb)", "Shrinking revenue (-7%)", (-10,8,18), 'Medium', 'Recovery'),
 ('H02.SI', "Haw Par (Tiger Balm) trades near 9.8x earnings with a large cash and investment pile; 31% off its high.", "Results (Feb)", "Revenue down 8%", (-12,6,16), 'Medium', 'Value'),
]
P[('swing','hc','US')] = [
 ('LLY', "Defensive leader, 3% off its high.", "Orforglipron news", "Rotation back into tech", (-8,3,10), 'High', 'Defensive'),
 ('MDGL', "Up 14% in five days (RSI 50); 59% analyst upside.", "Script data; deal talk", "Biotech risk-off", (-12,5,18), 'Medium', 'Momentum'),
 ('VKTX', "Up 32% in five days and 21% in a month (RSI 62); obesity-pill data are the driver.", "Data and deal talk", "Gives back the run", (-20,5,22), 'Speculative', 'Momentum'),
 ('INSM', "Sanofi agreed to pay $175 cash; the stock is ~$170.5, a 2.6% gap. Close expected H1 2027.", "Deal approvals; rival bid", "Deal breaks (falls back toward ~$120)", (-30,1.5,5), 'Medium', 'Merger arbitrage'),
 ('UNH', "RSI 34 after the CMS audit-proposal drop; about 15x forward earnings.",
  "2027 outlook; comments to Jan 19", "Rule finalised as written; health sector weak Tuesday", (-15,4,18), 'Speculative', 'Policy-shock rebound'),
]
P[('intraday','hc','US')] = [
 ('MRNA', "+6.6% Monday, +25% in five days on 4x normal volume.", "Momentum", "Profit-taking; health weak Tuesday", (-5,0.2,5), 'Speculative', 'Momentum'),
 ('RXRX', "+12.4% Monday (RSI 34).", "Bounce extends", "Volatile", (-6,0.2,6), 'Speculative', 'Bounce'),
 ('TEM', "+7.2% Monday from RSI 20.", "Oversold bounce", "Volatile", (-5,0.2,5), 'Speculative', 'Bounce'),
 ('BEAM', "+6.4%, +22% in five days.", "Gene-editing momentum", "Profit-taking", (-5,0.2,5), 'Speculative', 'Momentum'),
 ('INSM', "Trades ~2.6% under the $175 cash offer.", "Spread narrows", "Deal risk", (-1,0.1,1), 'High', 'Merger arbitrage'),
]
P[('swing','hc','SGX')] = [
 ('AP4.SI', "Riverstone up 5% in a month (RSI 70); new CEO started Dec 1.", "New CEO's plans", "Overbought; glove prices", (-8,3,10), 'Medium', 'Momentum'),
 ('Q0F.SI', "IHH RSI 45, eased 0.8% Tuesday.", "Results", "Ringgit swings", (-6,3,9), 'Medium', 'Pullback'),
 ('C2PU.SI', "Parkway Life REIT: lowest-volatility name in the group; heavy volume Tuesday (3.6x).", "Dividend", "Rates", (-4,2,6), 'High', 'Range'),
 ('H02.SI', "Haw Par -1.4% Tuesday (RSI 49); cash-rich.", "Support", "Low growth", (-5,2,6), 'Medium', 'Value'),
 ('BSL.SI', "Raffles Medical -1.8% Tuesday (RSI 43).", "Support", "Low volume", (-5,2,6), 'Medium', 'Range'),
]
P[('intraday','hc','SGX')] = [
 ('AP4.SI', "Rose 0.7% (RSI 70).", "Next session: momentum", "Overbought", (-2.5,0.2,2.5), 'Medium', 'Momentum'),
 ('C2PU.SI', "Eased 0.3% on heavy volume.", "Next session", "Small range", (-1,0.2,1), 'Medium', 'Range'),
 ('Q0F.SI', "Eased 0.8%.", "Next session", "Small range", (-2,0.2,2), 'Medium', 'Range'),
 ('H02.SI', "Fell 1.4%.", "Next session: bounce", "Small range", (-1.5,0.2,1.5), 'Medium', 'Bounce watch'),
 ('BSL.SI', "Fell 1.8%.", "Next session: bounce", "Small range", (-1.5,0.2,1.5), 'Medium', 'Bounce watch'),
]

# ---------- Finance ----------
P[('long','fin','US')] = [
 ('JPM', "Best-run US bank, 12% off its high at about 12.6x forward earnings. Strong jobs data and higher rates support interest income.", "Q4 results Jan 14", "Credit cycle; market swings", (-15,8,22), 'High', 'Core holding'),
 ('V', "Visa: steady growth (+13%), 2% off its high; little AI exposure.", "Holiday spending", "Card-fee regulation", (-12,6,18), 'High', 'Defensive growth'),
 ('GS', "About 11x forward earnings, 28% off its high; led Anthropic's record IPO. +2% Monday.",
  "Deal fees; Q4 results Jan 19", "Volatility hits deals and trading", (-20,10,28), 'Medium', 'Cyclical value'),
 ('NU', "Nubank: revenue +34% at about 12x forward earnings, 31% off its high; up 15% in five days.", "Q4 results (Feb)", "Brazil credit; strong dollar", (-30,15,45), 'Medium', 'Growth at a discount'),
 ('SE', "Sea: revenue +43%; $1B buyback. About 15x forward earnings, 51% off its high; up 12% in five days.",
  "Q4 results (Mar)", "Credit costs at Monee; competition", (-30,17,50), 'Medium', 'Oversold growth'),
]
P[('long','fin','SGX')] = [
 ('D05.SI', "DBS +0.6% Tuesday to S$66.60, the most-traded stock; kept its 81-cent quarterly dividend. 15% off its high (RSI 27).",
  "Q4 results (Feb)", "Margins if rates fall; stronger SGD", (-10,8,16), 'High', 'Income leader'),
 ('O39.SI', "OCBC was the only local bank to beat in Q3 and raised loan-growth guidance; flat Tuesday.",
  "Q4 results (Feb)", "Margin squeeze", (-10,7,15), 'Medium', 'Income'),
 ('U11.SI', "UOB +0.6% Tuesday; missed Q3 and cut margin guidance; 20% off its high (RSI 33).", "Fee recovery", "More credit provisions", (-12,7,17), 'Medium', 'Oversold income'),
 ('S68.SI', "SGX gains from volatile, busy markets; 19.5% off its high. From Jan 2027 its RegCo takes over IPO prospectus reviews.", "Monthly volume data", "Already priced (25x earnings)", (-12,8,18), 'Medium', 'Volatility winner'),
 ('AIY.SI', "iFAST: fintech platform, revenue +23%, 32% off its high with 53% analyst upside.", "HK pension business", "Market-driven volumes", (-18,14,36), 'Medium', 'Growth'),
]
P[('swing','fin','US')] = [
 ('MA', "Mastercard 1% off its high (RSI 54); holiday spending in focus.", "Holiday spending data", "Rotation into tech", (-6,2.5,7), 'High', 'Steady'),
 ('NU', "Nubank up 15% in five days (RSI 55).", "Momentum", "Brazil swings", (-10,4,12), 'Medium', 'Momentum'),
 ('GS', "Goldman +2% Monday (RSI 34) as deal sentiment improved.", "Deal news", "Market swings", (-9,4,11), 'Medium', 'Oversold quality'),
 ('HOOD', "Robinhood rose ~6.5% Tuesday on plans for weekend trading from January; 49% off its high with 78% analyst upside.", "Monthly metrics; weekend-trading launch", "Crypto weakness; 5% daily swings", (-15,6,20), 'Speculative', 'News-driven rebound'),
 ('SCHW', "Schwab RSI 55, up 5% in a month; about 12x forward earnings.", "Monthly client metrics", "Market swings", (-8,3,10), 'Medium', 'Relative strength'),
]
P[('swing','fin','SGX')] = [
 ('D05.SI', "DBS +0.6% Tuesday from RSI 27.", "Dividend support", "Margin worries", (-4,3,7), 'High', 'Oversold income'),
 ('U11.SI', "UOB +0.6% Tuesday (RSI 33).", "Rebound", "Further downgrades", (-5,3,8), 'Medium', 'Oversold rebound'),
 ('S68.SI', "SGX eased 0.3% Tuesday (RSI 49); busy markets lift volumes.", "Volume data", "Valuation", (-5,3,8), 'Medium', 'Volatility winner'),
 ('O39.SI', "OCBC flat Tuesday (RSI 25).", "Post-results recovery", "Margin squeeze", (-4,2,6), 'Medium', 'Oversold'),
 ('AIY.SI', "iFAST flat Tuesday (RSI 32).", "Rebound", "Market-driven", (-8,3,10), 'Medium', 'Oversold rebound'),
]
P[('intraday','fin','US')] = [
 ('HOOD', "Rose ~6.5% Tuesday on the weekend-trading plan.", "Follow-through", "Gap fades", (-5,0.2,5), 'Speculative', 'News momentum'),
 ('GS', "+2% Monday.", "Deal sentiment", "Market swings", (-2.5,0.2,2.5), 'Medium', 'Momentum'),
 ('C', "Citi +1.3% Monday on 1.8x normal volume; about 9x forward earnings.", "Rate-hike beneficiary", "Small range", (-2.5,0.2,2.5), 'Medium', 'Momentum'),
 ('AFRM', "+1.8% Monday, +17% in five days.", "Holiday-spending momentum", "Profit-taking", (-4,0.2,4), 'Speculative', 'Momentum'),
 ('IBKR', "+1% Monday, +11% in five days.", "Momentum", "Small range", (-3,0.2,3), 'Medium', 'Momentum'),
]
P[('intraday','fin','SGX')] = [
 ('D05.SI', "Rose 0.6% on heavy volume (RSI 27).", "Next session: follow-through", "Trend down", (-1.3,0.2,1.5), 'High', 'Bounce'),
 ('U11.SI', "Rose 0.6%.", "Next session", "Small range", (-1.3,0.2,1.5), 'Medium', 'Bounce'),
 ('O39.SI', "Flat.", "Next session", "Small range", (-1.3,0.2,1.5), 'Medium', 'Range'),
 ('S68.SI', "Eased 0.3%.", "Next session", "Small range", (-1.5,0.2,1.5), 'Medium', 'Range'),
 ('G07.SI', "Great Eastern flat; low volume.", "Next session", "Small range", (-1.5,0.1,1.5), 'Medium', 'Range'),
]

# IPO tab (6-month view), all markets
P[('ipo','all','US')] = [
 ('SPCX', "SpaceX (IPO $135) is about $138, +8% in five days but 35% under its high. Reports linked it to a major data-centre project with Bloom Energy.",
  "Merger news; Starship progress; lock-up expiries", "Valuation; heavy capex; Musk headlines", (-35,12,45), 'Medium', 'Mega-cap IPO'),
 ('CHYM', "Chime (IPO $27) trades about 25% above its IPO price, 2.5% off its high (RSI 56).",
  "Member growth", "Fintech credit cycle", (-18,8,25), 'Medium', 'Post-IPO uptrend'),
 ('CTY', "City Therapeutics (IPO $18) jumped 19% Monday to a new high near $25, +30% in five days; 49% analyst upside.",
  "Pipeline updates", "Biotech swings (8-9% daily); overbought", (-35,10,45), 'Speculative', 'Post-IPO momentum'),
 ('IAM', "Iambic (IPO $16) rose 13% Monday to about $17.30, +32% in five days; AI-designed drugs.",
  "Pipeline data", "11% daily swings", (-40,10,50), 'Speculative', 'Post-IPO momentum'),
 ('ASBH', "American Savings Bank (IPO $16) is up 23% since listing with low swings for a new stock.",
  "Q4 results", "Bank-sector selling", (-12,5,15), 'Medium', 'Steady post-IPO'),
]

# ---------- Power & grid (data-center power) ----------
P[('long','pwr','US')] = [
 ('GEV', "GE Vernova: gas turbines and grid gear sold out for years, revenue +27%. +5.4% Monday, still 34% off its high with 48% analyst upside.", "Q4 results Jan 27", "Data-centre policy; valuation (30x)", (-25,15,40), 'High', 'Quality at a discount'),
 ('PWR', "Quanta builds the grid: revenue +57%, 24% off its high, RSI 51.", "Utility capex plans", "Data-centre policy", (-25,12,34), 'Medium', 'Grid builder'),
 ('CEG', "Constellation beat Q3 and raised 2026 guidance; 37% off its high (RSI 32), lagging the bounce.", "New long-term power deals", "Data-centre politics; PJM rules", (-22,13,32), 'High', 'Beat and raise'),
 ('ETN', "Eaton: electrical gear for data centres and utilities, 28% off its high at about 20x forward earnings.", "Q4 results Feb 2", "Data-centre orders slowing", (-20,12,32), 'Medium', 'Quality at a discount'),
 ('VRT', "Vertiv: data-centre cooling and power, revenue +61% at about 19x forward earnings, 50% off its high; +4.9% Monday.", "Order backlog updates", "Most exposed to a data-centre slowdown", (-35,17,52), 'Medium', 'Oversold growth'),
]
P[('long','pwr','SGX')] = [
 ('U96.SI', "Sembcorp: power and renewables at about 9x earnings, 23% off its high; -1.4% Tuesday.", "New contracts", "Power prices", (-12,8,18), 'Medium', 'Value'),
 ('BN4.SI', "Keppel: power, data centres and asset management, about 14.5x earnings with 40% analyst upside; +2.5% Tuesday from RSI 22.", "M1 deal terms; asset sales", "Execution; SG data-centre chip rule", (-14,11,25), 'Medium', 'Value'),
 ('DCRU.SI', "Digital Core REIT: US data-centre REIT, about 9x earnings with 65% analyst upside; fell 3.5% Tuesday on 3.5x normal volume.", "Leasing news", "Tenant concentration; US rates", (-16,10,26), 'Medium', 'Deep value'),
 ('AJBU.SI', "Keppel DC REIT: data-centre rents, 15.5% off its high (RSI 19 after -1.9% Tuesday).", "Dividend", "Rates", (-10,7,17), 'Medium', 'Income'),
 ('544.SI', "CSE Global: electrification and data-centre work, about 10x earnings, 53% off its high; +5% Tuesday.", "New orders", "Small and volatile", (-30,13,45), 'Speculative', 'Recovery'),
]
P[('swing','pwr','US')] = [
 ('GEV', "GE Vernova +5.4% Monday (RSI 43), +11% in five days.", "Order news", "AI capex fears", (-14,5,18), 'Medium', 'Rebound'),
 ('TLN', "Talen RSI 53, up 26% in three months; about 11.6x forward earnings.", "Capacity deals", "Data-centre politics", (-13,5,16), 'Medium', 'Relative strength'),
 ('PWR', "Quanta RSI 51; the steadiest name in AI power.", "Utility capex", "Data-centre policy", (-10,4,13), 'Medium', 'Trend'),
 ('VRT', "Vertiv +4.9% Monday, +13% in five days (RSI 45).", "Data-centre rebound", "AI hardware selling", (-15,5,18), 'Medium', 'Rebound'),
 ('BE', "Bloom Energy +18.6% Monday, +36% in five days, on reports tying it to a SpaceX data-centre project.", "Deal confirmation", "Unconfirmed report; 10% daily swings", (-25,5,25), 'Speculative', 'News momentum'),
]
P[('swing','pwr','SGX')] = [
 ('544.SI', "CSE Global +5% Tuesday, +8.5% in five days.", "New orders", "Volatile", (-15,4,16), 'Speculative', 'Base building'),
 ('BN4.SI', "Keppel +2.5% Tuesday from RSI 22.", "Deal details; asset sales", "Execution", (-7,3,10), 'Medium', 'Oversold rebound'),
 ('U96.SI', "Sembcorp RSI 33 after -1.4% Tuesday.", "Contracts", "Power prices", (-5,2.5,7), 'Medium', 'Pullback'),
 ('AJBU.SI', "Keppel DC REIT RSI 19.", "Oversold bounce", "Rates", (-5,1.5,6), 'Medium', 'Oversold'),
 ('DCRU.SI', "Digital Core REIT -3.5% Tuesday on heavy volume (RSI 35).", "Support", "US data-centre worries", (-8,2,8), 'Medium', 'Range'),
]
P[('intraday','pwr','US')] = [
 ('BE', "+18.6% Monday on the SpaceX data-centre report.", "Momentum", "10% daily swings; report unconfirmed", (-7,0.2,7), 'Speculative', 'Momentum'),
 ('GEV', "+5.4% Monday.", "Follow-through", "AI power selling", (-3.5,0.2,3.5), 'Medium', 'Momentum'),
 ('VRT', "+4.9% Monday.", "Follow-through", "AI hardware selling", (-5,0.2,5), 'Medium', 'Momentum'),
 ('SMR', "+7% Monday (RSI 22).", "Oversold bounce", "84% off its high; volatile", (-6,0,6), 'Speculative', 'Bounce'),
 ('OKLO', "+3.8% Monday (RSI 31).", "Nuclear bounce", "8% daily swings", (-6,0,6), 'Speculative', 'Bounce'),
]
P[('intraday','pwr','SGX')] = [
 ('544.SI', "Rose 5%.", "Next session: follow-through", "Volatile", (-5,0.3,5), 'Speculative', 'Momentum'),
 ('BN4.SI', "Rose 2.5% on 1.75x volume.", "Next session: follow-through", "Fades", (-2,0.3,2.5), 'Medium', 'Bounce'),
 ('U96.SI', "Fell 1.4%.", "Next session", "Small range", (-1.5,0.2,1.8), 'Medium', 'Range'),
 ('AJBU.SI', "Fell 1.9% (RSI 19).", "Next session: bounce", "Rates", (-1.2,0.2,1.2), 'Medium', 'Bounce watch'),
 ('DCRU.SI', "Fell 3.5% on heavy volume.", "Next session: bounce", "More selling", (-2,0.2,2), 'Medium', 'Bounce watch'),
]

# ---------- Defence & industrials ----------
P[('long','def','US')] = [
 ('GE', "GE Aerospace: jet-engine services boom, revenue +16%, 13% off its high; up 6% in a month and +2.4% Monday.", "Q4 results Jan 21", "Valuation (36x)", (-15,10,26), 'High', 'Quality'),
 ('RTX', "RTX: missiles and engines, revenue +11%, steady; 15% analyst upside. Gulf attacks keep air-defence demand high.", "Q4 results Jan 26", "Engine issues", (-12,10,24), 'High', 'Core defence'),
 ('HWM', "Howmet: jet-engine parts, revenue +29%, 24% off its high with 34% analyst upside; up 7% in a month.", "Aerospace build rates", "Valuation (33x)", (-20,13,32), 'Medium', 'Growth at a discount'),
 ('LHX', "L3Harris: space and missile sensors, 29% off its high, 24.5% analyst upside.", "Golden Dome contracts", "Budget fights", (-15,12,30), 'Medium', 'Value'),
 ('NOC', "Northrop: B-21 and missile defence, about 19x earnings, 27% off its high; RSI 63.", "Golden Dome contracts", "Budget fights", (-15,10,27), 'Medium', 'Value'),
]
P[('long','def','SGX')] = [
 ('S63.SI', "ST Engineering: record S$37.7B order book and nine-month revenue +10%; 24% off its high (RSI 31) with 31% analyst upside.", "Contract wins; FY results (Feb)", "Valuation (22x)", (-12,12,26), 'High', 'Quality on a dip'),
 ('BS6.SI', "Yangzijiang Shipbuilding: about 7x earnings, revenue +36%; 19% off its high; +1.7% Tuesday.", "New ship orders", "US port fees on Chinese ships; new tariffs", (-18,13,32), 'Medium', 'Value'),
 ('S59.SI', "SIA Engineering: aircraft maintenance, 25% off its high, 34% analyst upside.", "Air travel", "Revenue falling (-11%)", (-10,10,24), 'Medium', 'Recovery'),
 ('C52.SI', "ComfortDelGro: steady transport earnings at about 13.4x; flat Tuesday (RSI 24).", "Overseas contracts", "Slow growth", (-8,7,15), 'Medium', 'Steady'),
 ('H22.SI', "Hong Leong Asia: engines and building materials at about 7.6x earnings, 52% off its high; -1.1% Tuesday.", "Results (Feb)", "China demand; no floor yet", (-28,15,50), 'Speculative', 'Deep value'),
]
P[('swing','def','US')] = [
 ('NOC', "Northrop RSI 63; missile defence in focus after Gulf attacks.", "Golden Dome news", "Rotation back to tech", (-6,3,9), 'Medium', 'Relative strength'),
 ('LMT', "Lockheed RSI 59, +8% in five days, heavy volume (1.9x).", "Defensive rotation; Gulf tension", "F-35 issues", (-6,3,9), 'Medium', 'Rotation'),
 ('AXON', "Axon +26% in five days (RSI 72), still 43% off its high; 48% analyst upside.", "Analyst updates", "Overbought; gives back the bounce", (-18,5,20), 'Speculative', 'Post-earnings rebound'),
 ('HWM', "Howmet up 7% in a month (RSI 54).", "Aerospace data", "Valuation", (-8,4,11), 'Medium', 'Trend'),
 ('CAT', "Caterpillar +12% in five days on heavy volume (1.6x); power-generation gear for data centres. ISM at 55.4 helps.", "Data-centre power orders", "46% off its high; cyclical", (-12,5,15), 'Medium', 'Rebound'),
]
P[('swing','def','SGX')] = [
 ('S63.SI', "ST Engineering RSI 31 after a 14% one-month drop.", "Contract wins", "Holder selling", (-6,4,10), 'Medium', 'Oversold rebound'),
 ('BS6.SI', "Yangzijiang +1.7% Tuesday (RSI 35).", "Orders", "Trade fees", (-8,4,12), 'Medium', 'Support'),
 ('S59.SI', "SIA Engineering RSI 40; flat Tuesday.", "Air travel", "Slow growth", (-6,2,7), 'Medium', 'Oversold'),
 ('C52.SI', "ComfortDelGro RSI 24.", "Support", "Slow growth", (-4,1.5,5), 'Medium', 'Oversold'),
 ('H22.SI', "Hong Leong Asia -1.1% Tuesday (RSI 33).", "Bounce", "China demand", (-12,3,14), 'Speculative', 'Base building'),
]
P[('intraday','def','US')] = [
 ('AVAV', "+4.8% Monday (RSI 27); results Dec 8 (per Yahoo).", "Bounce extends", "Volatile", (-5,0.2,5), 'Speculative', 'Bounce'),
 ('LMT', "Heavy volume Monday; Gulf missile attacks Tuesday.", "Defence bid", "Small range", (-2.5,0.2,2.5), 'Medium', 'News flow'),
 ('GE', "+2.4% Monday.", "Follow-through", "Small range", (-2.5,0.2,2.5), 'Medium', 'Momentum'),
 ('BA', "+2.3% Monday, +10% in five days.", "Momentum", "Small range", (-2.5,0.2,2.5), 'Medium', 'Momentum'),
 ('CAT', "+1.8% Monday on heavy volume.", "Strong ISM", "Cyclical selling", (-3,0.2,3), 'Medium', 'Momentum'),
]
P[('intraday','def','SGX')] = [
 ('BS6.SI', "Rose 1.7%.", "Next session: follow-through", "Tariff headlines", (-2.5,0.3,2.5), 'Medium', 'Momentum'),
 ('S63.SI', "Rose 0.5% (RSI 31).", "Next session", "Trend down", (-2.5,0.3,3), 'Medium', 'Bounce watch'),
 ('S59.SI', "Flat.", "Next session", "Small range", (-1.5,0.2,1.5), 'Medium', 'Range'),
 ('C52.SI', "Flat (RSI 24).", "Next session", "More selling", (-1.5,0.2,1.5), 'Medium', 'Bounce watch'),
 ('H22.SI', "Fell 1.1%.", "Next session", "Thin trading", (-3,0.2,3), 'Speculative', 'Range'),
]

# ---------- Energy (oil and gas) ----------
P[('long','nrg','US')] = [
 ('CVX', "Chevron: revenue +35%, about 12.9x earnings, 10% off its high. Oil jumped ~5% Tuesday to WTI $86 on Hormuz tanker attacks.", "Hess integration; buybacks", "Oil falls back if Gulf exports hold up", (-16,8,24), 'High', 'Core energy'),
 ('XOM', "Exxon: steady cash flow, about 12.9x earnings, 14% analyst upside.", "Buybacks; higher oil", "Oil price drop", (-15,7,21), 'High', 'Core energy'),
 ('LNG', "Cheniere: US gas exports on long contracts; less tied to oil. 6% off its high (RSI 74); Gulf disruption helps US LNG.", "New export capacity", "Gas price swings; overbought", (-15,7,22), 'Medium', 'Steady'),
 ('FANG', "Diamondback: low-cost Permian producer at about 8.6x earnings, 30% analyst upside.", "Buybacks; higher oil", "Oil price drop", (-22,12,32), 'Medium', 'Value'),
 ('EOG', "EOG: about 8.9x earnings, revenue +43%, 8.5% off its high.", "Buybacks", "Oil price drop", (-16,7,22), 'Medium', 'Value'),
]
P[('long','nrg','SGX')] = [
 ('BN4.SI', "Keppel: energy infrastructure, data centres and asset management at about 14.5x earnings; +2.5% Tuesday.", "Asset sales; M1 deal terms", "Execution", (-13,10,22), 'Medium', 'Value'),
 ('5E2.SI', "Seatrium fell another 1.6% Tuesday to S$1.22, -14% in five days with RSI near zero. About 8.4x earnings and 88% analyst upside, but no floor yet.", "New orders; higher oil", "Order book shrinking; contract delays", (-22,8,30), 'Speculative', 'Recovery, falling knife'),
 ('RE4.SI', "Geo Energy +3.5% Tuesday; about 7x earnings.", "Q3 update", "Indonesian policy risk", (-35,8,40), 'Speculative', 'Rebound'),
 ('5LY.SI', "Marco Polo Marine +1% Tuesday after a profit-warning sell-off; about 8.5x earnings.", "FY results", "Profit falling; thin trading", (-30,5,30), 'Speculative', 'Broken growth'),
 ('5WH.SI', "Rex International is in a long downtrend (-77% from its high) even with oil up; no setup.", "None", "Further losses", (-30,-5,20), 'Speculative', 'Avoid'),
]
P[('swing','nrg','US')] = [
 ('DVN', "Devon (RSI 56); about 8.5x earnings, 36% analyst upside; more oil-price leverage than the majors.", "Oil holds above $85", "Oil price drop", (-10,5,14), 'Medium', 'Oil leverage'),
 ('FANG', "Diamondback RSI 57.", "Higher oil; buybacks", "Oil price drop", (-10,4,12), 'Medium', 'Value'),
 ('OXY', "Occidental: oil-heavy at about 10.5x earnings, 17% off its high.", "Higher oil", "Debt; oil price drop", (-10,4,13), 'Medium', 'Oil leverage'),
 ('COP', "ConocoPhillips RSI 57, 10% off its high.", "Higher oil", "Oil price drop", (-8,3,10), 'Medium', 'Steady'),
 ('LNG', "Cheniere RSI 74; gas exports, not crude.", "Export capacity", "Overbought", (-8,2,9), 'Medium', 'Relative strength'),
]
P[('intraday','nrg','US')] = [
 ('OXY', "Oil +5% Tuesday on Hormuz attacks.", "Follow-through if oil holds", "Oil reverses", (-3,0.2,3), 'Medium', 'Oil momentum'),
 ('DVN', "+2.5% Monday on heavy volume; oil up again Tuesday.", "Follow-through", "Oil reverses", (-3,0.2,3), 'Medium', 'Momentum'),
 ('FANG', "Permian producer; oil +5% Tuesday.", "Follow-through", "Oil reverses", (-3,0.2,3), 'Medium', 'Oil momentum'),
 ('HAL', "Oil-service name, +6% in five days.", "Higher oil", "Small range", (-3,0.2,3), 'Medium', 'Momentum'),
 ('LNG', "Near its high (RSI 74).", "Gulf disruption", "Overbought", (-2.5,0.1,2.5), 'Medium', 'Momentum'),
]
P[('swing','nrg','SGX')] = [
 ('BN4.SI', "Keppel +2.5% Tuesday.", "Merger details", "Execution", (-7,3,10), 'Medium', 'Oversold rebound'),
 ('5E2.SI', "Seatrium RSI near zero after a 14% five-day drop.", "Oversold bounce; orders", "More selling", (-12,3,14), 'Speculative', 'Oversold, falling'),
 ('RE4.SI', "Geo Energy +3.5% Tuesday; coal and oil prices firm.", "Support", "Bounce fails", (-20,2,20), 'Speculative', 'Rebound'),
 ('5LY.SI', "Marco Polo Marine +1% Tuesday, +8.6% in five days.", "Results detail", "More selling", (-15,2,15), 'Speculative', 'Post-warning'),
 ('5WH.SI', "Rex International: no setup.", "None", "Further losses", (-12,-2,8), 'Speculative', 'Avoid'),
]
P[('intraday','nrg','SGX')] = [
 ('5E2.SI', "Fell 1.6% (RSI near zero) on 2x volume.", "Next session: oversold bounce, oil higher", "More selling", (-4,0.3,4), 'Speculative', 'Bounce watch'),
 ('RE4.SI', "Rose 3.5%.", "Next session: oil up overnight", "Fades", (-6,0.3,6), 'Speculative', 'Momentum'),
 ('BN4.SI', "Rose 2.5%.", "Next session", "Fades", (-2,0.3,2.5), 'Medium', 'Momentum'),
 ('5LY.SI', "Rose 1%.", "Next session", "Thin trading", (-5,0,5), 'Speculative', 'Post-warning'),
 ('5WH.SI', "Penny stock in a downtrend; avoid.", "None", "Further losses", (-5,-1,4), 'Speculative', 'Avoid'),
]

IPO_LIST = [
 # sym, name, ipo_date, ipo_price, sector, status
 ('ANT','Anthropic (Nasdaq: ANT; priced $83, record ~$81B raised; back above $100 after Amodei said next-model pretraining is delayed at least six weeks for safety; 303M more insider shares unlock Dec 15)','2026-11-19',83.00,'ai','Listed'),
 ('ABGC','American Barrick Gold (Barrick gold carve-out; ~$6B est.; filed, eligible to launch, not scheduled this week)','2026-12-01',None,'nrg','Filed'),
 ('CORE','Core Specialty (specialty P&C insurer; filed, eligible to launch, not scheduled this week)','2026-12-01',None,'fin','Filed'),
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

# Dec 1 and Nov 30 posts come from trackserenity.com (read Dec 1, page updated 13:41 UTC); older ones from earlier tracker reads.
X_POSTS = [
 ('2026-12-01T06:12','ANT', "Via tracker: reposts a Guardian report claiming Anthropic broke a post-quantum encryption standard (unverified); says ~$1T a year of AI capex is cheap given the security stakes."),
 ('2026-12-01T05:18','AMZN', "Via tracker: bullish Sivers update - $1.5-2B of yearly laser capacity, laser orders via WT Microelectronics expected soon, hyperscaler and module-maker talks, and a possible Amazon satellite chip deal."),
 ('2026-12-01T04:09','AMZN', "Via tracker: says he underrated Sivers' wireless/satellite side; notes a planned US dual listing in H1 2027."),
 ('2026-12-01T03:36','COHR LITE NVDA', "Via tracker: argues high-power lasers for co-packaged optics are worth far more per unit than pluggable lasers; says Lumentum and Coherent capacity is mostly allocated to that."),
 ('2026-12-01T01:11','NVDA', "Via tracker: comments on a Semafor report that Nvidia is weighing sweeping board changes."),
 ('2026-11-30T13:49','', "Via tracker (in Chinese): won't tell followers what to buy; will share new ideas in January and is waiting for his optical and storage holdings to recover."),
 ('2026-11-30T13:01','', "Via tracker (in Chinese): jokes about an unverified claim that AI broke 2048-bit RSA; says he stays bullish on AI."),
 ('2026-11-30T09:24','', "Via tracker (in Japanese): says Kioxia is his largest holding by value and that Aschenbrenner's Situational Awareness fund backs it."),
 ('2026-11-29T18:40','AXTI', "Via tracker: AXT is his favourite optical name, citing a Bernstein co-packaged-optics note."),
 ('2026-11-29T17:34','IREN CRWV', "Via tracker: defends IREN near $13, citing a $20B+ backlog and a $4B+ revenue-run-rate target."),
 ('2026-11-29T16:09','AXTI LITE COHR', "Via tracker: says AXT supplies about 40% of the indium-phosphide chain that Lumentum and Coherent depend on."),
 ('2026-11-29T15:56','AXTI AAOI', "Via tracker: says the AI crash doesn't make AI a bubble."),
 ('2026-11-24T19:47','SNDK', "Via tracker: calls the memory sell-off indiscriminate; the market does not trust long-term supply deals, SanDisk's included."),
 ('2026-11-24','NBIS', "Via tracker: says Databricks picked Nebius as the neocloud it trusts for its workloads."),
]

EVENTS = [
 ('2026-11-30','Macro','S&P +0.65% to 7,344.73, Nasdaq +1.45% to 24,479.21, Dow +0.1% to 50,823.73', "Worst November for the S&P and Nasdaq since 2008. Memory led (MU +6.7%, WDC +10%, STX +10.6%); Bloom Energy +18.6%; Anthropic back above $100."),
 ('2026-11-30','Health','Summit Therapeutics ~+90%', "Its ivonescimab plus chemo beat Keytruda plus chemo in a Phase 3 lung-cancer trial."),
 ('2026-11-30','SGX','STI -0.1% to 4,988.56', "AEM -10.8% after Cohu's trade-secret lawsuit; Seatrium -3.9%."),
 ('2026-12-01','Macro','S&P +0.8% to ~7,405, Nasdaq +1.3% to 24,800, Dow +0.2% to 50,935', "ISM manufacturing 55.4, above forecasts; October job openings ~7.74M, highest since May 2024. 10-yr 4.93%. A Fed hike on Dec 9 stays priced."),
 ('2026-12-01','Energy','Oil +~5%: WTI $86.41, Brent $94.79', "Iran's Guards said three tankers hit mines leaving the Strait of Hormuz; Saudi Arabia intercepted missiles and drones. Oil had fallen in November."),
 ('2026-12-01','AI','Huang tells House committees he did not compromise national security', "Questions on the Megaspeed affair. Senate Banking hearing Thursday."),
 ('2026-12-01','AI','Marvell beats and guides Q4 to ~$3.9B (vs $3.73B expected)', "Data-centre revenue +75%. Shares +6% in the session, then -2-4% after hours. Filing to register its ~$115B all-stock Lumentum deal."),
 ('2026-12-01','AI','Credo revenue $540M (+101%)', "Guides next quarter to $645-655M, about 20% higher."),
 ('2026-12-01','Finance','Robinhood +6.5% on plans for weekend trading from January', ""),
 ('2026-12-01','SGX','STI +0.2% to 4,998.69', "AEM +6.1% to S$5.76; DBS, UOB +0.6%; Hongkong Land +2.5%; Mapletree Logistics -2.9%; Seatrium -1.6%. Breadth 262 up / 296 down."),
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
