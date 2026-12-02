# Analyst picks for 2026-12-03 SGT (snapshot 2026-12-02 17:13 UTC: US prices = Wed Dec 2 at ~12:10 ET, mid-session; SGX = Wed Dec 2 at 16:55 SGT, just before the close).
# Fields: sym, thesis, catalyst, risk, (low, base, high) % expected move, conviction, setup
# Horizons: long = 12 months, swing = ~4 weeks, intraday = rest of session (US) / next session (SGX), ipo = 6 months.
# The price snapshot is from midday; US closing moves quoted below come from news reports (StockTitan, Reuters via Kitco) and may differ from the price columns.
# Wed Dec 2 (Reuters, ~3pm ET): S&P +0.2% to ~7,418, Nasdaq -0.2% to ~24,741, Dow +0.8% to ~51,350. Chips fell (SMH -2.5% at the close).
# 10-yr yield above 5% for a second day; a 25bp Fed hike on Dec 9 is nearly fully priced. ADP: +76,000 private jobs in November. Jobs report Friday.
# Nvidia closed -3.2% ahead of Huang's Senate Banking testimony Thursday. In Tuesday's ~11-hour closed-door House session he agreed under oath that some chips were diverted to China.
# argenx +16% at the close: its empasiprubart beat the bar against IVIg in the Phase 3 EMPASSION trial in multifocal motor neuropathy. Amgen +3.4% on a Wells Fargo upgrade.
# Astera Labs -8.3% close (-12% at snapshot time); Credo -3.4% after results; Marvell flat after a ~7% premarket drop. SanDisk ~-4% to -7%.
# Oil: WTI +0.7% to $86.99, Brent +0.6% to $95.33 (Rigzone/Bloomberg) on Hormuz tanker attacks and Houthi attacks on Saudi Arabia; US SPR at a record low.
# Berkshire Hathaway said Warren Buffett died Tuesday at 96 (AP, as reported); Greg Abel already runs the company.
# SGX Wed: STI about -0.5% to ~4,975 (unofficial; REITs led losses, CICT -4.4%). Geo Energy +11%, Seatrium +1.7% from RSI near zero; UMS -3.4%.
# SGX volume ratios in the snapshot look inflated today, so they are not quoted.
P = {}

# ---------- AI & chips ----------
P[('long','ai','US')] = [
 ('TSM', "Makes almost every leading AI chip, whoever designs it. Revenue +51% at about 15.8x forward earnings; 24% below its high. Eased ~2% Wednesday with the chip group.",
  "November sales (~Dec 10); Q4 results Jan 14", "Taiwan geopolitics; US chip-access rules", (-20,15,36), 'High', 'Core holding'),
 ('AVGO', "Custom AI chips plus networking: revenue +86% at about 17.5x forward earnings, 30% off its high. Held up better than peers Wednesday (-0.7%).",
  "Q4 results Dec 9", "Lumpy custom-chip orders", (-24,16,42), 'High', 'Leader at a discount'),
 ('NVDA', "About 9x forward earnings after revenue +103%, 37% off its high. Fell 3.2% Wednesday; Huang admitted under oath some chips reached China, and testifies to the Senate Thursday.",
  "Hearings pass; estimate upgrades; CES and GTC", "Probe widens; export rules; board changes", (-30,16,50), 'High', 'Leader, cheap, headline risk'),
 ('MU', "Memory is still the tightest part of AI servers: revenue +379% at about 3.6x forward earnings. Flat Wednesday, +16% in five days.",
  "FQ1 results Dec 17", "Softer NAND pricing in 2027; 8-9% daily swings", (-42,15,55), 'Medium', 'Cycle leader, more risk'),
 ('COHR', "Coherent: the largest independent laser maker now that Marvell is buying Lumentum; ~$20B multi-year optics deals and a $2B buyback. About 16x forward earnings; +31% in five days, -3% Wednesday.",
  "Buyback; FQ2 results (Feb)", "9% daily swings; gives back the bounce", (-35,14,50), 'Medium', 'Optics leader'),
]
P[('long','ai','SGX')] = [
 ('V03.SI', "Venture: net cash, about 15x earnings, low volatility; analysts see about 35% upside. RSI 22 after a slow drift lower.",
  "Analyst upgrades", "Slow revenue growth (+7%)", (-12,11,25), 'High', 'Steady value'),
 ('558.SI', "UMS makes precision parts for chip-equipment makers: revenue +61%, about 17x earnings. Fell 3.4% Wednesday after two up days; 41% off its high.",
  "Chip-equipment spending outlook", "Follows US equipment makers (AMAT, LRCX fell ~3% Wednesday)", (-30,13,45), 'Medium', 'Equipment supplier'),
 ('5DD.SI', "Micro-Mechanics: revenue +45%, 39% off its high, about 20x earnings; -2.1% Wednesday.",
  "Q1 FY27 results", "Small and thinly traded", (-24,12,36), 'Medium', 'Growth at a discount'),
 ('AWX.SI', "AEM held S$5.74 (-0.4%) after Tuesday's 6% bounce. Revenue doubled in Q3; about 15x earnings.",
  "Court filings; FY results (Feb)", "Cohu lawsuit could drag on or seek an injunction; one large customer", (-45,10,55), 'Speculative', 'Legal overhang'),
 ('E28.SI', "Frencken builds modules for chip and medical equipment; 54% off its high at about 14x earnings.",
  "Equipment recovery", "Flat revenue", (-26,10,36), 'Medium', 'Recovery'),
]
P[('swing','ai','US')] = [
 ('AVGO', "Results Dec 9 fall inside the window; held up Wednesday while chips fell (RSI 49).",
  "Q4 results Dec 9", "Results disappoint", (-13,6,18), 'Medium', 'Into results'),
 ('MU', "Flat Wednesday after a 16% five-day run; results Dec 17 fall inside the window.",
  "FQ1 results Dec 17", "Memory pricing worries return (SanDisk fell Wednesday)", (-20,7,25), 'Medium', 'Into results'),
 ('CIEN', "Ciena +22% in five days into its Dec 10 results; optical networking demand from AI data centres. 53% off its high.",
  "Results Dec 10", "Sell-the-news; 7-8% daily swings", (-18,6,22), 'Medium', 'Into results'),
 ('ANET', "Arista +17% in five days, 9% off its high (RSI 50); one of the few AI names near highs.",
  "Data-centre network orders", "AI hardware selling", (-12,5,15), 'Medium', 'Relative strength'),
 ('TSM', "RSI 40 after a 2% dip; the steadiest large chip name.", "November sales ~Dec 10", "Chip selling returns", (-11,5,15), 'Medium', 'Quality'),
]
P[('swing','ai','SGX')] = [
 ('V03.SI', "Venture RSI 22; the steadiest name in the group.", "Analyst upgrades", "Low growth", (-6,3,9), 'High', 'Oversold range'),
 ('558.SI', "UMS -3.4% Wednesday after two up days (RSI 41).", "Equipment read-across", "US chips fade again", (-15,4,16), 'Medium', 'Pullback'),
 ('AWX.SI', "AEM steady at S$5.74 after Tuesday's bounce.", "Rebound continues", "More legal headlines", (-20,4,20), 'Speculative', 'Washout rebound'),
 ('MZH.SI', "Nanofilm +2.9% Wednesday, +12% in five days; 57% off its high.", "Bounce extends", "Thin trading; weak growth (+6%)", (-12,4,14), 'Speculative', 'Oversold rebound'),
 ('5DD.SI', "Micro-Mechanics -2.1% Wednesday (RSI 50).", "Results", "Thin trading", (-10,3,11), 'Medium', 'Support'),
]
P[('intraday','ai','US')] = [
 ('NVDA', "Fell 3.2% Wednesday into Huang's Senate Banking testimony Thursday.", "Relief if the hearing passes quietly", "New admissions or probe headlines", (-5,0,5), 'Speculative', 'Event day'),
 ('ALAB', "Astera Labs fell 8-12% Wednesday with no company news found; 59% off its high.", "Oversold bounce", "10% daily swings", (-7,0.3,7), 'Speculative', 'Bounce'),
 ('AVGO', "Held up Wednesday ahead of Dec 9 results.", "Into-results bid", "Chip selling", (-3.5,0.2,3.5), 'Medium', 'Relative strength'),
 ('MU', "Flat Wednesday while chips fell.", "Memory momentum", "SanDisk weakness spreads", (-5,0.2,5), 'Medium', 'Relative strength'),
 ('ANET', "+0.7% Wednesday while chips fell.", "Network demand", "AI hardware selling", (-4,0.2,4), 'Medium', 'Relative strength'),
]
P[('intraday','ai','SGX')] = [
 ('MZH.SI', "Rose 2.9%.", "Next session: follow-through", "Thin trading", (-3,0.3,3), 'Speculative', 'Momentum'),
 ('558.SI', "Fell 3.4%; US chip-equipment names fell ~3% overnight.", "Next session: bounce", "More selling", (-4,0,4), 'Speculative', 'Bounce watch'),
 ('AWX.SI', "Flat after Tuesday's 6% bounce.", "Next session", "Legal headlines", (-5,0.2,5), 'Speculative', 'Range'),
 ('V03.SI', "Eased 0.3% (RSI 22).", "Next session", "Small range", (-2,0.2,2), 'Medium', 'Range'),
 ('5DD.SI', "Fell 2.1%.", "Next session", "Thin trading", (-3,0.1,3), 'Medium', 'Range'),
]

# ---------- Health ----------
P[('long','hc','US')] = [
 ('LLY', "Obesity-drug leader: revenue +39%, 2% off its high; +2.8% Wednesday as health stocks led. Little analyst upside left, so the base case is modest.",
  "Orforglipron launch; Q4 results (Feb)", "Drug-price policy", (-16,8,25), 'High', 'Defensive growth'),
 ('ARGX', "argenx jumped 16% to a record after empasiprubart matched IVIg in multifocal motor neuropathy (Phase 3 EMPASSION). Revenue +52%; analyst targets have not caught up yet.",
  "Target upgrades; filings for the new drug", "Valuation after the jump (RSI 77)", (-18,8,25), 'Medium', 'Growth leader'),
 ('MDGL', "Madrigal's liver drug Rezdiffra is growing fast (revenue +50%); 28% off its high with 58% analyst upside.",
  "Script data; EU rollout", "Competition from GLP-1 drugs", (-22,17,45), 'Medium', 'Growth'),
 ('VRTX', "Vertex: steady growth (+12%), 5% off its high after +2.8% Wednesday; about 27x earnings.",
  "Pain-drug launch; kidney data", "Valuation", (-14,8,22), 'Medium', 'Steady growth'),
 ('MRK', "Merck: about 16x forward earnings, 8% off its high; +2.5% Wednesday. Summit's drug beating Keytruda + chemo is a long-term threat.",
  "Keytruda subcutaneous rollout", "Keytruda patent cliff (2028); Summit/Akeso rival", (-14,6,18), 'Medium', 'Value'),
]
P[('long','hc','SGX')] = [
 ('Q0F.SI', "IHH runs hospitals across Asia; analysts see 30% upside at about 27x earnings.", "Q4 results (Feb)", "Currency swings", (-12,11,24), 'Medium', 'Regional leader'),
 ('C2PU.SI', "Parkway Life REIT: steady hospital and nursing-home rents, 8% off its high.", "Dividend", "US 10-yr yield above 5%; REITs sold off Wednesday", (-9,6,15), 'High', 'Income'),
 ('H02.SI', "Haw Par (Tiger Balm) trades near 10x earnings with a large cash and investment pile; 31% off its high. +0.6% Wednesday.", "Results (Feb)", "Revenue down 8%", (-12,7,17), 'Medium', 'Value'),
 ('AP4.SI', "Riverstone: Q3 revenue at a 3-year high; about 14.5x earnings with 20% analyst upside. Fell 3.2% Wednesday after a strong run; new CEO since Dec 1.", "New CEO's plans", "Glove price competition", (-15,8,22), 'Medium', 'Value'),
 ('BSL.SI', "Raffles Medical: Singapore hospital group, 23% off its high, steady.", "Results (Feb)", "Shrinking revenue (-7%)", (-10,7,17), 'Medium', 'Recovery'),
]
P[('swing','hc','US')] = [
 ('AMGN', "Amgen +3-4% Wednesday to a record on a Wells Fargo upgrade to overweight (RSI 58).", "Upgrade follow-through; obesity-drug data", "Already above the average analyst target", (-7,3,9), 'Medium', 'Upgrade momentum'),
 ('LLY', "Defensive leader, 2% off its high; health led the market Wednesday.", "Orforglipron news", "Rotation back into tech", (-8,3,10), 'High', 'Defensive'),
 ('VKTX', "Up 14% in five days and 25% in a month (RSI 66); obesity-pill data are the driver.", "Data and deal talk", "Gives back the run", (-20,5,22), 'Speculative', 'Momentum'),
 ('INSM', "Sanofi agreed to pay $175 cash; the stock is ~$171, a 2.4% gap. Close expected H1 2027.", "Deal approvals; rival bid", "Deal breaks (falls back toward ~$120)", (-30,1.5,5), 'Medium', 'Merger arbitrage'),
 ('MDGL', "Madrigal +2.5% Wednesday (RSI 51); 58% analyst upside.", "Script data; deal talk", "Biotech risk-off", (-12,5,17), 'Medium', 'Trend'),
]
P[('intraday','hc','US')] = [
 ('ARGX', "+16% Wednesday on the EMPASSION Phase 3 win.", "Target upgrades; follow-through", "Profit-taking after a record gap", (-5,0.3,5), 'Speculative', 'Post-news momentum'),
 ('AMGN', "Rose 3-4% to a record on the Wells Fargo upgrade.", "Follow-through", "Small range", (-2.5,0.2,2.5), 'Medium', 'Upgrade momentum'),
 ('MRNA', "+5.7% Wednesday, +11% in five days.", "Momentum", "Profit-taking", (-5,0.2,5), 'Speculative', 'Momentum'),
 ('NTLA', "+3.4% Wednesday; gene-editing names firm.", "Momentum", "Volatile", (-5,0.2,5), 'Speculative', 'Momentum'),
 ('INSM', "Trades ~2.4% under the $175 cash offer.", "Spread narrows", "Deal risk", (-1,0.1,1), 'High', 'Merger arbitrage'),
]
P[('swing','hc','SGX')] = [
 ('H02.SI', "Haw Par +0.6% Wednesday (RSI 47); cash-rich.", "Support", "Low growth", (-5,2,6), 'Medium', 'Value'),
 ('Q0F.SI', "IHH flat (RSI 45).", "Results", "Ringgit swings", (-6,3,9), 'Medium', 'Pullback'),
 ('C2PU.SI', "Parkway Life REIT eased 0.5% as REITs fell; the lowest-volatility name in the group.", "Dividend", "Rates", (-4,1.5,5), 'High', 'Range'),
 ('AP4.SI', "Riverstone -3.2% Wednesday after a strong month (RSI 58).", "New CEO's plans", "Glove prices", (-8,3,10), 'Medium', 'Pullback'),
 ('BSL.SI', "Raffles Medical -0.6% (RSI 41).", "Support", "Low volume", (-5,2,6), 'Medium', 'Range'),
]
P[('intraday','hc','SGX')] = [
 ('H02.SI', "Rose 0.6%.", "Next session", "Small range", (-1.5,0.2,1.5), 'Medium', 'Momentum'),
 ('AP4.SI', "Fell 3.2%.", "Next session: bounce", "More selling", (-2.5,0.2,2.5), 'Medium', 'Bounce watch'),
 ('C2PU.SI', "Eased 0.5%.", "Next session", "REIT weakness", (-1,0.1,1), 'Medium', 'Range'),
 ('Q0F.SI', "Flat.", "Next session", "Small range", (-2,0.1,2), 'Medium', 'Range'),
 ('BSL.SI', "Eased 0.6%.", "Next session", "Small range", (-1.5,0.1,1.5), 'Medium', 'Range'),
]

# ---------- Finance ----------
P[('long','fin','US')] = [
 ('JPM', "Best-run US bank, 11% off its high at about 12.7x forward earnings. Strong data and higher rates support interest income.", "Q4 results Jan 14", "Credit cycle; market swings", (-15,8,22), 'High', 'Core holding'),
 ('V', "Visa: steady growth (+13%), 1% off its high; +1.6% Wednesday. Little AI exposure.", "Holiday spending", "Card-fee regulation", (-12,6,18), 'High', 'Defensive growth'),
 ('GS', "About 11x forward earnings, 26% off its high; led Anthropic's record IPO.",
  "Deal fees; Q4 results Jan 19", "Volatility hits deals and trading", (-20,10,28), 'Medium', 'Cyclical value'),
 ('NU', "Nubank: revenue +34% at about 12x forward earnings, 33% off its high; -2% Wednesday after a strong week.", "Q4 results (Feb)", "Brazil credit; strong dollar", (-30,14,45), 'Medium', 'Growth at a discount'),
 ('SE', "Sea: revenue +43%; $1B buyback. About 15x forward earnings, 52% off its high.",
  "Q4 results (Mar)", "Credit costs at Monee; competition", (-30,16,50), 'Medium', 'Oversold growth'),
]
P[('long','fin','SGX')] = [
 ('D05.SI', "DBS at S$66.55, 15% off its high (RSI 22); 81-cent quarterly dividend.",
  "Q4 results (Feb)", "Margins if rates fall; stronger SGD", (-10,8,16), 'High', 'Income leader'),
 ('O39.SI', "OCBC was the only local bank to beat in Q3 and raised loan-growth guidance; RSI 19.",
  "Q4 results (Feb)", "Margin squeeze", (-10,7,15), 'Medium', 'Income'),
 ('U11.SI', "UOB: missed Q3 and cut margin guidance; 20% off its high (RSI 30).", "Fee recovery", "More credit provisions", (-12,7,17), 'Medium', 'Oversold income'),
 ('S68.SI', "SGX gains from volatile, busy markets; 19.5% off its high. From Jan 2027 its RegCo takes over IPO prospectus reviews.", "Monthly volume data", "Already priced (25x earnings)", (-12,8,18), 'Medium', 'Volatility winner'),
 ('AIY.SI', "iFAST: fintech platform, revenue +23%, 33% off its high with 55% analyst upside.", "HK pension business", "Market-driven volumes", (-18,14,36), 'Medium', 'Growth'),
]
P[('swing','fin','US')] = [
 ('MA', "Mastercard at its high (RSI 55); +1.6% Wednesday.", "Holiday spending data", "Rotation into tech", (-6,2.5,7), 'High', 'Steady'),
 ('AFRM', "Affirm +2.2% Wednesday, +13% in five days; buy-now-pay-later holiday season.", "Holiday spending data", "Credit worries; 4% daily swings", (-12,5,15), 'Medium', 'Momentum'),
 ('HOOD', "Robinhood +1.9% Wednesday after Tuesday's jump on weekend trading from January; 45% off its high.", "Monthly metrics; weekend-trading launch", "Crypto weakness (bitcoin ~$60K)", (-15,6,20), 'Speculative', 'News-driven rebound'),
 ('GS', "Goldman RSI 34; deal pipeline building for 2027.", "Deal news", "Market swings", (-9,4,11), 'Medium', 'Oversold quality'),
 ('SCHW', "Schwab up 5% in a month (RSI 52); about 12x forward earnings.", "Monthly client metrics", "Market swings", (-8,3,10), 'Medium', 'Relative strength'),
]
P[('swing','fin','SGX')] = [
 ('D05.SI', "DBS RSI 22.", "Dividend support", "Margin worries", (-4,3,7), 'High', 'Oversold income'),
 ('U11.SI', "UOB RSI 30.", "Rebound", "Further downgrades", (-5,3,8), 'Medium', 'Oversold rebound'),
 ('O39.SI', "OCBC RSI 19.", "Post-results recovery", "Margin squeeze", (-4,2.5,6), 'Medium', 'Oversold'),
 ('S68.SI', "SGX flat Wednesday (RSI 47); busy markets lift volumes.", "Volume data", "Valuation", (-5,3,8), 'Medium', 'Volatility winner'),
 ('G07.SI', "Great Eastern +4% in five days (RSI 47); about 7x earnings.", "Support", "Thin trading", (-5,2,6), 'Medium', 'Value'),
]
P[('intraday','fin','US')] = [
 ('KLAR', "Klarna +3.9% Wednesday, +10% in five days.", "Holiday momentum", "Gap fades", (-5,0.2,5), 'Speculative', 'Momentum'),
 ('AFRM', "+2.2% Wednesday.", "Holiday-spending momentum", "Profit-taking", (-4,0.2,4), 'Speculative', 'Momentum'),
 ('AXP', "+2.1% Wednesday.", "Spending data", "Small range", (-2,0.2,2), 'Medium', 'Momentum'),
 ('XYZ', "Block +2.1% Wednesday, +9.5% in five days.", "Momentum", "Volatile", (-4,0.2,4), 'Medium', 'Momentum'),
 ('HOOD', "+1.9% Wednesday after Tuesday's jump.", "Follow-through", "Crypto weakness", (-5,0.2,5), 'Speculative', 'News momentum'),
]
P[('intraday','fin','SGX')] = [
 ('D05.SI', "Flat (RSI 22).", "Next session: bounce", "Trend down", (-1.3,0.2,1.5), 'High', 'Bounce watch'),
 ('U11.SI', "Flat.", "Next session", "Small range", (-1.3,0.2,1.5), 'Medium', 'Range'),
 ('O39.SI', "Eased 0.2% (RSI 19).", "Next session: bounce", "Small range", (-1.3,0.2,1.5), 'Medium', 'Bounce watch'),
 ('S68.SI', "Flat.", "Next session", "Small range", (-1.5,0.2,1.5), 'Medium', 'Range'),
 ('G07.SI', "Great Eastern flat.", "Next session", "Small range", (-1.5,0.1,1.5), 'Medium', 'Range'),
]

# IPO tab (6-month view), all markets
P[('ipo','all','US')] = [
 ('SPCX', "SpaceX (IPO $135) is about $138, +10% in five days but 35% under its high. Reports linked it to a major data-centre project with Bloom Energy.",
  "Merger news; Starship progress; lock-up expiries", "Valuation; heavy capex; Musk headlines", (-35,12,45), 'Medium', 'Mega-cap IPO'),
 ('CHYM', "Chime (IPO $27) trades about 29% above its IPO price, at its high (RSI 59).",
  "Member growth", "Fintech credit cycle", (-18,8,25), 'Medium', 'Post-IPO uptrend'),
 ('LYCA', "Lycia Therapeutics (IPO $18) is at a new high near $35, +28% in a month; 55% analyst upside.",
  "Pipeline updates", "Biotech swings; extended", (-35,10,40), 'Speculative', 'Post-IPO momentum'),
 ('CTY', "City Therapeutics (IPO $18) near $25.6, +22% in five days, eased 3% Wednesday (RSI 72); 46% analyst upside.",
  "Pipeline updates", "Biotech swings (8% daily); overbought", (-35,9,42), 'Speculative', 'Post-IPO momentum'),
 ('ASBH', "American Savings Bank (IPO $16) is up 21% since listing with low swings for a new stock.",
  "Q4 results", "Bank-sector selling", (-12,5,15), 'Medium', 'Steady post-IPO'),
]

# ---------- Power & grid (data-center power) ----------
P[('long','pwr','US')] = [
 ('GEV', "GE Vernova: gas turbines and grid gear sold out for years, revenue +27%. 31% off its high with 42% analyst upside; +12% in five days.", "Q4 results Jan 27", "Data-centre policy; valuation (31x)", (-25,14,40), 'High', 'Quality at a discount'),
 ('PWR', "Quanta builds the grid: revenue +57%; +4.3% Wednesday and +15.5% in five days, 13% off its high.", "Utility capex plans", "Data-centre policy; RSI 63", (-25,11,32), 'Medium', 'Grid builder'),
 ('CEG', "Constellation beat Q3 and raised 2026 guidance; +3% Wednesday but still 31% off its high at about 19.5x forward earnings.", "New long-term power deals", "Data-centre politics; PJM rules", (-22,13,32), 'High', 'Beat and raise'),
 ('ETN', "Eaton: electrical gear for data centres and utilities, 23% off its high at about 21x forward earnings.", "Q4 results Feb 2", "Data-centre orders slowing", (-20,12,32), 'Medium', 'Quality at a discount'),
 ('VRT', "Vertiv: data-centre cooling and power, revenue +61% at about 20x forward earnings, 47% off its high; +15% in five days.", "Order backlog updates", "Most exposed to a data-centre slowdown", (-35,16,50), 'Medium', 'Oversold growth'),
]
P[('long','pwr','SGX')] = [
 ('U96.SI', "Sembcorp: power and renewables at about 9x earnings, 23.5% off its high; -1.3% Wednesday.", "New contracts", "Power prices", (-12,8,18), 'Medium', 'Value'),
 ('BN4.SI', "Keppel: power, data centres and asset management, about 14.5x earnings with 40% analyst upside; RSI 16.", "M1 deal terms; asset sales", "Execution; SG data-centre chip rule", (-14,11,25), 'Medium', 'Value'),
 ('DCRU.SI', "Digital Core REIT: US data-centre REIT, about 9x earnings with 67% analyst upside; -1.2% as REITs fell.", "Leasing news", "Tenant concentration; US 10-yr above 5%", (-16,10,26), 'Medium', 'Deep value'),
 ('AJBU.SI', "Keppel DC REIT: data-centre rents, 16% off its high (RSI 19); flat Wednesday.", "Dividend", "Rates", (-10,7,17), 'Medium', 'Income'),
 ('544.SI', "CSE Global: electrification and data-centre work, about 10x earnings, 55% off its high; -2.4% Wednesday.", "New orders", "Small and volatile", (-30,13,45), 'Speculative', 'Recovery'),
]
P[('swing','pwr','US')] = [
 ('PWR', "Quanta +4.3% Wednesday (RSI 63), +15.5% in five days.", "Utility capex", "Data-centre policy", (-10,4,13), 'Medium', 'Trend'),
 ('CEG', "Constellation +3% Wednesday (RSI 44); lagged the five-day bounce.", "Power deals", "Data-centre politics", (-10,5,14), 'Medium', 'Catch-up'),
 ('TLN', "Talen +2.2% Wednesday (RSI 53), up 29% in three months; about 12x forward earnings.", "Capacity deals", "Data-centre politics", (-13,5,16), 'Medium', 'Relative strength'),
 ('GEV', "GE Vernova +12% in five days (RSI 50).", "Order news", "AI capex fears", (-14,5,18), 'Medium', 'Rebound'),
 ('VST', "Vistra +2.5% Wednesday, +11% in five days; about 14x forward earnings with 47% analyst upside.", "Power deals", "Power prices", (-12,5,16), 'Medium', 'Rebound'),
]
P[('swing','pwr','SGX')] = [
 ('BN4.SI', "Keppel RSI 16.", "Deal details; asset sales", "Execution", (-7,3,10), 'Medium', 'Oversold rebound'),
 ('544.SI', "CSE Global -2.4% Wednesday, +9% in five days.", "New orders", "Volatile", (-15,4,16), 'Speculative', 'Base building'),
 ('U96.SI', "Sembcorp RSI 26.", "Contracts", "Power prices", (-5,2.5,7), 'Medium', 'Oversold'),
 ('AJBU.SI', "Keppel DC REIT RSI 19.", "Oversold bounce", "Rates", (-5,1.5,6), 'Medium', 'Oversold'),
 ('DCRU.SI', "Digital Core REIT -1.2% (RSI 30).", "Support", "US data-centre worries", (-8,2,8), 'Medium', 'Range'),
]
P[('intraday','pwr','US')] = [
 ('PWR', "+4.3% Wednesday.", "Follow-through", "Profit-taking", (-3.5,0.2,3.5), 'Medium', 'Momentum'),
 ('CEG', "+3% Wednesday.", "Follow-through", "AI power selling", (-3.5,0.2,3.5), 'Medium', 'Momentum'),
 ('VST', "+2.5% Wednesday.", "Follow-through", "Power prices", (-4,0.2,4), 'Medium', 'Momentum'),
 ('NEE', "NextEra +2.2% Wednesday (RSI 59).", "Defensive bid", "Yields above 5%", (-2,0.1,2), 'Medium', 'Momentum'),
 ('BE', "Bloom +43% in five days; eased 1.6% Wednesday.", "Momentum returns", "10% daily swings", (-7,0.2,7), 'Speculative', 'Volatile momentum'),
]
P[('intraday','pwr','SGX')] = [
 ('544.SI', "Fell 2.4%.", "Next session: bounce", "Volatile", (-5,0.2,5), 'Speculative', 'Bounce watch'),
 ('BN4.SI', "Flat (RSI 16).", "Next session: bounce", "Trend down", (-2,0.3,2.5), 'Medium', 'Bounce watch'),
 ('U96.SI', "Fell 1.3%.", "Next session", "Small range", (-1.5,0.2,1.8), 'Medium', 'Range'),
 ('AJBU.SI', "Flat (RSI 19).", "Next session", "Rates", (-1.2,0.2,1.2), 'Medium', 'Bounce watch'),
 ('DCRU.SI', "Fell 1.2%.", "Next session", "REIT selling", (-2,0.1,2), 'Medium', 'Range'),
]

# ---------- Defence & industrials ----------
P[('long','def','US')] = [
 ('GE', "GE Aerospace: jet-engine services boom, revenue +16%, 11% off its high; up 7% in a month.", "Q4 results Jan 21", "Valuation (36x)", (-15,10,26), 'High', 'Quality'),
 ('RTX', "RTX: missiles and engines, revenue +11%, steady; 12% analyst upside. Gulf attacks keep air-defence demand high.", "Q4 results Jan 26", "Engine issues", (-12,9,23), 'High', 'Core defence'),
 ('HWM', "Howmet: jet-engine parts, revenue +29%, 22% off its high with 29% analyst upside; +1.9% Wednesday.", "Aerospace build rates", "Valuation (34x)", (-20,13,32), 'Medium', 'Growth at a discount'),
 ('LHX', "L3Harris: space and missile sensors, 29% off its high, 24% analyst upside.", "Golden Dome contracts", "Budget fights", (-15,12,30), 'Medium', 'Value'),
 ('NOC', "Northrop: B-21 and missile defence, about 19x earnings, 26% off its high; +1.9% Wednesday (RSI 59).", "Golden Dome contracts", "Budget fights", (-15,10,27), 'Medium', 'Value'),
]
P[('long','def','SGX')] = [
 ('S63.SI', "ST Engineering: record S$37.7B order book and nine-month revenue +10%; 23% off its high with 30% analyst upside. +0.9% Wednesday.", "Contract wins; FY results (Feb)", "Valuation (23x)", (-12,12,26), 'High', 'Quality on a dip'),
 ('BS6.SI', "Yangzijiang Shipbuilding: about 7x earnings, revenue +36%; 19% off its high.", "New ship orders", "US port fees on Chinese ships; new tariffs", (-18,13,32), 'Medium', 'Value'),
 ('S59.SI', "SIA Engineering: aircraft maintenance, 27% off its high, 36% analyst upside.", "Air travel", "Revenue falling (-11%); SIA shares fell Wednesday", (-10,10,24), 'Medium', 'Recovery'),
 ('C52.SI', "ComfortDelGro: steady transport earnings at about 13x; -2.5% Wednesday (RSI 21).", "Overseas contracts", "Slow growth", (-8,7,15), 'Medium', 'Steady'),
 ('H22.SI', "Hong Leong Asia: engines and building materials at about 7.4x earnings, 53% off its high; -2.2% Wednesday.", "Results (Feb)", "China demand; no floor yet", (-28,14,50), 'Speculative', 'Deep value'),
]
P[('swing','def','US')] = [
 ('NOC', "Northrop +1.9% Wednesday (RSI 59); missile defence in focus after Gulf attacks.", "Golden Dome news", "Rotation back to tech", (-6,3,9), 'Medium', 'Relative strength'),
 ('GD', "General Dynamics 6% off its high (RSI 55), +6% in five days; subs and Gulfstream jets.", "Defence budget; jet deliveries", "Budget fights", (-6,3,9), 'Medium', 'Trend'),
 ('HWM', "Howmet +1.9% Wednesday, up 8% in a month (RSI 54).", "Aerospace data", "Valuation", (-8,4,11), 'Medium', 'Trend'),
 ('LMT', "Lockheed RSI 49 after a pause; Gulf missile threats keep demand high.", "Defensive rotation; Gulf tension", "F-35 issues", (-6,3,9), 'Medium', 'Rotation'),
 ('CAT', "Caterpillar +10% in five days; power-generation gear for data centres.", "Data-centre power orders", "44% off its high; cyclical", (-12,5,15), 'Medium', 'Rebound'),
]
P[('swing','def','SGX')] = [
 ('S63.SI', "ST Engineering +0.9% Wednesday (RSI 27).", "Contract wins", "Holder selling", (-6,4,10), 'Medium', 'Oversold rebound'),
 ('BS6.SI', "Yangzijiang -0.7% (RSI 32).", "Orders", "Trade fees", (-8,4,12), 'Medium', 'Support'),
 ('S59.SI', "SIA Engineering -1.1% (RSI 35).", "Air travel", "Slow growth", (-6,2,7), 'Medium', 'Oversold'),
 ('C52.SI', "ComfortDelGro RSI 21 after -2.5%.", "Support", "Slow growth", (-4,1.5,5), 'Medium', 'Oversold'),
 ('H22.SI', "Hong Leong Asia -2.2% (RSI 22).", "Bounce", "China demand", (-12,3,14), 'Speculative', 'Base building'),
]
P[('intraday','def','US')] = [
 ('AVAV', "AeroVironment results Dec 8 (per Yahoo); +14% in five days, RSI 31.", "Into-results bid", "Volatile", (-5,0.2,5), 'Speculative', 'Into results'),
 ('NOC', "+1.9% Wednesday.", "Defence bid", "Small range", (-2,0.2,2), 'Medium', 'Momentum'),
 ('HWM', "+1.9% Wednesday.", "Follow-through", "Small range", (-2.5,0.2,2.5), 'Medium', 'Momentum'),
 ('RTX', "+1.3% Wednesday.", "Gulf air-defence demand", "Small range", (-2,0.2,2), 'Medium', 'Momentum'),
 ('GD', "+1.3% Wednesday.", "Follow-through", "Small range", (-2,0.2,2), 'Medium', 'Momentum'),
]
P[('intraday','def','SGX')] = [
 ('S63.SI', "Rose 0.9% (RSI 27).", "Next session", "Trend down", (-2.5,0.3,3), 'Medium', 'Bounce'),
 ('BS6.SI', "Eased 0.7%.", "Next session", "Tariff headlines", (-2.5,0.2,2.5), 'Medium', 'Range'),
 ('S59.SI', "Fell 1.1%.", "Next session", "Small range", (-1.5,0.2,1.5), 'Medium', 'Range'),
 ('C52.SI', "Fell 2.5% (RSI 21).", "Next session: bounce", "More selling", (-1.5,0.2,1.5), 'Medium', 'Bounce watch'),
 ('H22.SI', "Fell 2.2%.", "Next session", "Thin trading", (-3,0.2,3), 'Speculative', 'Range'),
]

# ---------- Energy (oil and gas) ----------
P[('long','nrg','US')] = [
 ('CVX', "Chevron: revenue +35%, about 13x earnings, 8% off its high. Oil held gains Wednesday (WTI ~$87, Brent ~$95) on Hormuz tanker attacks.", "Hess integration; buybacks", "Oil falls back if Gulf exports hold up", (-16,8,24), 'High', 'Core energy'),
 ('XOM', "Exxon: steady cash flow, about 13x earnings, 12.5% analyst upside.", "Buybacks; higher oil", "Oil price drop", (-15,7,21), 'High', 'Core energy'),
 ('LNG', "Cheniere: US gas exports on long contracts; less tied to oil. At its high (RSI 72) after +2.4% Wednesday; Gulf disruption helps US LNG.", "New export capacity", "Gas price swings; overbought", (-15,6,20), 'Medium', 'Steady'),
 ('FANG', "Diamondback: low-cost Permian producer at about 9x earnings, 26% analyst upside.", "Buybacks; higher oil", "Oil price drop", (-22,12,32), 'Medium', 'Value'),
 ('EOG', "EOG: about 9x earnings, revenue +43%, 6% off its high; +1.6% Wednesday.", "Buybacks", "Oil price drop", (-16,7,22), 'Medium', 'Value'),
]
P[('long','nrg','SGX')] = [
 ('BN4.SI', "Keppel: energy infrastructure, data centres and asset management at about 14.5x earnings; RSI 16.", "Asset sales; M1 deal terms", "Execution", (-13,10,22), 'Medium', 'Value'),
 ('5E2.SI', "Seatrium bounced 1.7% Wednesday to S$1.23 from RSI near zero; still -10% in five days. About 8.6x earnings and 87% analyst upside, but no floor yet.", "New orders; higher oil", "Order book shrinking; contract delays", (-22,8,30), 'Speculative', 'Recovery, falling knife'),
 ('RE4.SI', "Geo Energy jumped 11% Wednesday to S$0.495, among the day's top SGX gainers; about 8x earnings, 68% analyst upside.", "Q3 update; firm energy prices", "Indonesian policy risk; volatile", (-35,8,40), 'Speculative', 'Rebound'),
 ('5LY.SI', "Marco Polo Marine -1% Wednesday after a profit-warning sell-off; about 8.5x earnings.", "FY results", "Profit falling; thin trading", (-30,5,30), 'Speculative', 'Broken growth'),
 ('5WH.SI', "Rex International +2.2% but in a long downtrend (-76% from its high); no setup.", "None", "Further losses", (-30,-5,20), 'Speculative', 'Avoid'),
]
P[('swing','nrg','US')] = [
 ('DVN', "Devon +1.65% Wednesday (RSI 51); about 9x earnings, 32% analyst upside; more oil-price leverage than the majors.", "Oil holds above $85", "Oil price drop", (-10,5,14), 'Medium', 'Oil leverage'),
 ('FANG', "Diamondback RSI 61, +7% in five days.", "Higher oil; buybacks", "Oil price drop", (-10,4,12), 'Medium', 'Value'),
 ('EOG', "EOG +1.6% Wednesday (RSI 53).", "Higher oil", "Oil price drop", (-8,3,10), 'Medium', 'Steady'),
 ('OXY', "Occidental: oil-heavy at about 10.7x earnings, 15% off its high.", "Higher oil", "Debt; oil price drop", (-10,4,13), 'Medium', 'Oil leverage'),
 ('COP', "ConocoPhillips RSI 57, 8% off its high.", "Higher oil", "Oil price drop", (-8,3,10), 'Medium', 'Steady'),
]
P[('intraday','nrg','US')] = [
 ('LNG', "+2.4% Wednesday to its high (RSI 72).", "Gulf disruption", "Overbought", (-2.5,0.1,2.5), 'Medium', 'Momentum'),
 ('DVN', "+1.65% Wednesday; WTI near $87.", "Follow-through", "Oil reverses", (-3,0.2,3), 'Medium', 'Oil momentum'),
 ('EOG', "+1.6% Wednesday.", "Follow-through", "Oil reverses", (-2.5,0.2,2.5), 'Medium', 'Oil momentum'),
 ('CVX', "+1.4% Wednesday.", "Higher oil", "Small range", (-2,0.2,2), 'Medium', 'Momentum'),
 ('OXY', "+1% Wednesday.", "Higher oil", "Oil reverses", (-3,0.2,3), 'Medium', 'Oil momentum'),
]
P[('swing','nrg','SGX')] = [
 ('RE4.SI', "Geo Energy +11% Wednesday; coal and oil prices firm.", "Follow-through", "Gives back the jump", (-20,3,20), 'Speculative', 'Breakout attempt'),
 ('5E2.SI', "Seatrium bounced 1.7% from RSI near zero.", "Oversold bounce; orders", "More selling", (-12,4,14), 'Speculative', 'Oversold bounce'),
 ('BN4.SI', "Keppel RSI 16.", "Deal details", "Execution", (-7,3,10), 'Medium', 'Oversold rebound'),
 ('5LY.SI', "Marco Polo Marine -1% Wednesday, +12.5% in five days.", "Results detail", "More selling", (-15,2,15), 'Speculative', 'Post-warning'),
 ('5WH.SI', "Rex International: no setup.", "None", "Further losses", (-12,-2,8), 'Speculative', 'Avoid'),
]
P[('intraday','nrg','SGX')] = [
 ('RE4.SI', "Rose 11%.", "Next session: follow-through", "Fades after a big day", (-7,0.3,7), 'Speculative', 'Momentum'),
 ('5E2.SI', "Rose 1.7% from RSI near zero.", "Next session: bounce extends", "More selling", (-4,0.3,4), 'Speculative', 'Bounce'),
 ('BN4.SI', "Flat (RSI 16).", "Next session", "Trend down", (-2,0.3,2.5), 'Medium', 'Bounce watch'),
 ('5LY.SI', "Fell 1%.", "Next session", "Thin trading", (-5,0,5), 'Speculative', 'Post-warning'),
 ('5WH.SI', "Penny stock in a downtrend; avoid.", "None", "Further losses", (-5,-1,4), 'Speculative', 'Avoid'),
]

IPO_LIST = [
 # sym, name, ipo_date, ipo_price, sector, status
 ('ANT','Anthropic (Nasdaq: ANT; priced $83, record ~$81B raised; back above $100 after Amodei said next-model pretraining is delayed at least six weeks for safety; 303M more insider shares unlock Dec 15)','2026-11-19',83.00,'ai','Listed'),
 ('ABGC','American Barrick Gold (Barrick gold carve-out; ~$6B est.; eligible to launch; no US IPOs were scheduled for the week of Nov 30 per Renaissance)','2026-12-01',None,'nrg','Filed'),
 ('CORE','Core Specialty (specialty P&C insurer; eligible to launch, not yet scheduled)','2026-12-01',None,'fin','Filed'),
 ('TFP','TFP Group (possible late-2026 listing per Renaissance; no terms yet)','2026-12-15',None,'fin','Expected'),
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
 ('SPCX','SpaceX','2026-06-12',135.00,'ai','Listed'),
 ('KLAR','Klarna','2025-09-10',40.00,'fin','Listed'),
 ('FIG','Figma','2025-07-31',33.00,'ai','Listed'),
 ('CHYM','Chime','2025-06-12',27.00,'fin','Listed'),
 ('CRCL','Circle','2025-06-05',31.00,'fin','Listed'),
 ('CRWV','CoreWeave','2025-03-28',40.00,'ai','Listed'),
]

SERENITY = {'NVDA','SPCX','AXTI','LITE','COHR','NBIS','MU','AVGO','AAOI','AEHR','GLW','SNDK','POET','IREN','TSEM','MRVL','AMD','ARM','INTC','TSM','CRDO','CRWV','ORCL','HOOD'}

# Dec 1 and Nov 30 posts come from trackserenity.com (read Dec 1, page updated 13:41 UTC); older ones from earlier tracker reads.
# Dec 3 run: trackserenity.com could not be read and no newer posts turned up in searches, so no new posts were added.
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
 ('2026-12-01','Macro','S&P +0.8% to ~7,405, Nasdaq +1.3% to 24,800, Dow +0.2% to 50,935', "ISM manufacturing 55.4, above forecasts; October job openings ~7.74M, highest since May 2024. A Fed hike on Dec 9 stays priced."),
 ('2026-12-01','Energy','Oil +~5%: WTI $86.41, Brent $94.79', "Iran's Guards said three tankers hit mines leaving the Strait of Hormuz; Saudi Arabia intercepted missiles and drones."),
 ('2026-12-01','AI','Huang questioned ~11 hours by two House committees', "He agreed under oath that some Nvidia chips were diverted to China. Lawmakers said they were unconvinced."),
 ('2026-12-01','AI','Marvell and Credo report', "Marvell revenue $3.16B (+52%), Q4 guide ~$3.9B; Credo revenue $540M (+101%), guide $645-655M."),
 ('2026-12-01','SGX','STI +0.2% to 4,998.69', "AEM +6.1%; DBS, UOB +0.6%; Seatrium -1.6%."),
 ('2026-12-02','Macro','S&P +0.2%, Nasdaq -0.2%, Dow +0.8% (Reuters, late session)', "Chips fell (SMH -2.5%); health led. 10-yr yield above 5% for a second day. ADP: +76,000 private jobs in November."),
 ('2026-12-02','AI','Nvidia -3.2%; Astera Labs -8.3%; Credo -3.4%', "Nvidia fell ahead of Huang's Senate testimony. Marvell closed flat after a ~7% premarket drop on Lumentum-deal worries."),
 ('2026-12-02','Health','argenx +16% to a record', "Empasiprubart matched IVIg on grip strength and beat it on key secondary goals in the Phase 3 EMPASSION trial in multifocal motor neuropathy. Amgen +3.4% on a Wells Fargo upgrade."),
 ('2026-12-02','Energy','WTI +0.7% to $86.99, Brent +0.6% to $95.33', "Hormuz tanker attacks and Houthi attacks on Saudi Arabia; US Strategic Petroleum Reserve at a record low."),
 ('2026-12-02','Finance','Berkshire says Warren Buffett has died at 96', "As reported by AP. Greg Abel already runs the company."),
 ('2026-12-02','SGX','STI about -0.5% to ~4,975 (unofficial)', "REITs led losses (CICT -4.4%); Geo Energy +11%, Seatrium +1.7%; UMS -3.4%."),
 ('2026-12-03','AI','Huang testifies to the Senate Banking Committee', "Public hearing on the Megaspeed affair."),
 ('2026-12-04','Macro','US November jobs report', "Consensus roughly +80,000-90,000."),
 ('2026-12-04','Finance','Rocket Companies joins the S&P 500', "Replaces Bio-Techne before Friday's open."),
 ('2026-12-06','Macro','NYSE and Nasdaq start near-continuous trading', ""),
 ('2026-12-08','Defence','AeroVironment results (date per Yahoo)', ""),
 ('2026-12-09','Macro','Fed rate decision (Dec 8-9)', "A 25bp hike is nearly fully priced. Broadcom reports the same day."),
 ('2026-12-10','AI','Ciena results; TSMC November sales', "Senate Banking has asked BIS head Jeffrey Kessler to testify on export controls the same day."),
 ('2026-12-14','AI','Oracle results (date per Yahoo)', ""),
 ('2026-12-15','IPO','Anthropic lock-up: ~303M more insider shares', "Per the prospectus, as reported."),
 ('2026-12-17','AI','Micron FQ1 results (date per Yahoo)', "Commerce offered a sworn, transcribed Lutnick interview the same day instead of a public hearing."),
]
