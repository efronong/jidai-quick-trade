# Analyst picks for 2026-12-09 SGT (snapshot 2026-12-08 21:38 UTC: US prices = Tue Dec 8 close; SGX = Tue Dec 8 close).
# Fields: sym, thesis, catalyst, risk, (low, base, high) % expected move, conviction, setup
# Horizons: long = 12 months, swing = ~4 weeks, intraday = rest of session (US) / next session (SGX), ipo = 6 months.
# Tue Dec 8 (closes, Fool/Yahoo tickers): S&P +0.48% to 7,257.08; Nasdaq +0.84% to 24,026.10; Dow +0.63% to 50,738.80.
#   Software led (Microsoft +4% on an AI safety framework; CrowdStrike +4.8%; Palantir +3.8%). Chips mixed: NVDA -0.9% to $129.72,
#   Micron -1.9% (Stifel cut its target to $1,000 from $1,500, kept Buy), SanDisk -1.2%, Super Micro -3.3%; Applied +1.4%.
#   SpaceX +5.4% to $135.12, back at its IPO price. Tesla -0.9% after Monday's ~10% drop.
#   Cytokinetics -13.4%: licensed MYQORZO outside the US to Medison ($100M upfront, up to $585M plus royalties) - read as sell-the-news.
#   AeroVironment +5.1% into results; after the close: FQ2 revenue $549.5M (+16%), adj. EPS $0.89, bookings $1.2B, backlog $2.0B (+80%),
#   FY27 guidance raised (revenue $2.175-2.275B). After-hours move not confirmed.
#   10-yr yield ~5.03% (Eurasia); WTI settled $82.29, Brent $90.75 (+~0.9%). Bitcoin ~$47.4K. October trade deficit $120.3B.
# Nvidia's 10-Q is due Wed Dec 9 (five-day extension). Huang is due at a closed-door House intelligence hearing Thu Dec 10 (BigGo).
# Fed decides Wed Dec 9 (US time): a 25bp hike to 4.00-4.25% is the consensus; ~5% odds of 50bp (BigGo). Broadcom reports after the close.
# CPI Thu Dec 10; Ciena reports Dec 10; Oracle Dec 14 (per Yahoo); Micron Dec 17.
# SGX Tue: STI -0.04% to 4,940.43 (Business Times via Longbridge). Seatrium +4.8%, Yangzijiang +3.5%, SGX +2%; UOB -0.8%, DBS -0.5%.
#   First Resources -8.2% (not in our universe). SGX volume ratios in the snapshot still look inflated, so they are not quoted.
P = {}

# ---------- AI & chips ----------
P[('long','ai','US')] = [
 ('TSM', "Makes almost every leading AI chip, whoever designs it, so it gains whoever wins. Revenue +51% at about 14x forward earnings; 30% off its high after -11% in five days.",
  "November sales (~Dec 10); Q4 results Jan 14", "Taiwan geopolitics; AI spending doubts", (-22,15,38), 'High', 'Core holding'),
 ('AVGO', "Custom AI chips plus networking: revenue +86% at about 16x forward earnings, 35% off its high. Reports tonight.",
  "Q4 results Dec 9 (after the close)", "Lumpy custom-chip orders; thinner margins; OpenAI spending doubts", (-26,16,45), 'High', 'Leader at a discount'),
 ('MU', "Memory is still the tightest part of AI servers: revenue +379% at about 3.3x forward earnings. 45% off its high; Stifel cut its target to $1,000 but kept Buy.",
  "FQ1 results Dec 17", "Memory pricing turns in 2027; 8% daily swings", (-45,15,58), 'Medium', 'Cycle leader, more risk'),
 ('ASML', "Only maker of the most advanced chip-printing machines and cannot build them fast enough. Flat over five days while chips fell 9-17%; about 21x forward earnings.",
  "Q4 orders Jan 27", "Machine delays; China export rules", (-22,13,35), 'Medium', 'Quality, held up'),
 ('NVDA', "Cheap at about 8x forward earnings with revenue +103%, but a governance case: 10-Q due Dec 9 with material control weaknesses and a board probe. -17% in five days, 46% off its high.",
  "10-Q filed on time (Dec 9); Huang's House hearing Dec 10", "Restatement, fines or leadership change; Senate hearing Dec 17", (-45,10,50), 'Speculative', 'Cheap, broken trust'),
]
P[('long','ai','SGX')] = [
 ('V03.SI', "Venture: net cash, about 15x earnings, low swings; analysts see about 34% upside.",
  "Analyst upgrades", "Slow revenue growth (+7%)", (-12,11,25), 'High', 'Steady value'),
 ('558.SI', "UMS makes precision parts for chip-equipment makers: revenue +61%, about 17x earnings, 41% off its high; +1.8% Tuesday.",
  "Chip-equipment spending outlook", "Follows US equipment makers", (-32,12,45), 'Medium', 'Equipment supplier'),
 ('5DD.SI', "Micro-Mechanics: revenue +45%, about 20x earnings, 38% off its high.",
  "Q1 FY27 results", "Small and thinly traded", (-24,12,36), 'Medium', 'Growth at a discount'),
 ('AWX.SI', "AEM: revenue doubled in Q3; about 15x earnings, 48% off its high at S$5.81.",
  "Court filings; FY results (Feb)", "Cohu lawsuit; one large customer", (-45,10,55), 'Speculative', 'Legal overhang'),
 ('E28.SI', "Frencken builds modules for chip and medical equipment; about 14x earnings, 53% off its high.",
  "Equipment recovery", "Flat revenue", (-26,10,36), 'Medium', 'Recovery'),
]
P[('swing','ai','US')] = [
 ('AVGO', "Results tonight fall inside the window; -8.7% in five days, RSI 41. A clean beat can reset the AI mood after Nvidia's filing problems.",
  "Q4 results Dec 9", "Results disappoint or guide soft", (-15,6,20), 'Medium', 'Into results'),
 ('ANET', "Arista +13% in a month while chips fell; 11% off its high, RSI 53. Network gear is less tied to Nvidia's problems.",
  "Data-centre network orders", "AI hardware selling", (-12,5,15), 'Medium', 'Relative strength'),
 ('PLTR', "Palantir +3.8% Tuesday as software led; +15% in a month (RSI 69).",
  "Government contracts", "Valuation (about 72x forward)", (-14,4,15), 'Medium', 'Relative strength'),
 ('MU', "-1.9% Tuesday after Stifel's target cut; results Dec 17 fall inside the window. RSI 46.",
  "FQ1 results Dec 17", "Memory selling continues", (-22,6,25), 'Medium', 'Into results'),
 ('CIEN', "Ciena reports Dec 10; optical demand from AI data centres. -2.5% Tuesday, 58% off its high.",
  "Results Dec 10", "Sell-the-news; 6% daily swings", (-18,5,22), 'Speculative', 'Into results'),
]
P[('swing','ai','SGX')] = [
 ('V03.SI', "Venture +0.4% Tuesday (RSI 39); the steadiest name in the group.", "Analyst upgrades", "Low growth", (-6,3,9), 'High', 'Oversold range'),
 ('5DD.SI', "Micro-Mechanics +1.3% (RSI 59).", "Results", "Thin trading", (-10,3,11), 'Medium', 'Support'),
 ('558.SI', "UMS +1.8% Tuesday (RSI 53).", "Equipment read-across", "US chips keep falling", (-16,3,16), 'Medium', 'Rebound'),
 ('E28.SI', "Frencken +0.6% (RSI 46).", "Equipment recovery", "US chip selling", (-13,3,14), 'Speculative', 'Rebound'),
 ('AWX.SI', "AEM +0.5% to S$5.81 (RSI 43).", "Rebound", "Legal headlines; US chip selling", (-20,3,20), 'Speculative', 'Washout rebound'),
]
P[('intraday','ai','US')] = [
 ('PLTR', "+3.8% Tuesday as software led the rebound.", "Software bid continues", "Fed-day selling", (-3,0.2,3), 'Medium', 'Momentum'),
 ('ANET', "+1.1% Tuesday; holding near its highs.", "Network strength", "Chip selling", (-3,0.2,3), 'Medium', 'Relative strength'),
 ('AVGO', "+0.6% Tuesday; reports after Wednesday's close.", "Into-results bid", "Fed-day swings", (-3.5,0.2,3.5), 'Medium', 'Into results'),
 ('NVDA', "-0.9% Tuesday; 10-Q due Wednesday.", "Filing on time brings relief", "Filing slips or new findings", (-6,0.3,6), 'Speculative', 'Event day'),
 ('ORCL', "+2.6% Tuesday from RSI 36; results Dec 14 (per Yahoo).", "Bounce extends", "AI cloud selling", (-4,0.2,4), 'Speculative', 'Bounce watch'),
]
P[('intraday','ai','SGX')] = [
 ('V03.SI', "+0.4% Tuesday; least tied to AI chips.", "Next session", "Small range", (-2,0.1,2), 'Medium', 'Defensive'),
 ('558.SI', "+1.8% Tuesday; US equipment makers mixed overnight (Applied +1.4%, Lam -0.8%).", "Next session", "Fed-day nerves", (-3.5,0.2,3.5), 'Medium', 'Momentum'),
 ('5DD.SI', "+1.3% Tuesday.", "Next session", "Thin trading", (-3,0.1,3), 'Medium', 'Range'),
 ('E28.SI', "+0.6% Tuesday.", "Next session", "Small range", (-3,0.1,3), 'Speculative', 'Range'),
 ('AWX.SI', "+0.5% Tuesday.", "Next session", "Legal headlines", (-4,0.1,4), 'Speculative', 'Range'),
]

# ---------- Health ----------
P[('long','hc','US')] = [
 ('LLY', "Obesity-drug leader: revenue +39%, 1.4% off its high and steady through the tech sell-off. Little analyst upside left, so the base case is modest.",
  "Orforglipron launch; Q4 results (Feb)", "Drug-price policy", (-16,8,25), 'High', 'Defensive growth'),
 ('MDGL', "Madrigal's liver drug Rezdiffra is growing fast (revenue +50%); 28% off its high with 59% analyst upside.",
  "Script data; EU rollout", "Competition from GLP-1 drugs", (-22,16,45), 'Medium', 'Growth'),
 ('VRTX', "Vertex: steady growth (+12%), 4% off its high.",
  "Pain-drug launch; kidney data", "Valuation (27x)", (-14,8,22), 'Medium', 'Steady growth'),
 ('MRK', "Merck: about 16x forward earnings, 8% off its high, 12% analyst upside.",
  "Keytruda subcutaneous rollout", "Keytruda patent cliff (2028)", (-14,6,18), 'Medium', 'Value'),
 ('ARGX', "argenx near a record (+20% in five days) after the EMPASSION Phase 3 win. Revenue +52%; analyst targets have not caught up.",
  "Target upgrades; filings for the new drug", "Very overbought (RSI 84)", (-20,6,25), 'Medium', 'Growth leader'),
]
P[('long','hc','SGX')] = [
 ('Q0F.SI', "IHH runs hospitals across Asia; analysts see 35% upside at about 26x earnings. RSI 12 after a slide.", "Q4 results (Feb)", "Currency swings", (-12,11,24), 'Medium', 'Regional leader'),
 ('C2PU.SI', "Parkway Life REIT: steady hospital and nursing-home rents, 8% off its high.", "Dividend", "US 10-yr yield above 5%; Fed hike", (-9,6,15), 'High', 'Income'),
 ('H02.SI', "Haw Par (Tiger Balm) trades near 10x earnings with a large cash and investment pile; 31% off its high.", "Results (Feb)", "Revenue down 8%", (-12,7,17), 'Medium', 'Value'),
 ('AP4.SI', "Riverstone: Q3 revenue at a 3-year high; about 14x earnings with 22% analyst upside; new CEO since Dec 1.", "New CEO's plans", "Glove price competition", (-15,8,22), 'Medium', 'Value'),
 ('BSL.SI', "Raffles Medical: Singapore hospital group, 24% off its high.", "Results (Feb)", "Shrinking revenue (-7%)", (-10,7,17), 'Medium', 'Recovery'),
]
P[('swing','hc','US')] = [
 ('LLY', "Defensive leader, 1.4% off its high (RSI 51).", "Orforglipron news", "Rotation back into tech", (-8,3,10), 'High', 'Defensive'),
 ('REGN', "Regeneron +2.3% Tuesday to another record (RSI 72); about 15x forward earnings.", "Pipeline news", "Above the average analyst target", (-9,3,10), 'Medium', 'Relative strength'),
 ('INSM', "Sanofi agreed to pay $175 cash; the stock is $170.81, a 2.5% gap. Close expected H1 2027.", "Deal approvals", "Deal breaks (falls back toward ~$120)", (-30,1.5,5), 'Medium', 'Merger arbitrage'),
 ('MDGL', "Madrigal -2.1% Tuesday, +9% in a month (RSI 54); 59% analyst upside.", "Script data; deal talk", "Biotech risk-off", (-12,5,17), 'Medium', 'Trend'),
 ('BIIB', "Biogen +1.8% Tuesday, +17.5% in five days after its skin-lupus Phase 3 win (RSI 71).", "Filing plans; target upgrades", "Already above the average target", (-12,3,12), 'Speculative', 'Post-news momentum'),
]
P[('intraday','hc','US')] = [
 ('REGN', "+2.3% Tuesday to a record.", "Momentum", "Overbought", (-2.5,0.2,2.5), 'Medium', 'Momentum'),
 ('DXCM', "+2.4% Tuesday, still recovering from last week's Medicare-rule drop.", "Bounce continues", "More downgrades", (-4,0.2,4), 'Speculative', 'Bounce'),
 ('BIIB', "+1.8% Tuesday, near its high.", "Momentum", "Profit-taking", (-3,0.2,3), 'Medium', 'Momentum'),
 ('CYTK', "-13.4% Tuesday after licensing MYQORZO abroad to Medison ($100M upfront, up to $585M); no bad data behind the drop.", "Oversold bounce", "More selling", (-6,0.3,6), 'Speculative', 'Bounce watch'),
 ('INSM', "Trades ~2.5% under the $175 cash offer.", "Spread narrows", "Deal risk", (-1,0.1,1), 'High', 'Merger arbitrage'),
]
P[('swing','hc','SGX')] = [
 ('C2PU.SI', "Parkway Life REIT -1.3% Tuesday (RSI 40); the lowest-volatility name in the group.", "Dividend", "Rates", (-4,1.5,5), 'High', 'Range'),
 ('BSL.SI', "Raffles Medical -1.2% Tuesday (RSI 38).", "Support", "Low volume", (-5,2,6), 'Medium', 'Range'),
 ('H02.SI', "Haw Par -0.4% (RSI 56); cash-rich.", "Support", "Low growth", (-5,2,6), 'Medium', 'Value'),
 ('AP4.SI', "Riverstone -1.3% (RSI 52).", "New CEO's plans", "Glove prices", (-8,3,10), 'Medium', 'Pause'),
 ('Q0F.SI', "IHH flat; RSI 12, deeply oversold.", "Results", "Ringgit swings", (-6,3,9), 'Medium', 'Oversold'),
]
P[('intraday','hc','SGX')] = [
 ('Q0F.SI', "Flat at RSI 12.", "Next session: bounce", "More selling", (-2,0.2,2), 'Medium', 'Bounce watch'),
 ('H02.SI', "Fell 0.4%.", "Next session", "Small range", (-1.5,0.1,1.5), 'Medium', 'Range'),
 ('C2PU.SI', "Fell 1.3%.", "Next session", "Fed hike pressures REITs", (-1.2,0,1.2), 'Medium', 'Defensive'),
 ('BSL.SI', "Fell 1.2%.", "Next session", "Small range", (-1.5,0.1,1.5), 'Medium', 'Range'),
 ('AP4.SI', "Fell 1.3%.", "Next session", "Small range", (-2.5,0.1,2.5), 'Medium', 'Range'),
]

# ---------- Finance ----------
P[('long','fin','US')] = [
 ('JPM', "Best-run US bank at about 12x forward earnings, 15% off its high (RSI 31). A Fed hike supports interest income.", "Q4 results Jan 14", "Weak jobs data turns into credit losses", (-15,8,22), 'High', 'Core holding'),
 ('V', "Visa: steady growth (+13%), at its high; +0.9% Tuesday. No crypto or AI exposure.", "Holiday spending", "Card-fee regulation", (-12,6,18), 'High', 'Defensive growth'),
 ('GS', "About 11x forward earnings, 30% off its high; leads the big tech IPOs and deals.",
  "Deal fees; Q4 results Jan 19", "Market swings hit deals and trading", (-22,10,28), 'Medium', 'Cyclical value'),
 ('NU', "Nubank: revenue +34% at about 11x forward earnings, 36% off its high.", "Q4 results (Feb)", "Brazil credit; strong dollar", (-30,14,45), 'Medium', 'Growth at a discount'),
 ('SE', "Sea: revenue +43%; $1B buyback. About 15.5x forward earnings, 49% off its high; +3.9% Tuesday, +5% in five days.",
  "Q4 results (Mar)", "Credit costs at Monee; competition", (-30,16,50), 'Medium', 'Oversold growth'),
]
P[('long','fin','SGX')] = [
 ('D05.SI', "DBS at S$65.45, 17% off its high (RSI 31); 81-cent quarterly dividend.",
  "Q4 results (Feb)", "Margins if rates fall; stronger SGD", (-10,8,16), 'High', 'Income leader'),
 ('O39.SI', "OCBC was the only local bank to beat in Q3 and raised loan-growth guidance; flat Tuesday at RSI 30.",
  "Q4 results (Feb)", "Margin squeeze", (-10,7,15), 'Medium', 'Income'),
 ('U11.SI', "UOB: missed Q3 and cut margin guidance; 21% off its high, -0.8% Tuesday.", "Fee recovery", "More credit provisions", (-12,7,17), 'Medium', 'Oversold income'),
 ('S68.SI', "SGX gains from volatile, busy markets; +1.9% Tuesday, 18% off its high. From Jan 2027 its RegCo reviews IPO prospectuses.", "Monthly volume data", "Already priced (25x earnings)", (-12,8,18), 'Medium', 'Volatility winner'),
 ('AIY.SI', "iFAST: fintech platform, revenue +23%, 34% off its high with 57% analyst upside.", "HK pension business", "Market-driven volumes", (-18,14,36), 'Medium', 'Growth'),
]
P[('swing','fin','US')] = [
 ('MA', "Mastercard at its high (RSI 67).", "Holiday spending data", "Rotation back into tech", (-6,2.5,7), 'High', 'Steady'),
 ('V', "Visa at its high (RSI 66).", "Holiday spending data", "Rotation back into tech", (-6,2.5,7), 'High', 'Steady'),
 ('JPM', "JPMorgan RSI 31 after -7% in a month; -1% Tuesday. Fed hike is priced.", "Oversold bounce; Fed Dec 9", "Weak jobs data", (-7,3,9), 'Medium', 'Oversold quality'),
 ('SCHW', "Schwab +3.3% Tuesday; about 12x forward earnings, 17% off its high. Higher rates lift its cash income.", "Monthly client data", "Market swings", (-8,4,11), 'Medium', 'Rate winner'),
 ('CHYM', "Chime at a record (RSI 68), +15.5% in a month.", "Member growth", "Fintech selling", (-10,4,12), 'Medium', 'Relative strength'),
]
P[('swing','fin','SGX')] = [
 ('D05.SI', "DBS -0.5% Tuesday (RSI 31).", "Dividend support", "Margin worries", (-4,3,7), 'High', 'Oversold income'),
 ('O39.SI', "OCBC flat Tuesday (RSI 30).", "Post-results recovery", "Margin squeeze", (-5,2.5,7), 'Medium', 'Oversold rebound'),
 ('U11.SI', "UOB -0.8% (RSI 32).", "Rebound", "Further downgrades", (-5,3,8), 'Medium', 'Oversold rebound'),
 ('S68.SI', "SGX +1.9% Tuesday (RSI 64); busy markets lift volumes.", "Volume data", "Valuation", (-5,3,8), 'Medium', 'Volatility winner'),
 ('AIY.SI', "iFAST +0.7% (RSI 32).", "Rebound", "Market-driven volumes", (-8,4,12), 'Medium', 'Oversold growth'),
]
P[('intraday','fin','US')] = [
 ('SE', "Sea +3.9% Tuesday.", "Follow-through", "Tech selling", (-3,0.2,3), 'Medium', 'Momentum'),
 ('SCHW', "Schwab +3.3% Tuesday.", "Rate-hike day helps its cash income", "Small range", (-2,0.2,2), 'Medium', 'Momentum'),
 ('IBKR', "Interactive Brokers +2.9% Tuesday.", "Follow-through", "Market swings", (-3,0.2,3), 'Medium', 'Momentum'),
 ('SOFI', "SoFi +3% Tuesday from RSI 38.", "Bounce extends", "Fintech selling", (-4,0.2,4), 'Speculative', 'Bounce watch'),
 ('MA', "+0.4% Tuesday, at a record.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'High', 'Defensive'),
]
P[('intraday','fin','SGX')] = [
 ('S68.SI', "Rose 1.9%.", "Next session", "Profit-taking", (-1.5,0.2,1.5), 'Medium', 'Momentum'),
 ('D05.SI', "Fell 0.5% (RSI 31).", "Next session: bounce", "Fed-day nerves", (-1.5,0.1,1.5), 'High', 'Bounce watch'),
 ('O39.SI', "Flat (RSI 30).", "Next session: bounce", "More selling", (-1.5,0.1,1.5), 'Medium', 'Bounce watch'),
 ('U11.SI', "Fell 0.8%.", "Next session", "Trend down", (-1.5,0.1,1.5), 'Medium', 'Range'),
 ('AIY.SI', "Rose 0.7%.", "Next session", "Volatile", (-2.5,0.1,2.5), 'Medium', 'Range'),
]

# IPO tab (6-month view), all markets
P[('ipo','all','US')] = [
 ('SPCX', "SpaceX +5.4% Tuesday to $135.12, back at its $135 IPO price but 36% under its high, after merger talks with Tesla ended.",
  "Starship progress; orbital data-centre plans; lock-up expiries", "Valuation; heavy capex; chip-plan delays (Terafab)", (-35,10,45), 'Medium', 'Mega-cap IPO'),
 ('CHYM', "Chime (IPO $27) trades about 34% above its IPO price, at a record high.",
  "Member growth", "Fintech credit cycle; weak jobs data", (-18,8,25), 'Medium', 'Post-IPO uptrend'),
 ('ASBH', "American Savings Bank (IPO $16) is up about 20% since listing with low swings for a new stock (RSI 30).",
  "Q4 results", "Bank-sector selling", (-12,5,15), 'Medium', 'Steady post-IPO'),
 ('LYCA', "Lycia Therapeutics (IPO $18) -6.4% Tuesday to $39.86, still +31% in a month; 36% analyst upside.",
  "Pipeline updates", "Extended (RSI 72)", (-35,6,40), 'Speculative', 'Post-IPO momentum'),
 ('ADRX', "ADARx (IPO $17) at $16.42, just under its IPO price, +24% in a month; analysts see about 109% upside.",
  "Pipeline updates", "Early-stage biotech; 5-6% daily swings", (-40,10,50), 'Speculative', 'Below IPO price'),
]

# ---------- Power & grid (data-center power) ----------
P[('long','pwr','US')] = [
 ('GEV', "GE Vernova: gas turbines and grid gear sold out for years, revenue +27%. 37% off its high with 52% analyst upside; +1% Tuesday.", "Q4 results Jan 27", "AI-spending doubts; valuation (28x)", (-27,14,42), 'High', 'Quality at a discount'),
 ('CEG', "Constellation beat Q3 and raised 2026 guidance; 37% off its high at about 18x forward earnings.", "New long-term power deals", "Data-centre politics; PJM rules", (-22,13,32), 'High', 'Beat and raise'),
 ('ETN', "Eaton: electrical gear for data centres and utilities, 28.5% off its high at about 20x forward earnings.", "Q4 results Feb 2", "Data-centre orders slowing", (-20,12,32), 'Medium', 'Quality at a discount'),
 ('PWR', "Quanta builds the grid: revenue +57%; 21% off its high. Grid work is less tied to any one AI customer.", "Utility capex plans", "Valuation (29x)", (-25,10,32), 'Medium', 'Grid builder'),
 ('VRT', "Vertiv: data-centre cooling and power, revenue +61% at about 18x forward earnings, 52.5% off its high; +2.3% Tuesday.", "Order backlog updates", "Most exposed to an AI-spending slowdown", (-38,16,55), 'Medium', 'Oversold growth'),
]
P[('long','pwr','SGX')] = [
 ('U96.SI', "Sembcorp: power and renewables at about 9x earnings, 19.5% off its high; +3.8% in five days.", "New contracts", "Power prices", (-12,8,18), 'Medium', 'Value'),
 ('BN4.SI', "Keppel: power, data centres and asset management, about 14.5x earnings with 40% analyst upside.", "M1 deal terms; asset sales", "Execution", (-14,11,25), 'Medium', 'Value'),
 ('DCRU.SI', "Digital Core REIT: US data-centre REIT, about 9x earnings with 63% analyst upside; +1.2% Tuesday.", "Leasing news", "Tenant concentration; US 10-yr above 5%", (-16,10,26), 'Medium', 'Deep value'),
 ('AJBU.SI', "Keppel DC REIT: data-centre rents, 17% off its high; RSI 18.", "Dividend", "Rates; Fed hike", (-10,7,17), 'Medium', 'Income'),
 ('544.SI', "CSE Global: electrification and data-centre work, about 10x earnings, 53% off its high; +3.1% Tuesday.", "New orders", "Small and volatile", (-30,12,45), 'Speculative', 'Recovery'),
]
P[('swing','pwr','US')] = [
 ('VST', "Vistra +1.4% Tuesday, flat over five days while AI power names fell; about 13x forward earnings with 50% analyst upside.", "Power deals", "Power prices", (-12,5,16), 'Medium', 'Relative strength'),
 ('NEE', "NextEra -1.9% Tuesday (RSI 55); still the steadiest power name.", "Rate-decision relief", "Fed hike lifts yields", (-6,3,8), 'Medium', 'Defensive'),
 ('NRG', "NRG -1.6% Tuesday, +10% in a month (RSI 56); about 10x forward earnings.", "Power deals", "Power prices", (-12,5,15), 'Medium', 'Trend'),
 ('CEG', "Constellation -1.3% Tuesday (RSI 38).", "Power deals", "Data-centre politics", (-11,4,14), 'Medium', 'Oversold'),
 ('TLN', "Talen -0.9% Tuesday, +8% in a month; about 11x forward earnings.", "Capacity deals", "Data-centre politics", (-13,4,16), 'Medium', 'Pullback'),
]
P[('swing','pwr','SGX')] = [
 ('U96.SI', "Sembcorp -0.4% Tuesday (RSI 55).", "Contracts", "Power prices", (-5,2.5,7), 'Medium', 'Support'),
 ('AJBU.SI', "Keppel DC REIT -1.5% (RSI 18).", "Oversold bounce", "Rates", (-5,1.5,6), 'Medium', 'Oversold'),
 ('BN4.SI', "Keppel +0.4% Tuesday (RSI 30).", "Deal details; asset sales", "Execution", (-7,3,10), 'Medium', 'Oversold rebound'),
 ('DCRU.SI', "Digital Core REIT +1.2% (RSI 40).", "Support", "US data-centre worries", (-8,2,8), 'Medium', 'Range'),
 ('544.SI', "CSE Global +3.1% Tuesday (RSI 62).", "New orders", "Volatile", (-15,3,16), 'Speculative', 'Base building'),
]
P[('intraday','pwr','US')] = [
 ('VRT', "Vertiv +2.3% Tuesday.", "Bounce extends", "AI hardware selling", (-4,0.2,4), 'Speculative', 'Bounce'),
 ('VST', "+1.4% Tuesday.", "Holds up", "AI power selling", (-3,0.1,3), 'Medium', 'Relative strength'),
 ('GEV', "+1% Tuesday.", "Bounce extends", "AI power selling", (-3.5,0.2,3.5), 'Medium', 'Bounce'),
 ('OKLO', "Oklo +3.1% Tuesday after -17% in five days.", "Oversold bounce", "5% daily swings", (-6,0.2,6), 'Speculative', 'Bounce watch'),
 ('NEE', "-1.9% Tuesday.", "Defensive bid", "Fed hike lifts yields", (-1.5,0.1,1.5), 'Medium', 'Defensive'),
]
P[('intraday','pwr','SGX')] = [
 ('544.SI', "Rose 3.1%.", "Next session", "Volatile", (-4,0.2,4), 'Speculative', 'Momentum'),
 ('DCRU.SI', "Rose 1.2%.", "Next session", "US data-centre selling", (-2,0.1,2), 'Medium', 'Range'),
 ('U96.SI', "Fell 0.4%.", "Next session", "Small range", (-1.5,0.1,1.5), 'Medium', 'Range'),
 ('BN4.SI', "Rose 0.4%.", "Next session", "Trend down", (-2,0.1,2), 'Medium', 'Range'),
 ('AJBU.SI', "Fell 1.5% (RSI 18).", "Next session: bounce", "Fed hike pressures REITs", (-1.2,0.1,1.2), 'Medium', 'Bounce watch'),
]

# ---------- Defence & industrials ----------
P[('long','def','US')] = [
 ('GE', "GE Aerospace: jet-engine services boom, revenue +16%, 12% off its high.", "Q4 results Jan 21", "Valuation (36x)", (-15,10,26), 'High', 'Quality'),
 ('RTX', "RTX: missiles and engines, revenue +11%, steady; 12% analyst upside. Gulf tanker attacks keep air-defence demand high.", "Q4 results Jan 26", "Engine issues", (-12,9,23), 'High', 'Core defence'),
 ('HWM', "Howmet: jet-engine parts, revenue +29%, 22% off its high with 29% analyst upside.", "Aerospace build rates", "Valuation (34x)", (-20,13,32), 'Medium', 'Growth at a discount'),
 ('LHX', "L3Harris: space and missile sensors, 31% off its high, 26% analyst upside.", "Golden Dome contracts", "Budget fights", (-15,12,30), 'Medium', 'Value'),
 ('NOC', "Northrop: B-21 and missile defence, about 19x earnings, 25% off its high.", "Golden Dome contracts", "Budget fights", (-15,9,27), 'Medium', 'Value'),
]
P[('long','def','SGX')] = [
 ('S63.SI', "ST Engineering: record S$37.7B order book and nine-month revenue +10%; 21.5% off its high with 28% analyst upside.", "Contract wins; FY results (Feb)", "Valuation (23x)", (-12,12,26), 'High', 'Quality on a dip'),
 ('BS6.SI', "Yangzijiang Shipbuilding: about 7.5x earnings, revenue +36%; +3.5% Tuesday as shipbuilders led, 16% off its high.", "New ship orders", "US port fees on Chinese ships; tariffs", (-18,13,32), 'Medium', 'Value'),
 ('S59.SI', "SIA Engineering: aircraft maintenance, 27% off its high, 37% analyst upside.", "Air travel", "Revenue falling (-11%)", (-10,10,24), 'Medium', 'Recovery'),
 ('C52.SI', "ComfortDelGro: steady transport earnings at about 14x.", "Overseas contracts", "Slow growth", (-8,7,15), 'Medium', 'Steady'),
 ('H22.SI', "Hong Leong Asia: engines and building materials at about 7x earnings, 54% off its high.", "Results (Feb)", "China demand; no floor yet", (-28,14,50), 'Speculative', 'Deep value'),
]
P[('swing','def','US')] = [
 ('AVAV', "AeroVironment beat and raised after Tuesday's close: revenue +16% to $549.5M, bookings $1.2B, backlog $2.0B (+80%). The stock is 73% off its high.",
  "Target upgrades after results", "Volatile; after-hours gains fade", (-18,7,25), 'Speculative', 'Post-results'),
 ('GD', "General Dynamics +1.2% Tuesday, 5% off its high (RSI 68); subs and Gulfstream jets.", "Defence budget; jet deliveries", "Budget fights", (-6,3,9), 'Medium', 'Trend'),
 ('NOC', "Northrop +3.4% in five days (RSI 60); missile defence in focus with Gulf attacks.", "Golden Dome news", "Profit-taking", (-6,3,9), 'Medium', 'Relative strength'),
 ('LMT', "Lockheed +4% in five days (RSI 63); Gulf missile threats keep demand high.", "Defensive rotation", "F-35 issues", (-6,3,9), 'Medium', 'Rotation'),
 ('HWM', "Howmet +11% in a month (RSI 62).", "Aerospace data", "Valuation", (-8,4,11), 'Medium', 'Trend'),
]
P[('swing','def','SGX')] = [
 ('BS6.SI', "Yangzijiang +3.5% Tuesday (RSI 57).", "Orders", "Trade fees", (-8,4,12), 'Medium', 'Momentum'),
 ('S63.SI', "ST Engineering +0.9% (RSI 55).", "Contract wins", "Holder selling", (-6,4,10), 'Medium', 'Pullback'),
 ('C52.SI', "ComfortDelGro -0.8% Tuesday (RSI 47).", "Support", "Slow growth", (-4,1.5,5), 'Medium', 'Range'),
 ('S59.SI', "SIA Engineering -0.7% (RSI 30).", "Air travel", "Slow growth", (-6,2,7), 'Medium', 'Oversold'),
 ('H22.SI', "Hong Leong Asia +0.6% (RSI 27).", "Bounce", "China demand", (-12,3,14), 'Speculative', 'Base building'),
]
P[('intraday','def','US')] = [
 ('AVAV', "+5.1% Tuesday into results; beat and raised after the close (after-hours move not confirmed).", "Post-results follow-through", "Gap fades", (-7,1,8), 'Speculative', 'Post-results'),
 ('AXON', "Axon +4.5% Tuesday, +27% in a month (RSI 81).", "Follow-through", "Very overbought", (-3,0.2,3), 'Medium', 'Momentum'),
 ('KTOS', "Kratos +2.7% Tuesday.", "Drone read-across from AeroVironment", "Volatile", (-4,0.3,4), 'Speculative', 'Read-across'),
 ('GD', "+1.2% Tuesday.", "Defence bid", "Small range", (-2,0.1,2), 'Medium', 'Momentum'),
 ('LMT', "+0.75% Tuesday.", "Defence bid", "Small range", (-2,0.1,2), 'Medium', 'Range'),
]
P[('intraday','def','SGX')] = [
 ('BS6.SI', "Rose 3.5% as shipbuilders led.", "Next session", "Profit-taking", (-2.5,0.2,2.5), 'Medium', 'Momentum'),
 ('S63.SI', "Rose 0.9%.", "Next session", "Small range", (-2,0.1,2), 'Medium', 'Range'),
 ('H22.SI', "Rose 0.6%.", "Next session", "Thin trading", (-3,0.1,3), 'Speculative', 'Range'),
 ('C52.SI', "Fell 0.8%.", "Next session", "Small range", (-1.5,0.1,1.5), 'Medium', 'Range'),
 ('S59.SI', "Fell 0.7%.", "Next session", "Small range", (-1.5,0.1,1.5), 'Medium', 'Range'),
]

# ---------- Energy (oil and gas) ----------
P[('long','nrg','US')] = [
 ('CVX', "Chevron: revenue +35%, about 13x earnings, 10% off its high. Gulf tanker attacks keep supply at risk; Brent settled ~$90.75 Tuesday.", "Hess integration; buybacks", "Oil falls if Gulf exports recover", (-16,8,24), 'High', 'Core energy'),
 ('XOM', "Exxon: steady cash flow, about 13x earnings, 13% analyst upside; RSI 40.", "Buybacks; higher oil", "Oil price drop", (-15,8,21), 'High', 'Core energy'),
 ('LNG', "Cheniere: US gas exports on long contracts; joins the S&P 500 before the Dec 21 open. +1.6% Tuesday, 1.4% off its high (RSI 73).", "S&P 500 inclusion; new export capacity", "Gas price swings", (-15,6,20), 'Medium', 'Steady'),
 ('FANG', "Diamondback: low-cost Permian producer at about 8.5x earnings, 31% analyst upside.", "Buybacks; higher oil", "Oil price drop", (-22,12,32), 'Medium', 'Value'),
 ('EOG', "EOG: about 9x earnings, revenue +43%, 10% off its high.", "Buybacks", "Oil price drop", (-16,7,22), 'Medium', 'Value'),
]
P[('long','nrg','SGX')] = [
 ('BN4.SI', "Keppel: energy infrastructure, data centres and asset management at about 14.5x earnings; 40% analyst upside.", "Asset sales; M1 deal terms", "Execution", (-13,10,22), 'Medium', 'Value'),
 ('5E2.SI', "Seatrium +4.8% Tuesday to S$1.32, the top STI gainer, from RSI ~13 last week. About 9x earnings and 71% analyst upside; still -30% in a month.", "New orders; higher oil", "Order book shrinking; contract delays", (-22,9,32), 'Speculative', 'Recovery attempt'),
 ('RE4.SI', "Geo Energy S$0.46; about 7.3x earnings, 81% analyst upside.", "Firm energy prices", "Indonesian policy risk; volatile", (-35,8,40), 'Speculative', 'Rebound'),
 ('5LY.SI', "Marco Polo Marine S$0.099 after a profit warning; about 10x earnings.", "FY results", "Profit falling; thin trading", (-30,5,30), 'Speculative', 'Broken growth'),
 ('5WH.SI', "Rex International in a long downtrend (-77% from its high); no setup.", "None", "Further losses", (-30,-5,20), 'Speculative', 'Avoid'),
]
P[('swing','nrg','US')] = [
 ('DVN', "Devon (RSI 49); about 8.4x earnings, 38% analyst upside; more oil-price leverage than the majors.", "Oil steadies above $80", "Oil price drop", (-10,5,14), 'Medium', 'Oil leverage'),
 ('FANG', "Diamondback +0.5% Tuesday (RSI 56).", "Higher oil; buybacks", "Oil price drop", (-10,4,12), 'Medium', 'Value'),
 ('OXY', "Occidental about 10x earnings, 18% off its high (RSI 39).", "Higher oil", "Debt; oil price drop", (-10,4,13), 'Medium', 'Oil leverage'),
 ('SLB', "SLB +1.6% Tuesday; about 15.6x earnings, 29% analyst upside.", "Service pricing", "Oil price drop", (-10,4,12), 'Medium', 'Services'),
 ('XOM', "Exxon +0.4% Tuesday (RSI 40).", "Defensive bid", "Oil price drop", (-7,3,9), 'Medium', 'Quality'),
]
P[('intraday','nrg','US')] = [
 ('LNG', "+1.6% Tuesday near its high; S&P 500 inclusion ahead.", "Index buying", "Gas price swings", (-2.5,0.2,2.5), 'Medium', 'Index add'),
 ('SLB', "+1.6% Tuesday.", "Oil bid", "Oil fades", (-2.5,0.1,2.5), 'Medium', 'Momentum'),
 ('HAL', "+0.8% Tuesday.", "Oil bid", "Oil fades", (-2.5,0.1,2.5), 'Medium', 'Range'),
 ('XOM', "+0.4% Tuesday.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'High', 'Defensive'),
 ('CVX', "+0.2% Tuesday.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'High', 'Defensive'),
]
P[('swing','nrg','SGX')] = [
 ('5E2.SI', "Seatrium +4.8% Tuesday, +9% in five days (RSI 21).", "Oversold bounce; orders", "More selling", (-12,5,15), 'Speculative', 'Oversold bounce'),
 ('BN4.SI', "Keppel +0.4% (RSI 30).", "Deal details", "Execution", (-7,3,10), 'Medium', 'Oversold rebound'),
 ('RE4.SI', "Geo Energy flat, +3.4% in five days (RSI 64).", "Firm coal prices", "Gives back gains", (-20,3,20), 'Speculative', 'Trend'),
 ('5LY.SI', "Marco Polo Marine -1%.", "Results detail", "More selling", (-15,2,15), 'Speculative', 'Post-warning'),
 ('5WH.SI', "Rex International: penny stock, no setup.", "None", "Further losses", (-12,-2,8), 'Speculative', 'Avoid'),
]
P[('intraday','nrg','SGX')] = [
 ('5E2.SI', "Rose 4.8%, the top STI gainer.", "Next session: follow-through", "Profit-taking", (-4,0.3,4), 'Speculative', 'Bounce'),
 ('BN4.SI', "Rose 0.4%.", "Next session", "Trend down", (-2,0.1,2), 'Medium', 'Range'),
 ('RE4.SI', "Flat.", "Next session", "Volatile", (-6,0,6), 'Speculative', 'Range'),
 ('5LY.SI', "Fell 1%.", "Next session", "Thin trading", (-5,0,5), 'Speculative', 'Range'),
 ('5WH.SI', "Penny stock in a downtrend; avoid.", "None", "Further losses", (-5,-1,4), 'Speculative', 'Avoid'),
]

IPO_LIST = [
 # sym, name, ipo_date, ipo_price, sector, status
 ('ANT','Anthropic (Nasdaq: ANT; priced $83; record $122.18 intraday Dec 3; ~303M more insider shares unlock Dec 15; not in our price feed)','2026-11-19',83.00,'ai','Listed'),
 ('TRCX','Tracx Logis ($18-22; ~$20M; Roth Capital; expected week of Dec 7 per IPOScoop; not priced as of Dec 8 - Renaissance shows no pricings that week)','2026-12-07',None,'ai','Expected'),
 ('RGNA','RegenLab USA (Nasdaq; $6-8; ~$18M; StoneX; date not public)','2026-12-14',None,'hc','Expected'),
 ('YHTE','Primagrove ($4-6; ~$30.5M; expected week of Dec 21 per IPOScoop)','2026-12-21',None,'fin','Expected'),
 ('RACV','Research Alliance Corp. V (SPAC; priced $10, closed day one at $10.33)','2026-12-02',10.00,'hc','Listed'),
 ('FBLLU','Football Manager SPAC (8M units at $10; $80M; priced Dec 4 per IPOScoop)','2026-12-04',10.00,'fin','Listed'),
 ('ABGC','American Barrick Gold (Barrick gold carve-out; eligible to launch; no terms yet per Renaissance)','2026-12-01',None,'nrg','Filed'),
 ('CORE','Core Specialty (specialty P&C insurer; eligible to launch, not yet scheduled)','2026-12-01',None,'fin','Filed'),
 ('KACQ.U','Kartoon Studios Acquisition (SPAC; NYSE; 20M units at $10; pricing not confirmed)','2026-12-01',10.00,'fin','Expected'),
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
 ('SPCX','SpaceX (merger talks with Tesla ended Dec 7; back at its IPO price Dec 8)','2026-06-12',135.00,'ai','Listed'),
 ('KLAR','Klarna','2025-09-10',40.00,'fin','Listed'),
 ('FIG','Figma','2025-07-31',33.00,'ai','Listed'),
 ('CHYM','Chime','2025-06-12',27.00,'fin','Listed'),
 ('CRCL','Circle','2025-06-05',31.00,'fin','Listed'),
 ('CRWV','CoreWeave','2025-03-28',40.00,'ai','Listed'),
]

SERENITY = {'NVDA','SPCX','AXTI','LITE','COHR','NBIS','MU','AVGO','AAOI','AEHR','GLW','SNDK','POET','IREN','TSEM','MRVL','AMD','ARM','INTC','TSM','CRDO','CRWV','ORCL','HOOD'}

# Dec 9 run: x.com blocks fetching. The Dec 5 post comes from a web-search snippet of the X post (time from the post ID); nothing dated Dec 6-8 turned up.
# Dec 4 and Dec 3 entries: search snippets (Dec 8 run). Older entries: via trackserenity.com (Dec 4 run).
X_POSTS = [
 ('2026-12-05T13:40','AAOI GOOGL', "Via search snippet: cites channel checks that Google locked up about 20 million units of optical DSP capacity for its module partners; says AAOI hit the same DSP bottleneck, which is limiting its 1.6T transceiver ramp."),
 ('2026-12-04T10:44','LITE COHR', "Via search snippet: says the laser shortage is a multi-year bottleneck; the best window for new laser makers to get qualified is 2026-2027, after which lower-power lasers come too late while demand for higher-power parts stays heavy."),
 ('2026-12-03T19:53','NVDA', "Via search snippet: backs Huang's argument that it helps the US when the world builds on American technology, comparing it to US dependence on Chinese rare earths in reverse."),
 ('2026-12-03T05:36','', "Via search snippet: a short reply calling a Cloudflare CEO comment a 'pretty urgent signal'."),
 ('2026-12-02T17:50','LITE MRVL', "Via tracker: reads Marvell's comments as hinting hyperscaler capex growth slows to ~15-20% from 2028, which markets may dislike; still bullish on optical supply chains as 800G/1.6T demand grows."),
 ('2026-12-02T14:07','AAOI AXTI HOOD LITE NBIS', "Via tracker: says funds have approached him and he turned down offers to run one; reviews his themes (photonics, memory, neoclouds, bottlenecks), admits Q3 deleveraging and trusting AAOI management hurt, and saves new ideas for 2027."),
 ('2026-12-01T16:43','', "Via tracker: says Swedish investors undervalue Sivers' growth; sees a path to ~$2B yearly revenue from the laser shortage and expects a US listing to help a re-rating."),
 ('2026-12-01T16:25','NBIS', "Via tracker: notes AI stocks from Nebius to smaller names started December well and asks if a Santa rally is coming."),
 ('2026-12-01T14:06','NVDA MU TSM GLW LITE', "Via tracker: Nvidia news roundup (partner deals, orbital computing, up to $500B of US infrastructure with suppliers) and shares Huang's opening statement to Congress."),
 ('2026-12-01T13:42','AEHR', "Via tracker: says Aehr won its first order from photonics maker OpenLight."),
]

EVENTS = [
 ('2026-12-07','Macro','Stocks fall again: S&P -1.1% to 7,222.54, Nasdaq ~-1.6%', "Nvidia -5.7% more on the filing delay; memory hit hardest (SanDisk ~-11%, Micron ~-8%). Tesla -10.4% after SpaceX merger talks ended."),
 ('2026-12-07','Finance','Bitcoin back near $47.6K after a weekend low near $41K', "Coinbase +7.4%."),
 ('2026-12-07','SGX','STI -1.2% to about 4,942', "Banks led losses. SGX closed before the US chip sell-off."),
 ('2026-12-08','Macro','Rebound: S&P +0.48% to 7,257.08, Nasdaq +0.84%, Dow +0.63%', "Software led (Microsoft +4%, CrowdStrike +4.8%, Palantir +3.8%); chips mixed (Nvidia -0.9%, Micron -1.9% after Stifel cut its target to $1,000). 10-yr ~5.03%. October trade deficit $120.3B."),
 ('2026-12-08','IPO','SpaceX +5.4% to $135.12, back at its IPO price', "Quiet IPO week: Renaissance shows no US IPOs set to price."),
 ('2026-12-08','Health','Cytokinetics -13.4% after licensing MYQORZO abroad to Medison', "$100M upfront, up to $585M in milestones plus royalties in the low-30% range."),
 ('2026-12-08','Defence','AeroVironment beats and raises (after the close)', "FQ2 revenue $549.5M (+16%), adj. EPS $0.89, bookings $1.2B, backlog $2.0B (+80%); FY27 revenue guidance $2.175-2.275B. Stock +5.1% in the regular session."),
 ('2026-12-08','Energy','Oil up ~0.9%: WTI $82.29, Brent $90.75', "Settlements; Gulf tensions."),
 ('2026-12-08','SGX','STI -0.04% to 4,940.43', "Seatrium +4.8%, Yangzijiang +3.5%, SGX +2%; UOB -0.8%, DBS -0.5%."),
 ('2026-12-09','Macro','Fed rate decision (Dec 8-9)', "Consensus: 25bp hike to 4.00-4.25%; ~5% odds of 50bp. New projections for 2027."),
 ('2026-12-09','AI','Nvidia 10-Q deadline; Broadcom Q4 results (after the close)', "Nvidia's filing discloses material control weaknesses and a board probe."),
 ('2026-12-10','Macro','US November CPI', ""),
 ('2026-12-10','AI','Ciena results; TSMC November sales; Huang at a closed-door House intelligence hearing', ""),
 ('2026-12-14','AI','Oracle results (date per Yahoo)', ""),
 ('2026-12-15','IPO','Anthropic lock-up: ~303M more insider shares', "Per the prospectus, as reported."),
 ('2026-12-17','AI','Micron FQ1 results (date per Yahoo)', "Senate Banking hearing with Commerce Secretary Lutnick."),
 ('2026-12-21','Energy','Cheniere joins the S&P 500 before the open', "Roivant also joins."),
]
