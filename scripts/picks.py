# Analyst picks for 2026-12-10 SGT (snapshot 2026-12-09 17:52 UTC: US prices = Wed Dec 9 midday, ~12:50 ET; SGX = Wed Dec 9 close).
# Fields: sym, thesis, catalyst, risk, (low, base, high) % expected move, conviction, setup
# Horizons: long = 12 months, swing = ~4 weeks, intraday = rest of session (US) / next session (SGX), ipo = 6 months.
# Wed Dec 9 closes (Fool / Vista Partners): S&P +0.01% to 7,258.07; Nasdaq +0.16% to 24,063.38; Dow -0.01% to 50,735.17; Russell 2000 +0.68%; VIX 20.57.
#   Fed (Chair Warsh) hiked 25bp to 4.00-4.25%, unanimous; dots now show two more hikes in 2027 (September showed none). Dow fell ~0.9% after, then recovered.
#   Micron +11.1% to $739.08: its CHIPS Act buyback limit expired Dec 9, opening a >$35B authorization (RBC cut its target to $1,000, kept Outperform).
#   AeroVironment +33.8% after Tuesday's beat and raise. Chewy +28%. Nvidia +2.3% to $132.82. Microsoft -4% to $457.89. SpaceX +2.1% to $137.98.
#   Anthropic (ANT) $118.47 (+1.4%). Bitcoin +6% to ~$50.3K; Coinbase ~+9%, Strategy ~+8%, Circle ~+5%. Gold +1.8% to ~$3,864. Crude ~$82.18.
#   10-yr: sources differ (4.94% vs 5.01%). Nov payrolls -6,000 vs +86,000 expected (as reported by Vista Partners).
# After the close: Broadcom FQ4 revenue $35.4B (+97%; est. ~$34.9B), adj. EPS $3.91 (est. ~$3.83), AI chips $22.3B (+245%).
#   Q1 guide ~$38.7B (est. ~$37.0B) with AI chips $26.0B; dividend +11% to $0.72; new $20B buyback. Stock +2.85% after hours (Investing.com).
# Thu Dec 10: November CPI (3.7% y/y expected per Vista), Ciena results before the open, Costco after the close; Micron Dec 17; Oracle Dec 14 (per StockTi).
# SGX Wed: STI -0.7% to 4,906.18 (Business Times via Longbridge). AEM -13.9% to S$5.00 after Jefferies cut it to Hold, target S$6.40 from S$13.20
#   (expects share loss to Advantest). Seatrium -2.3%, DBS -1%, OCBC -1.1%, UOB -0.5%; Genting +2%. SGX volume ratios still look inflated, so not quoted.
# Intraday moves quoted below for US names are from the midday snapshot unless a close is stated.
P = {}

# ---------- AI & chips ----------
P[('long','ai','US')] = [
 ('AVGO', "Broadcom beat and guided well above estimates: next quarter ~$38.7B revenue (+100%) with AI chips $26B. About 16x forward earnings, 35% off its high; +2.85% after hours.",
  "Custom-chip ramps (OpenAI, Anthropic); Q1 results (Mar)", "Lumpy orders; customer financing backstops; thinner margins", (-24,18,48), 'High', 'Leader, results confirmed'),
 ('TSM', "Makes almost every leading AI chip, whoever designs it. Revenue +51% at about 14x forward earnings; 30% off its high. Broadcom's guide supports its 2027 orders.",
  "November sales (~Dec 10); Q4 results Jan 14", "Taiwan geopolitics; AI spending doubts", (-22,15,38), 'High', 'Core holding'),
 ('MU', "Memory is still the tightest part of AI servers: revenue +379% at about 3.3x forward earnings. +11% Wednesday as its >$35B buyback became usable; still 40% off its high.",
  "FQ1 results Dec 17; buybacks", "Memory pricing turns (NAND contract prices fell 8% in Nov); Bernstein downgrade", (-45,15,58), 'Medium', 'Cycle leader, more risk'),
 ('ASML', "Only maker of the most advanced chip-printing machines; about 21x forward earnings, 34% off its high, 59% analyst upside.",
  "Q4 orders Jan 27", "Machine delays; China export rules", (-22,13,35), 'Medium', 'Quality'),
 ('NVDA', "Cheap at about 8x forward earnings with revenue +103%, but a governance case: material control weaknesses and a board probe of management. +2.3% Wednesday, 45% off its high.",
  "10-Q filing; Huang's House hearing Dec 10", "Restatement, fines or leadership change; Senate hearing Dec 17", (-45,10,50), 'Speculative', 'Cheap, broken trust'),
]
P[('long','ai','SGX')] = [
 ('V03.SI', "Venture: net cash, about 15x earnings, low swings; analysts see about 34% upside. +0.3% on a weak day.",
  "Analyst upgrades", "Slow revenue growth (+7%)", (-12,11,25), 'High', 'Steady value'),
 ('558.SI', "UMS makes precision parts for chip-equipment makers: revenue +61%, about 16x earnings, 43% off its high; -3.5% Wednesday.",
  "Chip-equipment spending outlook", "Follows US equipment makers", (-32,12,45), 'Medium', 'Equipment supplier'),
 ('5DD.SI', "Micro-Mechanics: revenue +45%, about 20x earnings, 38% off its high.",
  "Q1 FY27 results", "Small and thinly traded", (-24,12,36), 'Medium', 'Growth at a discount'),
 ('E28.SI', "Frencken builds modules for chip and medical equipment; about 14x earnings, 54% off its high.",
  "Equipment recovery", "Flat revenue", (-26,10,36), 'Medium', 'Recovery'),
 ('AWX.SI', "AEM -13.9% to S$5.00 after Jefferies cut it to Hold (target S$6.40 from S$13.20), expecting share loss to Advantest. Revenue doubled in Q3; about 13x earnings.",
  "Court filings; FY results (Feb)", "Cohu lawsuit; share loss; one large customer", (-45,6,50), 'Speculative', 'Downgraded, legal overhang'),
]
P[('swing','ai','US')] = [
 ('AVGO', "Beat and raised after Wednesday's close (+2.85% after hours); RSI 37 before results. Guidance can reset the AI mood.",
  "Post-results target raises", "Gap fades; Nvidia headlines", (-12,7,20), 'Medium', 'Post-results'),
 ('MU', "+11% Wednesday on its buyback window; results Dec 17 fall inside the window. RSI 52.",
  "FQ1 results Dec 17; buybacks", "Sell-the-news; memory price worries", (-20,6,25), 'Medium', 'Into results'),
 ('ANET', "Arista holds near its highs (10% off) while chips fell; +5% in a month. Network gear gains from Broadcom-style custom clusters.",
  "Data-centre network orders", "AI hardware selling", (-12,5,15), 'Medium', 'Relative strength'),
 ('CIEN', "Ciena reports before Thursday's open; optical demand from AI data centres. 58% off its high, RSI 50.",
  "Results Dec 10", "Sell-the-news; 6% daily swings", (-18,5,22), 'Speculative', 'Into results'),
 ('PLTR', "Palantir +10.5% in a month, 11% off its high (RSI 70).",
  "Government contracts", "Valuation (about 72x forward)", (-14,4,15), 'Medium', 'Relative strength'),
]
P[('swing','ai','SGX')] = [
 ('V03.SI', "Venture +0.3% Wednesday (RSI 37); the steadiest name in the group.", "Analyst upgrades", "Low growth", (-6,3,9), 'High', 'Oversold range'),
 ('5DD.SI', "Micro-Mechanics -1.7% (RSI 52).", "Results", "Thin trading", (-10,3,11), 'Medium', 'Support'),
 ('558.SI', "UMS -3.5% Wednesday (RSI 45); Broadcom's guide may help equipment names.", "Equipment read-across", "US chips keep falling", (-16,4,16), 'Medium', 'Rebound'),
 ('E28.SI', "Frencken -3.6% (RSI 42).", "Equipment recovery", "US chip selling", (-13,3,14), 'Speculative', 'Rebound'),
 ('MZH.SI', "Nanofilm -2.1% (RSI 52); 58% off its high with 87% analyst upside.", "Rebound", "Slow growth", (-12,3,12), 'Speculative', 'Base building'),
]
P[('intraday','ai','US')] = [
 ('AVGO', "+2.85% after hours on a beat and a strong guide.", "Results gap holds", "Gap fades on CPI", (-4,1,5), 'Medium', 'Post-results'),
 ('MU', "+11% Wednesday on its buyback window.", "Follow-through; buybacks start", "Profit-taking", (-5,0.3,5), 'Medium', 'Momentum'),
 ('CIEN', "Reports before Thursday's open.", "Results beat", "Sell-the-news", (-8,0.5,8), 'Speculative', 'Event day'),
 ('NVDA', "+2.3% Wednesday; Huang at a closed-door House hearing Thursday.", "Relief from Broadcom's AI guide", "Hearing headlines", (-5,0.3,5), 'Speculative', 'Event day'),
 ('ANET', "Near its highs; Broadcom read-across for AI networking.", "Read-across bid", "CPI-day selling", (-3,0.2,3), 'Medium', 'Read-across'),
]
P[('intraday','ai','SGX')] = [
 ('V03.SI', "+0.3% Wednesday; least tied to AI chips.", "Next session", "Small range", (-2,0.1,2), 'Medium', 'Defensive'),
 ('558.SI', "-3.5% Wednesday; Broadcom beat after the US close.", "Next session: read-across bounce", "CPI nerves", (-3.5,0.3,3.5), 'Medium', 'Bounce watch'),
 ('5DD.SI', "-1.7% Wednesday.", "Next session", "Thin trading", (-3,0.1,3), 'Medium', 'Range'),
 ('E28.SI', "-3.6% Wednesday.", "Next session", "Small range", (-3,0.1,3), 'Speculative', 'Range'),
 ('AWX.SI', "-13.9% Wednesday after the Jefferies downgrade.", "Next session: oversold bounce", "More downgrades", (-6,0,6), 'Speculative', 'Washout watch'),
]

# ---------- Health ----------
P[('long','hc','US')] = [
 ('LLY', "Obesity-drug leader: revenue +39%, 2% off its high and steady through the tech sell-off. Little analyst upside left, so the base case is modest.",
  "Orforglipron launch; Q4 results (Feb)", "Drug-price policy", (-16,8,25), 'High', 'Defensive growth'),
 ('MDGL', "Madrigal's liver drug Rezdiffra is growing fast (revenue +50%); +7% Wednesday (no news found), 23% off its high with 48% analyst upside.",
  "Script data; EU rollout", "Competition from GLP-1 drugs", (-22,15,45), 'Medium', 'Growth'),
 ('VRTX', "Vertex: steady growth (+12%), 4% off its high.",
  "Pain-drug launch; kidney data", "Valuation (27x)", (-14,8,22), 'Medium', 'Steady growth'),
 ('MRK', "Merck: about 16x forward earnings, 9% off its high, 13% analyst upside.",
  "Keytruda subcutaneous rollout", "Keytruda patent cliff (2028)", (-14,6,18), 'Medium', 'Value'),
 ('ARGX', "argenx at a record after the EMPASSION Phase 3 win; revenue +52%. Analyst targets have not caught up.",
  "Target upgrades; filings for the new drug", "Very overbought (RSI 86)", (-20,6,25), 'Medium', 'Growth leader'),
]
P[('long','hc','SGX')] = [
 ('Q0F.SI', "IHH runs hospitals across Asia; analysts see 35% upside at about 26x earnings. RSI 12 after a slide.", "Q4 results (Feb)", "Currency swings", (-12,11,24), 'Medium', 'Regional leader'),
 ('C2PU.SI', "Parkway Life REIT: steady hospital and nursing-home rents, 10% off its high.", "Dividend", "Fed signals two more hikes in 2027", (-9,6,15), 'High', 'Income'),
 ('H02.SI', "Haw Par (Tiger Balm) trades near 10x earnings with a large cash and investment pile; 32% off its high.", "Results (Feb)", "Revenue down 8%", (-12,7,17), 'Medium', 'Value'),
 ('AP4.SI', "Riverstone: Q3 revenue at a 3-year high; about 14x earnings with 25% analyst upside; new CEO since Dec 1.", "New CEO's plans", "Glove price competition", (-15,8,22), 'Medium', 'Value'),
 ('BSL.SI', "Raffles Medical: Singapore hospital group, 24% off its high.", "Results (Feb)", "Shrinking revenue (-7%)", (-10,7,17), 'Medium', 'Recovery'),
]
P[('swing','hc','US')] = [
 ('LLY', "Defensive leader, 2% off its high (RSI 57).", "Orforglipron news", "Rotation back into tech", (-8,3,10), 'High', 'Defensive'),
 ('REGN', "Regeneron near a record (RSI 73), +14% in a month; about 15x forward earnings.", "Pipeline news", "Above the average analyst target", (-9,3,10), 'Medium', 'Relative strength'),
 ('INSM', "Sanofi agreed to pay $175 cash; the stock is ~$170.65, a 2.5% gap. Close expected H1 2027.", "Deal approvals", "Deal breaks (falls back toward ~$120)", (-30,1.5,5), 'Medium', 'Merger arbitrage'),
 ('MDGL', "Madrigal +7% Wednesday, +7.6% in a month (RSI 71); 48% analyst upside.", "Script data; deal talk", "Biotech risk-off", (-12,5,17), 'Medium', 'Trend'),
 ('VRTX', "Vertex flat and steady, 4% off its high (RSI 51).", "Pipeline news", "Valuation", (-7,3,9), 'Medium', 'Steady'),
]
P[('intraday','hc','US')] = [
 ('MDGL', "+7% Wednesday (no news found).", "Follow-through", "Fade", (-3.5,0.2,3.5), 'Speculative', 'Momentum'),
 ('ALNY', "Alnylam +10% in five days (RSI 83).", "Momentum", "Overbought", (-3,0.2,3), 'Medium', 'Momentum'),
 ('REGN', "Near a record (RSI 73).", "Momentum", "Overbought", (-2.5,0.2,2.5), 'Medium', 'Momentum'),
 ('CYTK', "+1.6% Wednesday after Tuesday's -13% on the Medison licensing deal.", "Oversold bounce", "More selling", (-5,0.3,5), 'Speculative', 'Bounce watch'),
 ('INSM', "Trades ~2.5% under the $175 cash offer.", "Spread narrows", "Deal risk", (-1,0.1,1), 'High', 'Merger arbitrage'),
]
P[('swing','hc','SGX')] = [
 ('C2PU.SI', "Parkway Life REIT -1.5% Wednesday (RSI 36); the lowest-volatility name in the group.", "Dividend", "Fed signals more hikes", (-4,1.5,5), 'High', 'Range'),
 ('BSL.SI', "Raffles Medical flat (RSI 43).", "Support", "Low volume", (-5,2,6), 'Medium', 'Range'),
 ('H02.SI', "Haw Par -1.2% (RSI 54); cash-rich.", "Support", "Low growth", (-5,2,6), 'Medium', 'Value'),
 ('AP4.SI', "Riverstone -2.6% (RSI 57).", "New CEO's plans", "Glove prices", (-8,3,10), 'Medium', 'Pause'),
 ('Q0F.SI', "IHH flat; RSI 12, deeply oversold.", "Results", "Ringgit swings", (-6,3,9), 'Medium', 'Oversold'),
]
P[('intraday','hc','SGX')] = [
 ('Q0F.SI', "Flat at RSI 12.", "Next session: bounce", "More selling", (-2,0.2,2), 'Medium', 'Bounce watch'),
 ('H02.SI', "Fell 1.2%.", "Next session", "Small range", (-1.5,0.1,1.5), 'Medium', 'Range'),
 ('C2PU.SI', "Fell 1.5%.", "Next session", "Rate worries for REITs", (-1.2,0,1.2), 'Medium', 'Defensive'),
 ('BSL.SI', "Flat.", "Next session", "Small range", (-1.5,0.1,1.5), 'Medium', 'Range'),
 ('AP4.SI', "Fell 2.6%.", "Next session", "Small range", (-2.5,0.1,2.5), 'Medium', 'Range'),
]

# ---------- Finance ----------
P[('long','fin','US')] = [
 ('JPM', "Best-run US bank at about 12x forward earnings, 14.5% off its high (RSI 37). The Fed's hike and two more signalled for 2027 support interest income; guided 2027 expenses to $116-117B.", "Q4 results Jan 14", "Weak jobs data (-6,000 in Nov) turns into credit losses", (-15,8,22), 'High', 'Core holding'),
 ('V', "Visa: steady growth (+13%), at its high. No crypto or AI exposure.", "Holiday spending", "Card-fee regulation", (-12,6,18), 'High', 'Defensive growth'),
 ('GS', "About 11x forward earnings, 30% off its high; leads the big tech IPOs and deals.",
  "Deal fees; Q4 results Jan 19", "Market swings hit deals and trading", (-22,10,28), 'Medium', 'Cyclical value'),
 ('NU', "Nubank: revenue +34% at about 11x forward earnings, 31% off its high; +8.5% Wednesday (no news found).", "Q4 results (Feb)", "Brazil credit; strong dollar", (-30,14,45), 'Medium', 'Growth at a discount'),
 ('SE', "Sea: revenue +43%; $1B buyback. About 15.5x forward earnings, 49% off its high; +5% in five days.",
  "Q4 results (Mar)", "Credit costs at Monee; competition", (-30,16,50), 'Medium', 'Oversold growth'),
]
P[('long','fin','SGX')] = [
 ('D05.SI', "DBS at S$64.80, 18% off its high (RSI 31); 81-cent quarterly dividend. A higher-for-longer Fed supports margins.",
  "Q4 results (Feb)", "Stronger SGD; slower loan growth", (-10,8,16), 'High', 'Income leader'),
 ('O39.SI', "OCBC was the only local bank to beat in Q3 and raised loan-growth guidance; -0.9% Wednesday at RSI 31.",
  "Q4 results (Feb)", "Margin squeeze", (-10,7,15), 'Medium', 'Income'),
 ('U11.SI', "UOB: missed Q3 and cut margin guidance; 22% off its high.", "Fee recovery", "More credit provisions", (-12,7,17), 'Medium', 'Oversold income'),
 ('S68.SI', "SGX gains from volatile, busy markets; +0.6% Wednesday on a down day, 17.5% off its high. From Jan 2027 its RegCo reviews IPO prospectuses.", "Monthly volume data", "Already priced (25x earnings)", (-12,8,18), 'Medium', 'Volatility winner'),
 ('AIY.SI', "iFAST: fintech platform, revenue +23%, 34% off its high with 58% analyst upside.", "HK pension business", "Market-driven volumes", (-18,14,36), 'Medium', 'Growth'),
]
P[('swing','fin','US')] = [
 ('MA', "Mastercard at its high (RSI 69).", "Holiday spending data", "Rotation back into tech", (-6,2.5,7), 'High', 'Steady'),
 ('V', "Visa at its high (RSI 69).", "Holiday spending data", "Rotation back into tech", (-6,2.5,7), 'High', 'Steady'),
 ('JPM', "JPMorgan RSI 37 after -9% in a month; +0.7% Wednesday after the hike and its 2027 expense guide.", "Oversold bounce", "Weak jobs data", (-7,3,9), 'Medium', 'Oversold quality'),
 ('IBKR', "Interactive Brokers +3.8% in five days; higher rates lift its interest income.", "Monthly client metrics", "Market swings", (-9,4,12), 'Medium', 'Rate winner'),
 ('COIN', "Coinbase ~+9% Wednesday as bitcoin rose 6% to ~$50K; still 61% off its high.", "Crypto rebound", "Bitcoin falls back toward $41K", (-18,5,22), 'Speculative', 'Crypto rebound'),
]
P[('swing','fin','SGX')] = [
 ('D05.SI', "DBS -1.1% Wednesday (RSI 31).", "Dividend support", "Margin worries", (-4,3,7), 'High', 'Oversold income'),
 ('O39.SI', "OCBC -0.9% (RSI 31).", "Post-results recovery", "Margin squeeze", (-5,2.5,7), 'Medium', 'Oversold rebound'),
 ('U11.SI', "UOB -0.5% (RSI 35).", "Rebound", "Further downgrades", (-5,3,8), 'Medium', 'Oversold rebound'),
 ('S68.SI', "SGX +0.6% Wednesday (RSI 67); busy markets lift volumes.", "Volume data", "Valuation", (-5,3,8), 'Medium', 'Volatility winner'),
 ('AIY.SI', "iFAST -0.1% (RSI 33).", "Rebound", "Market-driven volumes", (-8,4,12), 'Medium', 'Oversold growth'),
]
P[('intraday','fin','US')] = [
 ('COIN', "~+9% Wednesday with bitcoin.", "Crypto follow-through", "Bitcoin reverses", (-5,0.3,5), 'Speculative', 'Momentum'),
 ('NU', "+8.5% Wednesday (no news found).", "Follow-through", "Fade", (-4,0.2,4), 'Speculative', 'Momentum'),
 ('HOOD', "Robinhood +3% Wednesday; crypto trading lifts it.", "Crypto bid", "Volatile", (-4.5,0.2,4.5), 'Speculative', 'Momentum'),
 ('JPM', "+0.7% Wednesday after the hike.", "Rate-hike support", "CPI-day swings", (-1.5,0.1,1.5), 'High', 'Defensive'),
 ('MA', "At a record.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'High', 'Defensive'),
]
P[('intraday','fin','SGX')] = [
 ('S68.SI', "Rose 0.6% on a down day.", "Next session", "Profit-taking", (-1.5,0.2,1.5), 'Medium', 'Momentum'),
 ('D05.SI', "Fell 1.1% (RSI 31).", "Next session: bounce after the Fed", "CPI nerves", (-1.5,0.1,1.5), 'High', 'Bounce watch'),
 ('O39.SI', "Fell 0.9% (RSI 31).", "Next session: bounce", "More selling", (-1.5,0.1,1.5), 'Medium', 'Bounce watch'),
 ('U11.SI', "Fell 0.5%.", "Next session", "Trend down", (-1.5,0.1,1.5), 'Medium', 'Range'),
 ('AIY.SI', "Flat.", "Next session", "Volatile", (-2.5,0.1,2.5), 'Medium', 'Range'),
]

# IPO tab (6-month view), all markets
P[('ipo','all','US')] = [
 ('SPCX', "SpaceX +2.1% Wednesday to $137.98, just above its $135 IPO price but 35% under its high; Tesla merger talks have ended.",
  "Starship progress; orbital data-centre plans; lock-up expiries", "Valuation; heavy capex; chip-plan delays (Terafab)", (-35,10,45), 'Medium', 'Mega-cap IPO'),
 ('CHYM', "Chime (IPO $27) trades about 34% above its IPO price, at a record high (RSI 74).",
  "Member growth", "Fintech credit cycle; weak jobs data", (-18,8,25), 'Medium', 'Post-IPO uptrend'),
 ('ASBH', "American Savings Bank (IPO $16) is up about 19% since listing with low swings for a new stock (RSI 38).",
  "Q4 results", "Bank-sector selling", (-12,5,15), 'Medium', 'Steady post-IPO'),
 ('LYCA', "Lycia Therapeutics (IPO $18) at ~$39.29, +29% in a month; 43% analyst upside.",
  "Pipeline updates", "Extended (RSI 70)", (-35,6,40), 'Speculative', 'Post-IPO momentum'),
 ('ADRX', "ADARx (IPO $17) at ~$15.80, under its IPO price, +14% in a month; analysts see about 117% upside.",
  "Pipeline updates", "Early-stage biotech; 5-6% daily swings", (-40,10,50), 'Speculative', 'Below IPO price'),
]

# ---------- Power & grid (data-center power) ----------
P[('long','pwr','US')] = [
 ('GEV', "GE Vernova: gas turbines and grid gear sold out for years, revenue +27%. 37% off its high with 51% analyst upside.", "Q4 results Jan 27", "AI-spending doubts; valuation (28x)", (-27,14,42), 'High', 'Quality at a discount'),
 ('CEG', "Constellation beat Q3 and raised 2026 guidance; 37% off its high at about 18x forward earnings.", "New long-term power deals", "Data-centre politics; PJM rules", (-22,13,32), 'High', 'Beat and raise'),
 ('ETN', "Eaton: electrical gear for data centres and utilities, 28% off its high at about 20x forward earnings.", "Q4 results Feb 2", "Data-centre orders slowing", (-20,12,32), 'Medium', 'Quality at a discount'),
 ('PWR', "Quanta builds the grid: revenue +57%; 18.5% off its high, +3% Wednesday. Grid work is less tied to any one AI customer.", "Utility capex plans", "Valuation (29x)", (-25,10,32), 'Medium', 'Grid builder'),
 ('VRT', "Vertiv: data-centre cooling and power, revenue +61% at about 18x forward earnings, 51% off its high. Broadcom's AI guide supports 2027 builds.", "Order backlog updates", "Most exposed to an AI-spending slowdown", (-38,16,55), 'Medium', 'Oversold growth'),
]
P[('long','pwr','SGX')] = [
 ('U96.SI', "Sembcorp: power and renewables at about 9x earnings, 20% off its high; +3.8% in five days.", "New contracts", "Power prices", (-12,8,18), 'Medium', 'Value'),
 ('BN4.SI', "Keppel: power, data centres and asset management, about 14x earnings with 42% analyst upside.", "M1 deal terms; asset sales", "Execution", (-14,11,25), 'Medium', 'Value'),
 ('DCRU.SI', "Digital Core REIT: US data-centre REIT, about 9x earnings with 63% analyst upside.", "Leasing news", "Tenant concentration; Fed signals more hikes", (-16,10,26), 'Medium', 'Deep value'),
 ('AJBU.SI', "Keppel DC REIT: data-centre rents, 16% off its high; RSI 22.", "Dividend", "Rates", (-10,7,17), 'Medium', 'Income'),
 ('544.SI', "CSE Global: electrification and data-centre work, about 10x earnings, 55% off its high; -3% Wednesday.", "New orders", "Small and volatile", (-30,12,45), 'Speculative', 'Recovery'),
]
P[('swing','pwr','US')] = [
 ('VST', "Vistra flat over five days while AI power names fell; about 13x forward earnings with 49% analyst upside.", "Power deals", "Power prices", (-12,5,16), 'Medium', 'Relative strength'),
 ('PWR', "Quanta +3% Wednesday, +8% in a month (RSI 56).", "Utility capex", "Valuation", (-10,4,12), 'Medium', 'Trend'),
 ('NRG', "NRG +2% Wednesday (RSI 56); about 10x forward earnings.", "Power deals", "Power prices", (-12,5,15), 'Medium', 'Trend'),
 ('CEG', "Constellation -8% in five days (RSI 40).", "Power deals", "Data-centre politics", (-11,4,14), 'Medium', 'Oversold'),
 ('TLN', "Talen +2% Wednesday, +3% in a month; about 11x forward earnings.", "Capacity deals", "Data-centre politics", (-13,4,16), 'Medium', 'Pullback'),
]
P[('swing','pwr','SGX')] = [
 ('U96.SI', "Sembcorp -1% Wednesday (RSI 53).", "Contracts", "Power prices", (-5,2.5,7), 'Medium', 'Support'),
 ('AJBU.SI', "Keppel DC REIT +0.5% (RSI 22).", "Oversold bounce", "Rates", (-5,1.5,6), 'Medium', 'Oversold'),
 ('BN4.SI', "Keppel -0.7% Wednesday (RSI 30).", "Deal details; asset sales", "Execution", (-7,3,10), 'Medium', 'Oversold rebound'),
 ('DCRU.SI', "Digital Core REIT flat (RSI 42).", "Support", "US data-centre worries", (-8,2,8), 'Medium', 'Range'),
 ('544.SI', "CSE Global -3% Wednesday (RSI 57).", "New orders", "Volatile", (-15,3,16), 'Speculative', 'Base building'),
]
P[('intraday','pwr','US')] = [
 ('VRT', "Vertiv +2.2% Wednesday; Broadcom's guide supports AI builds.", "Read-across bid", "AI hardware selling", (-4,0.3,4), 'Speculative', 'Read-across'),
 ('PWR', "+3% Wednesday.", "Follow-through", "Valuation", (-3,0.2,3), 'Medium', 'Momentum'),
 ('GEV', "+0.3% Wednesday, -9.5% in five days.", "Bounce", "AI power selling", (-3.5,0.2,3.5), 'Medium', 'Bounce watch'),
 ('VST', "+0.9% Wednesday.", "Holds up", "AI power selling", (-3,0.1,3), 'Medium', 'Relative strength'),
 ('NEE', "-0.8% Wednesday.", "Defensive bid", "Fed signals more hikes", (-1.5,0.1,1.5), 'Medium', 'Defensive'),
]
P[('intraday','pwr','SGX')] = [
 ('AJBU.SI', "Rose 0.5% (RSI 22).", "Next session: bounce", "Rate worries for REITs", (-1.2,0.1,1.2), 'Medium', 'Bounce watch'),
 ('DCRU.SI', "Flat.", "Next session", "US data-centre selling", (-2,0.1,2), 'Medium', 'Range'),
 ('U96.SI', "Fell 1%.", "Next session", "Small range", (-1.5,0.1,1.5), 'Medium', 'Range'),
 ('BN4.SI', "Fell 0.7%.", "Next session", "Trend down", (-2,0.1,2), 'Medium', 'Range'),
 ('544.SI', "Fell 3%.", "Next session", "Volatile", (-4,0.1,4), 'Speculative', 'Range'),
]

# ---------- Defence & industrials ----------
P[('long','def','US')] = [
 ('GE', "GE Aerospace: jet-engine services boom, revenue +16%, 9.5% off its high; +3% Wednesday.", "Q4 results Jan 21", "Valuation (36x)", (-15,10,26), 'High', 'Quality'),
 ('RTX', "RTX: missiles and engines, revenue +11%, steady; 11% analyst upside. Gulf tanker attacks keep air-defence demand high.", "Q4 results Jan 26", "Engine issues", (-12,9,23), 'High', 'Core defence'),
 ('HWM', "Howmet: jet-engine parts, revenue +29%, 21% off its high with 27% analyst upside.", "Aerospace build rates", "Valuation (34x)", (-20,13,32), 'Medium', 'Growth at a discount'),
 ('LHX', "L3Harris: space and missile sensors, 31% off its high, 25% analyst upside.", "Golden Dome contracts", "Budget fights", (-15,12,30), 'Medium', 'Value'),
 ('AVAV', "AeroVironment +34% Wednesday after a beat and raise: backlog $2.0B (+80%), FY27 revenue guide $2.175-2.275B. Still 66% off its high.", "Drone and counter-drone orders", "Volatile; growth (+6% trailing) must catch up", (-30,12,45), 'Speculative', 'Turnaround confirmed'),
]
P[('long','def','SGX')] = [
 ('S63.SI', "ST Engineering: record S$37.7B order book and nine-month revenue +10%; 22% off its high with 28% analyst upside.", "Contract wins; FY results (Feb)", "Valuation (23x)", (-12,12,26), 'High', 'Quality on a dip'),
 ('BS6.SI', "Yangzijiang Shipbuilding: about 7.4x earnings, revenue +36%; 16% off its high.", "New ship orders", "US port fees on Chinese ships; tariffs", (-18,13,32), 'Medium', 'Value'),
 ('S59.SI', "SIA Engineering: aircraft maintenance, 28% off its high, 38% analyst upside.", "Air travel", "Revenue falling (-11%)", (-10,10,24), 'Medium', 'Recovery'),
 ('C52.SI', "ComfortDelGro: steady transport earnings at about 13.5x.", "Overseas contracts", "Slow growth", (-8,7,15), 'Medium', 'Steady'),
 ('H22.SI', "Hong Leong Asia: engines and building materials at about 7x earnings, 55% off its high.", "Results (Feb)", "China demand; no floor yet", (-28,14,50), 'Speculative', 'Deep value'),
]
P[('swing','def','US')] = [
 ('AVAV', "+34% Wednesday on results (RSI 70 midday); a big gap often consolidates before the next leg.",
  "Target upgrades", "Gap fills", (-18,5,22), 'Speculative', 'Post-results'),
 ('GD', "General Dynamics 4.6% off its high (RSI 78); subs and Gulfstream jets.", "Defence budget; jet deliveries", "Overbought", (-6,2.5,8), 'Medium', 'Trend'),
 ('NOC', "Northrop +6% in a month (RSI 65); missile defence in focus with Gulf attacks.", "Golden Dome news", "Profit-taking", (-6,3,9), 'Medium', 'Relative strength'),
 ('LMT', "Lockheed +5% in a month (RSI 67); Gulf missile threats keep demand high.", "Defensive rotation", "F-35 issues", (-6,3,9), 'Medium', 'Rotation'),
 ('KTOS', "Kratos +3.9% Wednesday on the drone read-across from AeroVironment; 76% off its high.", "Drone orders", "Volatile", (-15,5,20), 'Speculative', 'Read-across'),
]
P[('swing','def','SGX')] = [
 ('BS6.SI', "Yangzijiang +4% in five days (RSI 52).", "Orders", "Trade fees", (-8,4,12), 'Medium', 'Momentum'),
 ('S63.SI', "ST Engineering -0.2% (RSI 65).", "Contract wins", "Holder selling", (-6,4,10), 'Medium', 'Pullback'),
 ('C52.SI', "ComfortDelGro -1.6% Wednesday (RSI 45).", "Support", "Slow growth", (-4,1.5,5), 'Medium', 'Range'),
 ('S59.SI', "SIA Engineering -1.1% (RSI 29).", "Air travel", "Slow growth", (-6,2,7), 'Medium', 'Oversold'),
 ('H22.SI', "Hong Leong Asia -2.3% (RSI 27).", "Bounce", "China demand", (-12,3,14), 'Speculative', 'Base building'),
]
P[('intraday','def','US')] = [
 ('AVAV', "+34% Wednesday on results.", "Follow-through on upgrades", "Profit-taking after a huge gap", (-8,0.5,8), 'Speculative', 'Post-results'),
 ('KTOS', "+3.9% Wednesday.", "Drone read-across", "Volatile", (-4,0.3,4), 'Speculative', 'Read-across'),
 ('GE', "+3% Wednesday.", "Follow-through", "Small range", (-2,0.2,2), 'Medium', 'Momentum'),
 ('AXON', "Axon +12% in five days (RSI 81).", "Momentum", "Very overbought", (-3,0.2,3), 'Medium', 'Momentum'),
 ('LMT', "Near its high.", "Defence bid", "Small range", (-2,0.1,2), 'Medium', 'Range'),
]
P[('intraday','def','SGX')] = [
 ('S63.SI', "Fell 0.2%.", "Next session", "Small range", (-2,0.1,2), 'Medium', 'Range'),
 ('BS6.SI', "Fell 0.2%.", "Next session", "Trade headlines", (-2.5,0.1,2.5), 'Medium', 'Range'),
 ('H22.SI', "Fell 2.3%.", "Next session", "Thin trading", (-3,0.1,3), 'Speculative', 'Range'),
 ('C52.SI', "Fell 1.6%.", "Next session", "Small range", (-1.5,0.1,1.5), 'Medium', 'Range'),
 ('S59.SI', "Fell 1.1% (RSI 29).", "Next session: bounce", "Small range", (-1.5,0.1,1.5), 'Medium', 'Bounce watch'),
]

# ---------- Energy (oil and gas) ----------
P[('long','nrg','US')] = [
 ('CVX', "Chevron: revenue +35%, about 13x earnings, 10% off its high. Gulf tanker attacks keep supply at risk; crude ~$82.", "Hess integration; buybacks", "Oil falls if Gulf exports recover", (-16,8,24), 'High', 'Core energy'),
 ('XOM', "Exxon: steady cash flow, about 13x earnings, 13% analyst upside.", "Buybacks; higher oil", "Oil price drop", (-15,8,21), 'High', 'Core energy'),
 ('LNG', "Cheniere: US gas exports on long contracts; joins the S&P 500 before the Dec 21 open. 1.8% off its high (RSI 79).", "S&P 500 inclusion; new export capacity", "Gas price swings", (-15,6,20), 'Medium', 'Steady'),
 ('FANG', "Diamondback: low-cost Permian producer at about 8.5x earnings, 32% analyst upside.", "Buybacks; higher oil", "Oil price drop", (-22,12,32), 'Medium', 'Value'),
 ('EOG', "EOG: about 9x earnings, revenue +43%, 10% off its high.", "Buybacks", "Oil price drop", (-16,7,22), 'Medium', 'Value'),
]
P[('long','nrg','SGX')] = [
 ('BN4.SI', "Keppel: energy infrastructure, data centres and asset management at about 14x earnings; 42% analyst upside.", "Asset sales; M1 deal terms", "Execution", (-13,10,22), 'Medium', 'Value'),
 ('5E2.SI', "Seatrium gave back gains: -3% Wednesday to S$1.28 (RSI 21). About 9x earnings and 77% analyst upside; -29% in a month.", "New orders; higher oil", "Order book shrinking; contract delays", (-22,9,32), 'Speculative', 'Recovery attempt'),
 ('RE4.SI', "Geo Energy S$0.445; about 7x earnings, 87% analyst upside.", "Firm energy prices", "Indonesian policy risk; volatile", (-35,8,40), 'Speculative', 'Rebound'),
 ('5LY.SI', "Marco Polo Marine S$0.099 after a profit warning; about 10x earnings.", "FY results", "Profit falling; thin trading", (-30,5,30), 'Speculative', 'Broken growth'),
 ('5WH.SI', "Rex International in a long downtrend (-78% from its high); no setup.", "None", "Further losses", (-30,-5,20), 'Speculative', 'Avoid'),
]
P[('swing','nrg','US')] = [
 ('DVN', "Devon (RSI 59); about 8.4x earnings, 38% analyst upside; more oil-price leverage than the majors.", "Oil steadies above $80", "Oil price drop", (-10,5,14), 'Medium', 'Oil leverage'),
 ('FANG', "Diamondback (RSI 59), 16% off its high.", "Higher oil; buybacks", "Oil price drop", (-10,4,12), 'Medium', 'Value'),
 ('OXY', "Occidental about 10x earnings, 18% off its high (RSI 55).", "Higher oil", "Debt; oil price drop", (-10,4,13), 'Medium', 'Oil leverage'),
 ('SLB', "SLB +0.9% Wednesday; about 15.6x earnings, 28% analyst upside.", "Service pricing", "Oil price drop", (-10,4,12), 'Medium', 'Services'),
 ('CVX', "Chevron (RSI 67), steady.", "Defensive bid", "Oil price drop", (-7,3,9), 'Medium', 'Quality'),
]
P[('intraday','nrg','US')] = [
 ('LNG', "Near its high; S&P 500 inclusion ahead.", "Index buying", "Gas price swings", (-2.5,0.2,2.5), 'Medium', 'Index add'),
 ('SLB', "+0.9% Wednesday.", "Oil bid", "Oil fades", (-2.5,0.1,2.5), 'Medium', 'Momentum'),
 ('HAL', "+0.3% Wednesday.", "Oil bid", "Oil fades", (-2.5,0.1,2.5), 'Medium', 'Range'),
 ('XOM', "+0.2% Wednesday.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'High', 'Defensive'),
 ('CVX', "+0.1% Wednesday.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'High', 'Defensive'),
]
P[('swing','nrg','SGX')] = [
 ('5E2.SI', "Seatrium -3% Wednesday, still +3% in five days (RSI 21).", "Oversold bounce; orders", "More selling", (-12,5,15), 'Speculative', 'Oversold bounce'),
 ('BN4.SI', "Keppel -0.7% (RSI 30).", "Deal details", "Execution", (-7,3,10), 'Medium', 'Oversold rebound'),
 ('RE4.SI', "Geo Energy -3.3% Wednesday, -11% in five days (RSI 55).", "Firm coal prices", "Gives back more", (-20,3,20), 'Speculative', 'Pullback'),
 ('5LY.SI', "Marco Polo Marine flat.", "Results detail", "More selling", (-15,2,15), 'Speculative', 'Post-warning'),
 ('5WH.SI', "Rex International: penny stock, no setup.", "None", "Further losses", (-12,-2,8), 'Speculative', 'Avoid'),
]
P[('intraday','nrg','SGX')] = [
 ('5E2.SI', "Fell 3% after Tuesday's 4.8% jump.", "Next session", "More selling", (-4,0.2,4), 'Speculative', 'Range'),
 ('BN4.SI', "Fell 0.7%.", "Next session", "Trend down", (-2,0.1,2), 'Medium', 'Range'),
 ('RE4.SI', "Fell 3.3%.", "Next session", "Volatile", (-6,0,6), 'Speculative', 'Range'),
 ('5LY.SI', "Flat.", "Next session", "Thin trading", (-5,0,5), 'Speculative', 'Range'),
 ('5WH.SI', "Penny stock in a downtrend; avoid.", "None", "Further losses", (-5,-1,4), 'Speculative', 'Avoid'),
]

IPO_LIST = [
 # sym, name, ipo_date, ipo_price, sector, status
 ('ANT','Anthropic (Nasdaq: ANT; priced $83; $118.47 on Dec 9, +1.4%; ~303M more insider shares unlock Dec 15; not in our price feed)','2026-11-19',83.00,'ai','Listed'),
 ('TRCX','Tracx Logis ($18-22; ~$20M; Roth Capital; IPOScoop still lists it for the week of Dec 7, not priced as of Dec 8)','2026-12-07',None,'ai','Expected'),
 ('RGNA','RegenLab USA (Nasdaq; $6-8; ~$18M; StoneX; date not public)','2026-12-14',None,'hc','Expected'),
 ('YHTE','Primagrove ($4-6; ~$30.5M; expected week of Dec 21 per IPOScoop)','2026-12-21',None,'fin','Expected'),
 ('RACV','Research Alliance Corp. V (SPAC; 6.2M shares at $10; Leerink; closed day one at $10.33)','2026-12-02',10.00,'hc','Listed'),
 ('FBLLU','Football Manager SPAC (8M units at $10; $80M; D. Boral Capital)','2026-12-04',10.00,'fin','Listed'),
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
 ('SPCX','SpaceX (Tesla merger talks ended Dec 7; $137.98 on Dec 9)','2026-06-12',135.00,'ai','Listed'),
 ('KLAR','Klarna','2025-09-10',40.00,'fin','Listed'),
 ('FIG','Figma','2025-07-31',33.00,'ai','Listed'),
 ('CHYM','Chime','2025-06-12',27.00,'fin','Listed'),
 ('CRCL','Circle','2025-06-05',31.00,'fin','Listed'),
 ('CRWV','CoreWeave','2025-03-28',40.00,'ai','Listed'),
]

SERENITY = {'NVDA','SPCX','AXTI','LITE','COHR','NBIS','MU','AVGO','AAOI','AEHR','GLW','SNDK','POET','IREN','TSEM','MRVL','AMD','ARM','INTC','TSM','CRDO','CRWV','ORCL','HOOD'}

# Dec 10 run: x.com blocks fetching. Dec 6 entries come via trackserenity.com (page updated Dec 6 22:34 UTC; times as shown, no zone given).
# Nothing dated Dec 7-9 turned up in search or on the trackers. Dec 5 and earlier entries: earlier runs.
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
 ('2026-12-08','Macro','Rebound: S&P +0.48% to 7,257.08, Nasdaq +0.84%, Dow +0.63%', "Software led (Microsoft +4%, CrowdStrike +4.8%, Palantir +3.8%); chips mixed. October trade deficit $120.3B."),
 ('2026-12-08','Defence','AeroVironment beats and raises (after the close)', "FQ2 revenue $549.5M (+16%), adj. EPS $0.89, backlog $2.0B (+80%); FY27 revenue guidance $2.175-2.275B."),
 ('2026-12-08','Health','Cytokinetics -13.4% after licensing MYQORZO abroad to Medison', "$100M upfront, up to $585M in milestones plus royalties."),
 ('2026-12-09','Macro','Fed hikes 25bp to 4.00-4.25%; dots show two more hikes in 2027', "Unanimous; second hike of 2026. Chair Warsh: inflation too high but not getting worse. S&P +0.01% to 7,258.07, Nasdaq +0.16%, Dow -0.01%."),
 ('2026-12-09','AI','Micron +11% to $739.08 as its CHIPS Act buyback limit expires', "A buyback authorization of more than $35B becomes usable. RBC cut its target to $1,000, kept Outperform."),
 ('2026-12-09','AI','Broadcom beats and guides high (after the close)', "FQ4 revenue $35.4B (+97%), AI chips $22.3B (+245%); Q1 guide ~$38.7B with AI $26B; dividend $0.72; new $20B buyback. +2.85% after hours."),
 ('2026-12-09','Defence','AeroVironment +34% after its beat and raise', "Kratos also rose on the drone read-across."),
 ('2026-12-09','Finance','Bitcoin +6% to ~$50.3K', "Coinbase ~+9%, Strategy ~+8%, Circle ~+5%. Gold +1.8% to ~$3,864."),
 ('2026-12-09','SGX','STI -0.7% to 4,906.18; AEM -13.9% to S$5.00', "Jefferies cut AEM to Hold, target S$6.40 from S$13.20 (share loss to Advantest). Seatrium -2.3%, DBS -1%, OCBC -1.1%; Genting +2%."),
 ('2026-12-10','Macro','US November CPI', "Economists expect 3.7% y/y (per Vista Partners)."),
 ('2026-12-10','AI','Ciena results (before the open); TSMC November sales; Huang at a closed-door House hearing', "Costco reports after the close."),
 ('2026-12-14','AI','Oracle results (date per StockTi / Yahoo)', ""),
 ('2026-12-15','IPO','Anthropic lock-up: ~303M more insider shares', "Per the prospectus, as reported."),
 ('2026-12-16','Macro','Lennar, FedEx, Jabil results (dates per StockTi)', ""),
 ('2026-12-17','AI','Micron FQ1 results; Senate hearing with Nvidia in focus', "Also Accenture, Paychex, Cintas; Nike Dec 16 or 17 (sources differ)."),
 ('2026-12-18','Macro','Darden, Carnival results; December options expiry (third Friday)', ""),
 ('2026-12-21','Energy','Cheniere joins the S&P 500 before the open', "Roivant also joins."),
]
