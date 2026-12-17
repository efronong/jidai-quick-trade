# Analyst picks for 2026-12-18 SGT, run Fri Dec 18 06:11 SGT (snapshot 2026-12-17 21:23 UTC: SGX = Thu Dec 17 close (16:55 SGT);
# US = Thu Dec 17 at 3:55pm ET, five minutes before the close).
# DATA GAP: the analyst fields (targets, ratings, revenue growth, forward P/E, earnings dates) came back empty in both the price snapshot
# and the Dec 17 daily-data fundamentals file. Ranges below carry forward the Dec 16 analyst-based bases, cut by part of each stock's
# move since then (targets assumed unchanged). Valuation figures quoted are from the Dec 16 run, not refreshed.
# Fields: sym, thesis, catalyst, risk, (low, base, high) % expected move, conviction, setup
# Horizons: long = 12 months, swing = ~4 weeks, intraday = rest of session (US) / next session (SGX), ipo = 6 months.
# Thu Dec 17 US close (The Company Chronicle 4:42pm ET; Invezz; Yahoo live blog):
#   S&P 500 +3.19% to 7,196.60; Dow +2.21% to 48,973.79; Nasdaq +4.14% to 24,420.18; Russell 2000 +2.34%. SOX +8.65%; all 11 sectors up.
#   VIX 20.38 (-14%). Nvidia +11.75% (biggest gain since Nov 23), AMD +11.6%, Broadcom +7.9%, Micron +7.2%; Robinhood ~+10-12% after a bank-charter filing.
#   Causes cited: Lutnick's Senate testimony seen as easing pressure on Nvidia (Yahoo; Invezz says analysts saw no direct link);
#   reports Anthropic is in talks to buy ~$17B of Nvidia hardware (Yahoo); weaker dollar (DXY 106.06, -0.5%); year-end rebalancing.
#   Jobless claims 181K. 10-yr ~4.97% (from 4.89%). WTI ~$80.6 (+3%) after another tanker loss near Bab al-Mandab; Brent ~$87.5. Gold ~$3,720 (+2.2%). Bitcoin ~$45.8K.
#   Micron after the close: FQ1 revenue $63.6B (+366%) vs $62.2B expected, adj. EPS $39.93 vs $38.44, gross margin 87%; FQ2 guide $68B +/- $1.5B,
#   EPS $43.50 (consensus $42.25). Shares -4% to -6% after hours: run-up priced in, and the CEO said export licensing, data-centre financing and weak
#   consumer markets "have impacted our demand outlook". $36B more buyback; HBM sold out for 2027 (StockAnalysis, Investing.com).
# SGX Thu Dec 17 (Business Times via Longbridge): STI -1.4% to 4,687.85, nearly 20% below its Sep 4 record. DBS -2% to S$59.56 (first close under S$60
#   since May), OCBC -2.3%, UOB -2.2%: missed Q3 results, higher deposit costs. Seatrium -3% worst STI name; Hongkong Land +2% best. AEM +2.7%.
#   November key exports +28.3% y/y vs 51.1% expected (October +79.8%). Breadth 242 up, 260 down.
# Fri Dec 18: Bank of Japan decision (~noon Tokyo; a hike to 1.5% was expected in previews, not confirmed at run time); US quad witching.
P = {}

# ---------- AI & chips ----------
P[('long','ai','US')] = [
 ('AVGO', "Broadcom ~$389 after +7.9% Thursday; +21% in five days since its beat (revenue +97%, Q1 AI-chip guide $26B). Still 19% off its high.",
  "Custom-chip ramps (OpenAI, Anthropic, Meta); Q1 results (Mar)", "Overbought after the run (RSI 75); AI funding stress at customers", (-25,12,42), 'High', 'Leader, results confirmed'),
 ('TSM', "Makes almost every leading AI chip, whoever designs it. +7.1% Thursday to ~$357, still 26% off its high; cheaper than most chip names (about 14x forward earnings on Dec 16).",
  "Q4 results Jan 14", "Taiwan geopolitics; AI spending doubts", (-24,11,34), 'High', 'Core holding'),
 ('NVDA', "Nvidia +11.9% Thursday to ~$138, its best day since Nov 23, yet still 42% off its high (RSI 41). Reports of a ~$17B Anthropic hardware deal; Lutnick's testimony eased some China pressure.",
  "Anthropic order talks; China licence clarity; CES (Jan)", "Export probe and Megaspeed indictment headlines; four China chips halted", (-35,14,50), 'Medium', 'Oversold leader rebounding'),
 ('MU', "Micron beat: revenue $63.6B (+366%), 87% gross margin, Q2 guide $68B above consensus. Shares -4-6% after hours because management flagged export, financing and consumer drags on demand.",
  "HBM sold out for 2027; $36B more buyback", "Demand-outlook warning; memory pricing turns; +21% in five days before the print", (-45,10,50), 'Medium', 'Cycle leader, more risk'),
 ('ASML', "Only maker of the most advanced chip-printing machines; +4.9% Thursday, 30% off its high. Lagged the rally.",
  "Q4 orders Jan 27", "Machine delays; China export rules", (-22,10,32), 'Medium', 'Quality'),
]
P[('long','ai','SGX')] = [
 ('V03.SI', "Venture +2.2% Thursday to S$14.08 while the STI fell 1.4%; strongest SGX tech name two days running. Net cash, low swings.",
  "Analyst upgrades; FY results (Feb 25)", "Slow revenue growth (+7%)", (-12,10,24), 'High', 'Steady value'),
 ('5DD.SI', "Micro-Mechanics: revenue +45%, 40% off its high; -0.9% Thursday as the STI slid.",
  "Q1 FY27 results; US chip rally", "Small and thinly traded", (-24,12,36), 'Medium', 'Growth at a discount'),
 ('558.SI', "UMS makes precision parts for chip-equipment makers; +1.9% Thursday on 7.6x volume, 45% off its high. US equipment names rose 7-8% overnight.",
  "Chip-equipment spending outlook", "Follows US equipment makers", (-32,11,44), 'Medium', 'Equipment supplier'),
 ('E28.SI', "Frencken builds modules for chip and medical equipment; +1.9% Thursday on heavy volume, 55% off its high.",
  "Equipment recovery", "Flat revenue", (-26,10,36), 'Medium', 'Recovery'),
 ('AWX.SI', "AEM +2.5% to S$4.89, top Next 50 gainer per Business Times; still -25% in a month after the Jefferies cut. Revenue doubled in Q3.",
  "Court filings; FY results (Feb)", "Cohu lawsuit; share loss to Advantest", (-45,6,50), 'Speculative', 'Downgraded, legal overhang'),
]
P[('swing','ai','US')] = [
 ('NVDA', "+11.9% Thursday but RSI only 41 and 42% off its high; the lagging leader of the chip rebound.",
  "Anthropic order confirmation; CES (Jan)", "Export headlines; rally fades", (-15,5,18), 'Medium', 'Rebound'),
 ('AMD', "+11.6% Thursday, +24.5% in five days (RSI 63); 22% off its high.",
  "China export clarity; CES (Jan)", "Two-day spike reverses", (-15,3,15), 'Medium', 'Momentum'),
 ('AVGO', "+21% in five days after results (RSI 75).",
  "Post-results target raises", "Overbought", (-12,2,12), 'Medium', 'Post-results strength'),
 ('COHR', "Coherent +36% in a month, +10.9% Thursday (RSI 69); laser shortage supports pricing.",
  "Optical orders; laser pricing", "AI hardware selling", (-16,3,16), 'Medium', 'Relative strength'),
 ('ORCL', "Oracle +24% in five days after results (RSI 63), still 52% off its high.",
  "Target raises; backlog conversion", "Cash-burn worries return", (-14,3,15), 'Medium', 'Post-results follow-through'),
]
P[('swing','ai','SGX')] = [
 ('V03.SI', "Venture +2.2% Thursday against a falling STI (RSI 49).", "Follow-through", "Small range", (-5,2.5,7), 'High', 'Defensive'),
 ('558.SI', "UMS +1.9% on 7.6x volume (RSI 49); US chip equipment +7-8% overnight.", "Catch-up with US chips", "Rally fades", (-10,3.5,12), 'Medium', 'Catch-up'),
 ('E28.SI', "Frencken +1.9% on heavy volume (RSI 52).", "Catch-up with US chips", "Flat revenue", (-9,3,10), 'Medium', 'Base building'),
 ('5DD.SI', "Micro-Mechanics -0.9% (RSI 48).", "Results; US chips", "Thin trading", (-8,3,10), 'Medium', 'Range'),
 ('AWX.SI', "AEM +2.5% (RSI 33), oversold.", "Washout bounce", "More downgrades; lawsuit", (-15,3,16), 'Speculative', 'Oversold bounce'),
]
P[('intraday','ai','US')] = [
 ('MU', "Beat and raised but -4-6% after hours on a cautious demand comment.", "Dip buying after a strong quarter", "Gap keeps widening on quad witching", (-7,0,6), 'Medium', 'Post-results gap'),
 ('NVDA', "+11.9% Thursday on ~1.2x volume.", "Follow-through", "Profit-taking; Micron's demand warning", (-6,0,6), 'Medium', 'Momentum'),
 ('AMD', "+11.6% Thursday, +24.5% in five days.", "Follow-through", "Gap fade", (-6,-0.2,6), 'Medium', 'Momentum'),
 ('ARM', "+12.8% Thursday on 2.2x volume; 56% off its high.", "Follow-through", "Gap fade", (-7,0,7), 'Speculative', 'Momentum'),
 ('AVGO', "+7.9% Thursday; RSI 75.", "Leader bid", "Overbought", (-4,0,4), 'Medium', 'Leader'),
]
P[('intraday','ai','SGX')] = [
 ('558.SI', "+1.9% Thursday; US chip index +8.7% overnight.", "Next session: catch-up", "Gap fades", (-3,0.8,5), 'Medium', 'Catch-up'),
 ('AWX.SI', "+2.5% Thursday; US chips surged overnight.", "Next session", "Lawsuit headlines", (-6,0.8,8), 'Speculative', 'Bounce'),
 ('E28.SI', "+1.9% on heavy volume.", "Next session: catch-up", "Selling resumes", (-3.5,0.5,4), 'Medium', 'Catch-up'),
 ('5DD.SI', "-0.9%.", "Next session: catch-up", "Thin trading", (-3,0.4,3.5), 'Medium', 'Range'),
 ('V03.SI', "+2.2%, top-performing tech name.", "Next session", "Profit-taking", (-2,0.2,2.5), 'Medium', 'Defensive'),
]

# ---------- Health ----------
P[('long','hc','US')] = [
 ('LLY', "Obesity-drug leader: revenue +39%, 8% off its high (RSI 35). Little analyst upside left, so the base case is modest. -0.4% while chips ripped.",
  "Orforglipron launch; Q4 results (Feb 3)", "Drug-price policy", (-16,8,25), 'High', 'Defensive growth'),
 ('VRTX', "Vertex: steady growth (+12%), 6% off its high, low swings; +2.2% Thursday.",
  "Pain-drug launch; kidney data", "Valuation (26x)", (-14,8,22), 'Medium', 'Steady growth'),
 ('MRK', "Merck +2.7% Thursday; about 15x forward earnings (Dec 16), 12% off its high (RSI 42).",
  "Keytruda subcutaneous rollout", "Keytruda patent cliff (2028)", (-14,7,19), 'Medium', 'Value'),
 ('MDGL', "Madrigal's liver drug Rezdiffra is growing fast (revenue +50%); 23% off its high, +10% in a month (RSI 63).",
  "Script data; EU rollout", "Competition from GLP-1 drugs", (-22,14,44), 'Medium', 'Growth'),
 ('ARGX', "argenx 4.5% off its record after the EMPASSION Phase 3 win; revenue +52%, +20% in a month.",
  "Filings for the new drug", "Overbought (RSI 72); little analyst upside", (-20,6,25), 'Medium', 'Growth leader'),
]
P[('long','hc','SGX')] = [
 ('Q0F.SI', "IHH runs hospitals across Asia; analysts saw ~40% upside on Dec 16. Deeply oversold (RSI 8), -0.9% Thursday.", "Q4 results (Feb 25)", "Currency swings", (-12,10,24), 'Medium', 'Regional leader'),
 ('C2PU.SI', "Parkway Life REIT: hospital leases, 6.5% off its high, lowest swings in the group.", "Dividend; rent reviews", "Rates rise further (US 10-yr near 5%)", (-10,6,15), 'Medium', 'Defensive income'),
 ('H02.SI', "Haw Par (Tiger Balm) about 9.5x earnings with a large cash and investment pile; -1.4% Thursday, 34% off its high.", "Results (Feb 25)", "Revenue down 8%", (-12,7,17), 'Medium', 'Value'),
 ('AP4.SI', "Riverstone flat Thursday on 6.8x volume (RSI 28); new CEO since Dec 1. Top Glove fell 7.4% despite a profit jump.", "New CEO's plans", "Glove price competition", (-15,8,22), 'Medium', 'Value'),
 ('BSL.SI', "Raffles Medical -0.6%; 23% off its high.", "Results (Feb 22)", "Shrinking revenue (-7%)", (-10,7,17), 'Medium', 'Recovery'),
]
P[('swing','hc','US')] = [
 ('LLY', "Defensive leader, 8% off its high (RSI 35).", "Orforglipron news", "Money keeps rotating to chips", (-8,3,10), 'High', 'Defensive pullback'),
 ('REGN', "Regeneron 3.5% off a record (RSI 58), +7% in a month.", "Pipeline news", "Above the average analyst target", (-9,2,9), 'Medium', 'Relative strength'),
 ('VRTX', "Vertex +2.2% Thursday (RSI 47), steady.", "Pipeline news", "Valuation", (-7,3,9), 'Medium', 'Steady'),
 ('ABBV', "AbbVie 5% off its high, low swings (RSI 39).", "Defensive rotation", "Drug-price policy", (-7,3,9), 'Medium', 'Defensive'),
 ('INSM', "Sanofi agreed to pay $175 cash; the stock is ~$170.3, a 2.8% gap. Close expected H1 2027.", "Deal approvals", "Deal breaks (falls back toward ~$120)", (-30,1.5,5), 'Medium', 'Merger arbitrage'),
]
P[('intraday','hc','US')] = [
 ('LLY', "Low swings (1.5% a day); -0.4% Thursday while money chased chips.", "Defensive bid", "Small range", (-2.5,0.2,2.5), 'High', 'Defensive'),
 ('MRNA', "Moderna +9.6% Thursday on 4.3x volume; reports tied it to bladder-cancer trial data (not confirmed by us).", "Follow-through", "Fade after the spike", (-7,0,7), 'Speculative', 'News momentum'),
 ('INSM', "Trades under the $175 cash offer.", "Spread narrows", "Deal risk", (-1,0.1,1), 'High', 'Merger arbitrage'),
 ('ABBV', "Flat Thursday, low swings.", "Defensive bid", "Small range", (-2,0.1,2), 'Medium', 'Defensive'),
 ('VKTX', "Viking 5% off its high (RSI 69), +48% in a month.", "Momentum", "Profit-taking", (-7,0,7), 'Speculative', 'Momentum'),
]
P[('swing','hc','SGX')] = [
 ('C2PU.SI', "Parkway Life REIT (RSI 51), +3.6% in five days.", "Defensive bid", "Rates", (-4,2,6), 'Medium', 'Defensive'),
 ('Q0F.SI', "IHH deeply oversold (RSI 8) after a steady slide.", "Results", "Ringgit swings", (-6,3,9), 'Medium', 'Oversold'),
 ('H02.SI', "Haw Par -1.4% (RSI 37); cash-rich.", "Support", "Low growth", (-5,2,6), 'Medium', 'Value'),
 ('BSL.SI', "Raffles Medical (RSI 36).", "Support", "Low growth", (-5,2,6), 'Medium', 'Range'),
 ('AP4.SI', "Riverstone flat on heavy volume (RSI 28).", "New CEO's plans", "Glove prices", (-8,3,10), 'Medium', 'Oversold'),
]
P[('intraday','hc','SGX')] = [
 ('C2PU.SI', "-0.8%.", "Next session", "Rate worries", (-1.5,0,1.5), 'Medium', 'Defensive'),
 ('Q0F.SI', "-0.9%; deeply oversold.", "Next session: bounce", "More selling", (-2,0.2,2), 'Medium', 'Bounce watch'),
 ('BSL.SI', "-0.6%.", "Next session", "Small range", (-1.5,0.1,1.5), 'Medium', 'Range'),
 ('H02.SI', "-1.4% on heavy volume.", "Next session", "Small range", (-1.5,0,1.5), 'Medium', 'Range'),
 ('AP4.SI', "Flat on 6.8x volume.", "Next session", "Small range", (-2.5,0,2.5), 'Medium', 'Range'),
]

# ---------- Finance ----------
P[('long','fin','US')] = [
 ('JPM', "Best-run US bank, about 11x forward earnings (Dec 16), 18% off its high; +3.1% Thursday but RSI still 28.", "Q4 results Jan 14", "10-yr near 5%; credit losses; another Fed hike", (-16,8,22), 'High', 'Core holding'),
 ('V', "Visa: steady growth (+13%), 3.6% off its high. No crypto or AI exposure.", "Holiday spending", "Card-fee regulation", (-12,6,18), 'High', 'Defensive growth'),
 ('GS', "About 10.7x forward earnings (Dec 16), 29% off its high; +2.7% Thursday. Leads the big tech IPOs and deals.",
  "Q4 results Jan 19; deal fees", "Market swings hit deals", (-24,9,28), 'Medium', 'Cyclical value'),
 ('NU', "Nubank: revenue +34%, 33% off its high; +2.7% Thursday as the dollar eased.", "Q4 results (Feb 24)", "Brazil credit; strong dollar", (-30,13,45), 'Medium', 'Growth at a discount'),
 ('SE', "Sea: revenue +43%; $1B buyback; 50% off its high with large analyst upside on Dec 16.",
  "Q4 results (Mar)", "Credit costs at Monee; competition", (-30,15,50), 'Medium', 'Oversold growth'),
]
P[('long','fin','SGX')] = [
 ('D05.SI', "DBS -2% Thursday to S$59.56, first close under S$60 since May; RSI 11, 24% off its high. Selling is about missed results and deposit costs, not credit.",
  "Q4 results (Feb); 81-cent quarterly dividend", "Margins keep shrinking; slower loans", (-12,9,18), 'High', 'Income leader on sale'),
 ('O39.SI', "OCBC -2.3% to S$24.18 (RSI 19); the only local bank to beat in Q3.",
  "Q4 results (Feb 26)", "Margin squeeze", (-11,8,16), 'Medium', 'Income'),
 ('U11.SI', "UOB -2.2% to S$33.25, 26% off its high; cut margin guidance.", "Fee recovery", "More credit provisions", (-12,7,17), 'Medium', 'Oversold income'),
 ('S68.SI', "SGX -1% Thursday on heavy volume, 22% off its high; volatile markets lift its volumes.", "Monthly volume data", "Valuation (24x earnings)", (-12,8,18), 'Medium', 'Volatility winner'),
 ('AIY.SI', "iFAST: fintech platform, revenue +23%, 36% off its high.", "HK pension business", "Market-driven volumes", (-18,13,36), 'Medium', 'Growth'),
]
P[('swing','fin','US')] = [
 ('MA', "Mastercard 4.6% off its high (RSI 36).", "Holiday spending data", "Broad selling", (-7,2.5,7), 'High', 'Steady'),
 ('V', "Visa 3.6% off its high (RSI 45).", "Holiday spending data", "Broad selling", (-7,2.5,7), 'High', 'Steady'),
 ('JPM', "+3.1% Thursday, RSI 28; claims at 181K show a firm job market.", "Oversold bounce; results Jan 14", "Rates near 5%", (-9,3,9), 'Medium', 'Oversold quality'),
 ('GS', "+2.7% Thursday (RSI 50) as risk appetite returned.", "Results Jan 19", "Risk-off returns", (-10,3,11), 'Medium', 'Rebound'),
 ('SCHW', "Schwab: higher rates lift its interest income; RSI 44, low swings.", "Monthly client metrics", "Market swings", (-8,3,9), 'Medium', 'Rate winner'),
]
P[('swing','fin','SGX')] = [
 ('D05.SI', "DBS RSI 11 after -8% in five days.", "Oversold bounce; dividend support", "Margin worries", (-6,3.5,8), 'High', 'Oversold income'),
 ('O39.SI', "OCBC RSI 19, -7% in five days.", "Oversold bounce", "Margin squeeze", (-6,3,8), 'Medium', 'Oversold rebound'),
 ('U11.SI', "UOB RSI 26.", "Rebound", "Further downgrades", (-6,3,8), 'Medium', 'Oversold rebound'),
 ('S68.SI', "SGX -1% (RSI 47).", "Volume data", "Valuation", (-6,3,9), 'Medium', 'Pullback'),
 ('AIY.SI', "iFAST (RSI 35).", "Rebound", "Market-driven volumes", (-8,3,12), 'Medium', 'Oversold growth'),
]
P[('intraday','fin','US')] = [
 ('HOOD', "Robinhood +12% Thursday after filing to become a bank.", "Follow-through", "Gap fade", (-6,0,6), 'Speculative', 'News momentum'),
 ('V', "Low swings.", "Dip buying", "Small range", (-2,0.1,2), 'High', 'Defensive'),
 ('JPM', "+3.1% Thursday; still RSI 28.", "Bounce continues", "Rates near 5%", (-2.5,0.2,2.5), 'Medium', 'Bounce'),
 ('GS', "+2.7% with risk appetite.", "Follow-through", "Fades", (-3,0.1,3), 'Medium', 'Rebound'),
 ('COIN', "Coinbase +7.3% as bitcoin rose ~5% to ~$45.8K.", "Crypto bounce", "Bitcoin rolls over", (-7,0,6), 'Speculative', 'Reversal attempt'),
]
P[('intraday','fin','SGX')] = [
 ('D05.SI', "-2.1% (RSI 11); US banks rose overnight.", "Next session: bounce", "Selling resumes", (-2,0.3,2.5), 'High', 'Bounce watch'),
 ('O39.SI', "-2.2%.", "Next session: bounce", "Margin worries", (-2,0.2,2.5), 'Medium', 'Bounce watch'),
 ('U11.SI', "-2.1%.", "Next session: bounce", "Margin worries", (-2,0.2,2.5), 'Medium', 'Bounce watch'),
 ('S68.SI', "-1% on heavy volume.", "Next session", "Small range", (-2,0.1,2), 'Medium', 'Range'),
 ('AIY.SI', "-0.3%.", "Next session", "Risk-off", (-3,0,3), 'Medium', 'Range'),
]

# IPO tab (6-month view), all markets
P[('ipo','all','US')] = [
 ('SPCX', "SpaceX ~$152, 13% above its $135 IPO price, +3.5% Thursday and +9% in five days (RSI 70); held up after its main lock-up ended Dec 8.",
  "Starship progress; Colossus 3 data centre; orbital data-centre plans", "Valuation; heavy capex; AI funding scare", (-35,9,42), 'Medium', 'Mega-cap IPO'),
 ('CHYM', "Chime (IPO $27) about 27% above its IPO price, 7% off its high (RSI 53).",
  "Member growth", "Fintech credit cycle", (-20,7,25), 'Medium', 'Post-IPO uptrend'),
 ('OIG', "Orion180 Insurance (IPO $12) at $10.06 on 3x volume: revenue +58%; little AI or crypto exposure.",
  "Q4 results; storm season off", "Catastrophe losses; small float", (-25,12,38), 'Medium', 'Below IPO price'),
 ('ASBH', "American Savings Bank (IPO $16) at $18.23, +3.5% Thursday (RSI 32); low swings for a new stock.",
  "Q4 results", "Bank-sector selling", (-14,5,15), 'Medium', 'Steady post-IPO'),
 ('IAM', "Iambic Therapeutics (IPO $16) +30% Thursday to a record $24.48, +72% in a month; no news found. 10% daily swings.",
  "Pipeline updates", "Spike reverses; small float", (-45,0,40), 'Speculative', 'Parabolic, wait'),
]

# ---------- Power & grid (data-center power) ----------
P[('long','pwr','US')] = [
 ('GEV', "GE Vernova +5% Thursday to ~$805: gas turbines and grid gear sold out for years, revenue +27%. Still 31% off its high.", "Q4 results Jan 27", "AI-funding doubts; valuation (29x)", (-28,11,38), 'High', 'Quality at a discount'),
 ('CEG', "Constellation +6.4% Thursday, +15% in five days; beat Q3 and raised 2026 guidance. 27% off its high.", "New long-term power deals", "Data-centre politics; PJM rules", (-22,10,30), 'High', 'Beat and raise'),
 ('PWR', "Quanta +7.7% Thursday; builds the grid, revenue +57%, 17% off its high. Less tied to any one AI customer.", "Utility capex plans", "Valuation (28x)", (-25,8,30), 'Medium', 'Grid builder'),
 ('VST', "Vistra +4% Thursday; was about 14x forward earnings on Dec 16. Sells power, not data-centre buildings.", "Power deals", "Power prices", (-25,11,34), 'Medium', 'Value'),
 ('ETN', "Eaton: electrical gear for data centres and utilities, 28% off its high; +5.2% Thursday.", "Q4 results Feb 2", "Data-centre orders slowing", (-22,10,28), 'Medium', 'Quality at a discount'),
]
P[('long','pwr','SGX')] = [
 ('U96.SI', "Sembcorp -1.3% Thursday to S$6.19 after a +10% run on the JPMorgan upgrade (target S$6.70); about 10x earnings.", "New contracts", "Overbought (RSI 76); 8% below target", (-12,7,17), 'High', 'Upgraded value'),
 ('BN4.SI', "Keppel: power, data centres and asset management; 36% off its high; +0.4% Thursday.", "M1 deal terms; asset sales", "Execution", (-14,10,25), 'Medium', 'Value'),
 ('DCRU.SI', "Digital Core REIT: US data-centre REIT, cheap on earnings; -1.2% Thursday.", "Leasing news", "US 10-yr near 5%", (-18,9,26), 'Medium', 'Deep value'),
 ('AJBU.SI', "Keppel DC REIT: data-centre rents, 17% off its high; flat Thursday.", "Dividend", "Rates", (-10,7,17), 'Medium', 'Income'),
 ('544.SI', "CSE Global: electrification and data-centre work, 57% off its high; leaves the iEdge Next 50 on Dec 28.", "New orders", "Index-exit selling; small and volatile", (-30,10,45), 'Speculative', 'Recovery'),
]
P[('swing','pwr','US')] = [
 ('NRG', "NRG +16% in a month (RSI 68).", "Power deals", "Power prices", (-13,4,15), 'Medium', 'Trend'),
 ('GEV', "+16% in five days (RSI 59); still 31% off its high.", "AI-power rebound", "Rally fades", (-13,3.5,14), 'Medium', 'Rebound'),
 ('PWR', "Quanta +7.7% Thursday (RSI 62).", "Utility orders", "Valuation", (-11,3,12), 'Medium', 'Relative strength'),
 ('CEG', "+15% in five days (RSI 64).", "Power deals", "Data-centre politics", (-12,3,13), 'Medium', 'Rebound'),
 ('NEE', "NextEra: lowest swings in the group; RSI 36.", "Defensive rotation", "Rates near 5%", (-6,2,7), 'Medium', 'Oversold defensive'),
]
P[('swing','pwr','SGX')] = [
 ('U96.SI', "Sembcorp -1.3% after the upgrade run (RSI 76).", "Target S$6.70", "Profit-taking", (-6,1.5,6), 'High', 'Upgrade momentum'),
 ('BN4.SI', "Keppel +0.4% (RSI 47).", "Deal details; asset sales", "Execution", (-7,3,10), 'Medium', 'Rebound'),
 ('AJBU.SI', "Keppel DC REIT flat (RSI 34).", "Oversold bounce", "Rates", (-5,2,6), 'Medium', 'Oversold'),
 ('DCRU.SI', "Digital Core REIT -1.2% (RSI 31).", "Support", "US rates", (-9,2,8), 'Medium', 'Oversold'),
 ('544.SI', "CSE Global -1.3% (RSI 48); index exit Dec 28.", "New orders", "Index-exit selling", (-15,1,14), 'Speculative', 'Base building'),
]
P[('intraday','pwr','US')] = [
 ('GEV', "+5% Thursday with the AI rally.", "Follow-through", "Gap fade", (-5,0.2,5), 'Medium', 'Momentum'),
 ('CEG', "+6.4% Thursday.", "Follow-through", "AI power selling", (-4,0.1,4), 'Medium', 'Momentum'),
 ('VRT', "Vertiv +5.1% Thursday; 49% off its high.", "AI data-centre rebound", "Gap fade", (-6,0,6), 'Medium', 'Rebound'),
 ('BE', "Bloom Energy +10.6% Thursday; 9% daily swings.", "AI rally", "Gap fade", (-10,0,10), 'Speculative', 'Momentum'),
 ('NEE', "Low swings (RSI 36).", "Defensive bid", "Rates", (-1.5,0.1,1.5), 'Medium', 'Defensive'),
]
P[('intraday','pwr','SGX')] = [
 ('U96.SI', "-1.3% on heavy volume after the upgrade run.", "Next session", "Overbought (RSI 76)", (-2,0,2), 'Medium', 'Momentum'),
 ('BN4.SI', "+0.4%.", "Next session", "Trend down", (-2,0.1,2), 'Medium', 'Range'),
 ('AJBU.SI', "Flat.", "Next session", "Rate worries for REITs", (-1.2,0,1.2), 'Medium', 'Range'),
 ('DCRU.SI', "-1.2%; US data-centre names rallied overnight.", "Next session: bounce", "Thin trading", (-2.5,0.3,2.5), 'Medium', 'Range'),
 ('544.SI', "-1.3%; leaving the Next 50.", "Next session", "Index selling", (-4,-0.3,4), 'Speculative', 'Range'),
]

# ---------- Defence & industrials ----------
P[('long','def','US')] = [
 ('GE', "GE Aerospace: jet-engine services boom, revenue +16%, 13% off its high; +3.7% Thursday.", "Q4 results Jan 21", "Valuation (35x)", (-16,10,26), 'High', 'Quality'),
 ('RTX', "RTX: missiles and engines, revenue +11%, steady; 13% off its high. Tanker losses near Bab al-Mandab keep air-defence demand high.", "Q4 results Jan 26", "Engine issues; Mideast easing", (-12,9,23), 'High', 'Core defence'),
 ('HWM', "Howmet: jet-engine parts, revenue +29%; 18% off its high, +12% in a month.", "Aerospace build rates", "Valuation (36x)", (-20,11,30), 'Medium', 'Growth at a discount'),
 ('LHX', "L3Harris: space and missile sensors, 32% off its high.", "Golden Dome contracts", "Budget fights", (-15,12,30), 'Medium', 'Value'),
 ('AVAV', "AeroVironment +8.5% Thursday; backlog $2.0B (+80%) after a beat and raise; still 66% off its high.", "Drone and counter-drone orders", "Volatile; growth must catch up", (-32,10,42), 'Speculative', 'Turnaround confirmed'),
]
P[('long','def','SGX')] = [
 ('S63.SI', "ST Engineering: record S$37.7B order book, nine-month revenue +10%; -1.7% Thursday, 22% off its high.", "Contract wins; FY results (Feb 26)", "Valuation (23x)", (-12,12,26), 'High', 'Quality on a dip'),
 ('BS6.SI', "Yangzijiang Shipbuilding: about 7.5x earnings, revenue +36%; -1.4% Thursday on heavy volume. Reported ~US$3B CMA CGM order (Dec 4).", "New ship orders", "US port fees on Chinese ships", (-18,12,30), 'Medium', 'Value with momentum'),
 ('S59.SI', "SIA Engineering: aircraft maintenance, 27% off its high.", "Air travel", "Revenue falling (-11%)", (-10,10,24), 'Medium', 'Recovery'),
 ('C52.SI', "ComfortDelGro -0.9% Thursday; about 13.5x earnings.", "Overseas contracts", "Slow growth", (-10,7,16), 'Medium', 'Steady'),
 ('H22.SI', "Hong Leong Asia: engines and building materials at about 7x earnings, 55% off its high.", "Results (Feb)", "China demand; no floor yet", (-28,14,50), 'Speculative', 'Deep value'),
]
P[('swing','def','US')] = [
 ('RTX', "RTX flat Thursday (RSI 46), low swings.", "Air-defence orders", "Money rotates to tech", (-6,2,7), 'Medium', 'Steady'),
 ('GD', "General Dynamics 9% off its high (RSI 46).", "Defence budget; jet deliveries", "Money rotates to tech", (-6,2.5,8), 'Medium', 'Trend'),
 ('HWM', "Howmet +12% in a month (RSI 70).", "Aerospace build rates", "Profit-taking", (-9,3,10), 'Medium', 'Momentum'),
 ('LMT', "Lockheed -5.7% in five days (RSI 39); low swings.", "Oversold bounce", "Budget fights", (-7,2.5,8), 'Medium', 'Pullback'),
 ('KTOS', "Kratos +3.4% Thursday, 75% off its high (RSI 61).", "Drone contracts", "Dilution", (-18,4,20), 'Speculative', 'Rebound'),
]
P[('swing','def','SGX')] = [
 ('S63.SI', "ST Engineering -1.7% (RSI 56).", "Contract wins", "Holder selling", (-6,3.5,10), 'Medium', 'Trend'),
 ('BS6.SI', "Yangzijiang -1.4% on heavy volume (RSI 61).", "Orders", "Profit-taking; trade fees", (-8,3,10), 'Medium', 'Momentum'),
 ('S59.SI', "SIA Engineering -0.4% (RSI 45).", "Air travel", "Slow growth", (-6,2.5,7), 'Medium', 'Recovery'),
 ('C52.SI', "ComfortDelGro -0.9% on heavy volume (RSI 39).", "Rebound", "Unexplained selling", (-6,2,6), 'Medium', 'Rebound'),
 ('H22.SI', "Hong Leong Asia flat (RSI 38).", "Bounce", "China demand", (-12,3,14), 'Speculative', 'Base building'),
]
P[('intraday','def','US')] = [
 ('RTX', "Flat Thursday while tech ripped; Red Sea tanker losses.", "Defensive bid", "Small range", (-2,0.1,2), 'High', 'Defensive'),
 ('LHX', "+0.7% Thursday; low swings.", "Dip buying", "Small range", (-2,0.1,2), 'Medium', 'Defensive'),
 ('NOC', "+0.5% Thursday; low swings.", "Dip buying", "Small range", (-2,0.1,2), 'Medium', 'Defensive'),
 ('AVAV', "+8.5% Thursday after a post-results pullback.", "Follow-through", "Gap fade", (-9,0,8), 'Speculative', 'Rebound'),
 ('AXON', "Axon +6% Thursday, +39% in a month (RSI 69).", "Momentum", "Profit-taking", (-5,0,5), 'Speculative', 'Momentum'),
]
P[('intraday','def','SGX')] = [
 ('S63.SI', "-1.7%.", "Next session", "Small range", (-2,0.1,2), 'Medium', 'Range'),
 ('BS6.SI', "-1.4% on heavy volume.", "Next session", "Profit-taking", (-2.5,0,2.5), 'Medium', 'Momentum'),
 ('S59.SI', "-0.4%.", "Next session", "Small range", (-1.5,0.1,1.5), 'Medium', 'Range'),
 ('C52.SI', "-0.9% on 4.4x volume.", "Next session", "Selling resumes", (-2,0,2), 'Medium', 'Range'),
 ('H22.SI', "Flat.", "Next session", "Thin trading", (-3,0,3), 'Speculative', 'Range'),
]

# ---------- Energy (oil and gas) ----------
P[('long','nrg','US')] = [
 ('LNG', "Cheniere: US gas exports on long contracts, so less tied to crude; joins the S&P 500 before Monday's (Dec 21) open. 7.5% off its high.", "S&P 500 inclusion; new export capacity", "Gas price swings", (-15,7,20), 'High', 'Steady'),
 ('XOM', "Exxon +2.2% Thursday as WTI rose ~3% to ~$80.6 on another tanker loss near Bab al-Mandab; about 12x earnings, RSI 31.", "Buybacks", "Oil falls back if Red Sea risk eases", (-17,6,20), 'Medium', 'Core energy'),
 ('CVX', "Chevron: revenue +35%, 16.5% off its high (RSI 27); +2% Thursday.", "Hess integration; buybacks", "Oil falls back", (-18,6,22), 'Medium', 'Core energy'),
 ('EOG', "EOG: about 8x earnings, revenue +43%, 16% off its high (RSI 33); +3.3% Thursday.", "Buybacks", "Oil price drop", (-20,6,22), 'Medium', 'Value'),
 ('FANG', "Diamondback: low-cost Permian producer at about 8x earnings; +2.4% Thursday.", "Buybacks", "Oil price drop", (-24,8,30), 'Speculative', 'Value, oil-sensitive'),
]
P[('long','nrg','SGX')] = [
 ('BN4.SI', "Keppel: energy infrastructure, data centres and asset management; 36% off its high.", "Asset sales; M1 deal terms", "Execution", (-13,10,22), 'Medium', 'Value'),
 ('5E2.SI', "Seatrium -3% to S$1.29, the STI's worst name Thursday; -25% in a month. JPMorgan upgraded to Neutral (Dec 8); TenneT charter (Dec 11).", "New orders; offshore wind work", "Contract delays", (-24,8,30), 'Speculative', 'Recovery attempt'),
 ('RE4.SI', "Geo Energy +8% Thursday to S$0.47 on 13x volume; joins the iEdge Next 50 on Dec 28. About 7x earnings.", "Index buying; firm coal prices", "Indonesian policy risk; volatile", (-35,6,40), 'Speculative', 'Index add'),
 ('5LY.SI', "Marco Polo Marine S$0.096 after a profit warning; about 10x earnings.", "FY results", "Profit falling; thin trading", (-30,3,30), 'Speculative', 'Broken growth'),
 ('5WH.SI', "Rex International in a long downtrend (-78% from its high). No setup.", "None", "Further losses", (-32,-6,20), 'Speculative', 'Avoid'),
]
P[('swing','nrg','US')] = [
 ('LNG', "Cheniere RSI 50; index buying into Friday's close before Monday's inclusion.", "S&P 500 inclusion", "Sell-the-news after inclusion", (-7,2.5,9), 'Medium', 'Index add'),
 ('PSX', "Phillips 66: refiner, revenue +46%; RSI 49, +2.8% Thursday.", "Refining margins", "Demand slowdown", (-9,3,11), 'Medium', 'Refiner'),
 ('XOM', "Exxon RSI 31; oil back above $80.", "Oversold bounce", "Oil falls back", (-7,2.5,7), 'Medium', 'Oversold quality'),
 ('CVX', "Chevron RSI 27.", "Oversold bounce", "Oil falls back", (-7,2.5,7), 'Medium', 'Oversold quality'),
 ('COP', "ConocoPhillips +2.9% Thursday, RSI 32.", "Oversold bounce", "Oil falls back", (-9,2.5,9), 'Medium', 'Oversold'),
]
P[('intraday','nrg','US')] = [
 ('LNG', "Index buying at Friday's close (quad witching) before Monday's S&P 500 entry.", "Index add", "Gas price swings", (-2.5,0.3,2.5), 'Medium', 'Index add'),
 ('XOM', "+2.2% Thursday with WTI ~$80.6.", "Oil bid", "Oil reverses", (-2.5,0.1,2.5), 'Medium', 'Bounce'),
 ('CVX', "+2% Thursday; RSI 27.", "Bounce", "Oil reverses", (-2.5,0.1,2.5), 'Medium', 'Bounce'),
 ('SLB', "+3.6% Thursday after -7% in five days (RSI 26).", "Washout bounce", "Oil reverses", (-4,0.1,4), 'Speculative', 'Washout bounce'),
 ('HAL', "+3.5% Thursday (RSI 30).", "Washout bounce", "Oil reverses", (-5,0.1,5), 'Speculative', 'Washout bounce'),
]
P[('swing','nrg','SGX')] = [
 ('RE4.SI', "Geo Energy +8% on 13x volume; Next 50 inclusion Dec 28.", "Index buying", "Gives back after inclusion", (-15,3,18), 'Speculative', 'Index add'),
 ('BN4.SI', "Keppel +0.4% (RSI 47).", "Deal details", "Execution", (-7,3,10), 'Medium', 'Rebound'),
 ('5E2.SI', "Seatrium -3% (RSI 50); oil firmer overnight.", "Orders", "More selling", (-12,4,14), 'Speculative', 'Oversold bounce'),
 ('5LY.SI', "Marco Polo Marine +1% (RSI 53).", "Results detail", "More selling", (-15,2,15), 'Speculative', 'Post-warning'),
 ('5WH.SI', "Rex International: penny stock, no setup.", "None", "Further losses", (-12,-2,8), 'Speculative', 'Avoid'),
]
P[('intraday','nrg','SGX')] = [
 ('RE4.SI', "+8% on 13x volume; index add Dec 28.", "Next session", "Profit-taking", (-6,0,6), 'Speculative', 'Index add'),
 ('5E2.SI', "-3%, worst STI name; WTI +3% overnight.", "Next session: bounce", "Selling resumes", (-4,0.3,4), 'Speculative', 'Bounce watch'),
 ('BN4.SI', "+0.4%.", "Next session", "Trend down", (-2,0.1,2), 'Medium', 'Range'),
 ('5LY.SI', "+1%.", "Next session", "Thin trading", (-5,0,5), 'Speculative', 'Range'),
 ('5WH.SI', "Penny stock in a downtrend; avoid.", "None", "Further losses", (-5,-1,4), 'Speculative', 'Avoid'),
]

IPO_LIST = [
 # sym, name, ipo_date, ipo_price, sector, status
 ('ANT','Anthropic (Nasdaq: ANT; priced $83 vs $70-78 range, +17.1% day one; about +4% Dec 17 per Invezz, reported in talks to buy ~$17B of Nvidia hardware; 303M insider shares unlocked Dec 15, next 303M Jan 5; joins the Nasdaq-100 Dec 21, JPMorgan est. ~$12.7B index buying; not in our price feed)','2026-11-19',83.00,'ai','Listed'),
 ('RGNA','RegenLab USA (Nasdaq; 2.5M shares at $6-8; ~$18M; StoneX; no pricing seen by Dec 18)','2026-12-14',None,'hc','Expected'),
 ('SOUD','Hacker Interstellar (NYSE; $10.50-11.50; range set Dec 10 per StreetAlpha; no date)','2026-12-10',None,'ai','Filed'),
 ('LSTM','Libertystream Infrastructure Partners (Nasdaq; 2.9M shares at $6-8, ~$20M; Lake Street; range set Dec 8; no date)','2026-12-08',None,'pwr','Filed'),
 ('TRCX','Tracx Logis (terms filed: $18-22, 1.0M shares, ~$20M, Nasdaq; not scheduled)','2026-12-07',None,'ai','Filed'),
 ('YHTE','Primagrove ($4-6, 6.3M shares, ~$31.5M; MarketBeat lists it for Dec 21, the only US IPO shown after Dec 18)','2026-12-21',None,'fin','Expected'),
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
 ('KACQ.U','Kartoon Studios Acquisition (SPAC; NYSE; MarketBeat now shows 11.5M units at $10, ~$115M, dated Dec 16; pricing not confirmed)','2026-12-16',10.00,'fin','Expected'),
 ('LIS','LIS Technologies (Nasdaq; 3.1M shares at $5-7, ~$18.6M; MarketBeat date Dec 16; pricing not confirmed)','2026-12-16',None,'pwr','Expected'),
 ('RZRA','Rezera ($11-13 range; ~$200M; postponed Nov 13; StreetAlpha still lists the range)','2026-11-12',None,'hc','Postponed'),
 ('VVVV','vVardis (dental tech; NYSE; priced below range, -8% on day one)','2026-11-13',18.00,'hc','Listed'),
 ('WWB','Windward Bio (Nasdaq; priced at midpoint, +68% on day one)','2026-11-13',17.00,'hc','Listed'),
 ('AGLT','Agility Robotics (merger listing with Churchill Capital XI; holders approved Nov 2; close not confirmed)','2026-11-05',None,'ai','Expected'),
 ('LYCA','Lycia Therapeutics','2026-10-23',18.00,'hc','Listed'),
 ('CTY','City Therapeutics','2026-10-16',18.00,'hc','Listed'),
 ('AMRO','Amaero','2026-10-15',4.25,'ai','Listed'),
 ('IAM','Iambic Therapeutics (+30% Dec 17 to a record, no news found)','2026-10-15',16.00,'hc','Listed'),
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

# Dec 18 run: x.com can't be fetched (robots). LunarCrush's creator page (updated Dec 17 00:00 UTC) lists top posts from Dec 16-17 as truncated snippets;
# trackserenity.com still shows "Updated Dec 6". Dec 7-14 items are from earlier runs (serenitytrades.com / serenitystock.com).
# Summaries are our own words; tickers are the trackers' tags.
X_POSTS = [
 ('2026-12-17','RMBS', "Via tracker (LunarCrush): shares a 'QC exposure' basket of chip and memory names: Rambus plus Taiwan's Nuvoton, eMemory and Winbond."),
 ('2026-12-16','GOOGL', "Via tracker (LunarCrush): notes Google's new cybersecurity-focused model and expects more domain-specific frontier models. His most-engaged post of the week."),
 ('2026-12-16','NVDA', "Via tracker (LunarCrush): calls the market depressing as Nvidia sold off with everything else (the day before its +12% rebound)."),
 ('2026-12-16','AMZN', "Via tracker (LunarCrush): names Amazon his favourite Mag 7 stock because AI and physical AI can cut its operating costs."),
 ('2026-12-14','AGLT IAM', "Via tracker: says the rough market is punishing big order announcements, while Agility Robotics and Iambic have held up."),
 ('2026-12-14','RKLB VSAT', "Via tracker: reacts to Rocket Lab's reported $591M Flatellite order from Viasat."),
 ('2026-12-14','AAOI NVDA LITE COHR', "Via tracker: criticises AAOI's repeated at-the-market share sales and points to how NVDA, LITE and COHR financed growth instead."),
 ('2026-12-14','AXTI COHR AAOI', "Via tracker: argues AXT's substrate demand and pricing can keep rising into 2028; puts it near 14x annualised Q4 earnings."),
 ('2026-12-14','LITE COHR MRVL', "Via tracker: makes the case for Sivers' laser capacity while lasers stay the bottleneck."),
 ('2026-12-14','SNDK TSLA', "Via tracker: expects component bottlenecks for humanoid robots and previews a 2027 research push into robotics and biotech."),
 ('2026-12-12','GOOGL AMZN', "Via tracker: cites Musk on superintelligence by 2028 and expects an era of compute and component shortages."),
 ('2026-12-11','MU', "Via tracker: argues the memory upcycle has more staying power than the market expects."),
 ('2026-12-10','MU', "Via tracker: argues memory prices may stay high longer than the market expects, citing long-term supply deals."),
 ('2026-12-09','AAOI', "Via tracker: summarises AAOI's conference remarks on demand and take-or-pay contracts, and lists what it must deliver for the stock to rise."),
 ('2026-12-09','SPCX AXTI', "Via tracker: cites a Bloomberg report that SpaceX looked at buying ATEX and ties it to his supply-bottleneck thesis."),
 ('2026-12-08','AXTI LITE', "Via tracker: says China's push on high-purity red phosphorus is a new constraint on the InP supply chain."),
]

EVENTS = [
 ('2026-12-16','Macro','S&P +1.2% to ~6,974, Nasdaq +1.5%, Dow +0.4%', "Nov retail sales flat, but the control group rose 0.7% (0.4% expected). Regional banks ended a 12-day losing streak."),
 ('2026-12-16','AI','Chips surge on Trump-Xi "chip cooperation" report; Micron +7.9% on $8.5B Apple deal', "Philadelphia chip index up nearly 7%. Beijing gave no details; no White House account."),
 ('2026-12-16','SGX','STI -0.1% to 4,754.80', "Venture +2.5% top gainer; Sembcorp +1.6%; DBS -0.4%."),
 ('2026-12-17','Macro','S&P +3.19% to 7,196.60, Nasdaq +4.14%, Dow +2.21% (+1,057 pts); VIX 20.4', "All 11 sectors up. Jobless claims 181K. 10-yr ~4.97%. WTI ~$80.6 (+3%) after another tanker loss near Bab al-Mandab; gold ~$3,720; bitcoin ~$45.8K; dollar index -0.5%."),
 ('2026-12-17','AI','Chip index +8.65%: Nvidia +11.75%, AMD +11.6%, Broadcom +7.9%, Micron +7.2%', "Lutnick testified 3+ hours on China chip exports; reports of Anthropic in talks for ~$17B of Nvidia hardware. Robinhood +~10-12% on a bank-charter filing."),
 ('2026-12-17','AI','Micron beats (revenue $63.6B, EPS $39.93) and guides $68B, but falls 4-6% after hours', "Management said export licensing, data-centre financing and weak consumer markets have hit its demand outlook. $36B more buyback; HBM sold out for 2027."),
 ('2026-12-17','SGX','STI -1.4% to 4,687.85, nearly 20% below its September record', "DBS -2% to S$59.56 (first close under S$60 since May), OCBC -2.3%, UOB -2.2%; Seatrium -3%. November exports +28.3% y/y vs 51.1% expected."),
 ('2026-12-18','Macro','Bank of Japan decision (~noon Tokyo); US quad witching', "Previews expected a hike from 1.25% to 1.5%; Ueda speaks after the decision."),
 ('2026-12-21','IPO','Anthropic joins the Nasdaq-100 before the open; Primagrove (YHTE) IPO listed for this date', "JPMorgan estimates ~$12.7B of index buying."),
 ('2026-12-21','Energy','Cheniere joins the S&P 500 before the open', "Roivant also joins."),
 ('2026-12-28','SGX','iEdge Singapore Next 50 changes take effect', "Geo Energy, Bumitama Agri and Hutchison Port Holdings Trust in; CSE Global, UltraGreen.ai and Top Glove out."),
 ('2027-01-05','IPO','Anthropic: next ~303M-share lock-up release', ""),
 ('2027-01-14','AI','TSMC Q4 results; JPMorgan, Citi, Wells Fargo, Morgan Stanley, BlackRock results', ""),
 ('2027-01-27','Macro','Fed meeting', "On Dec 16 FedWatch showed ~80-83% odds of another 25bp hike (Fed funds 4.00-4.25%)."),
]
