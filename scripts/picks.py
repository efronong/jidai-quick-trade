# Analyst picks for 2027-01-01 SGT, run Fri Jan 1 06:11 SGT (snapshot 2026-12-31 21:51 UTC: US = Thu Dec 31 close;
#   SGX = Thu Dec 31 half-day close). Both markets are shut Fri Jan 1; the next session in both is Mon Jan 4.
# Fields: sym, thesis, catalyst, risk, (low, base, high) % expected move, conviction, setup
# Horizons: long = 12 months, swing = ~4 weeks, intraday = next session (US and SGX Mon Jan 4), ipo = 6 months.
# Thu Dec 31 US close (The Company Chronicle, closes from Yahoo Finance): S&P 500 -0.90% to 7,265.61 (fourth straight loss;
#   +6.1% for 2026, 7.1% below its Oct 6 high), Nasdaq -0.96% to 24,493.17 (+5.4% for 2026), Dow -0.88% to 49,520.78 (+3.0%),
#   Russell 2000 -0.90% to 2,621.44. VIX 17.69. 10-yr jumped to 5.21% from 5.06%, 2-yr 4.98%, 30-yr 5.59%.
#   Oil: Brent ~+6% to ~$89.5 and WTI ~+4-6% to ~$80.6 on fears of new US strikes on Iran (Trump told Axios "we haven't made a
#   decision"). A 15% US tariff on refined copper starts Jan 1 (30% from Jan 2028); Comex copper ~+10%, Freeport +12.5%.
#   Tech and industrials led the fall; financials held up best; airlines and cruise lines slid on oil (JetBlue ~-13%).
#   Gold ~+1.5% to ~$3,586; Bitcoin ~$49.4K (+1.2%). Anthropic (ANT, not in our feed) ~-7% intraday ahead of the Jan 5
#   share release (Stocktitan; Motley Fool via Yahoo).
# SGX Thu Dec 31 (half day): STI -0.2% (-11.46) to 4,846.56, +4.3% for 2026. ST Engineering +0.8% to S$9.40 (top STI gainer);
#   DBS -0.1%, UOB -0.4%, OCBC +0.1%. Energy and marine gave back Wednesday's gains. Losers 255, gainers 202; S$793M traded
#   (Business Times and Zhitong via Longbridge). Seoul e-sports firm DRX lodged for a Catalist listing.
# Our feed's biggest moves Thursday: Lycia -8.3%, TRex Bio -8.2%, City Therapeutics -6.4%, Orion180 -5.4%, AXT -5.2%,
#   CoreWeave -4.2%, GE -3.0%, IREN -2.9%, Vistra -2.7%; up: Sea +3.0%, Amaero +2.3%, Grab +2.1%, Chevron +1.2%, Exxon +1.1%.
#   No company news found for the biotech IPO drops; treat as post-IPO volatility.
# Next: China chip export law and US copper tariff take effect Jan 1; first 2027 session Mon Jan 4 (Axiom joins S&P 500;
#   Trinzic starts on NYSE); Anthropic share release Jan 5; jobs report Jan 8; CPI Jan 13; bank and TSMC results from Jan 14.
P = {}

# ---------- AI & chips ----------
P[('long','ai','US')] = [
 ('TSM', "Makes almost every leading AI chip, whoever designs it. ~$339 (-0.6% Thursday, again steadier than the group), 30% off its high at about 14x forward earnings; analysts see ~74% upside.",
  "Q4 results Jan 14", "Taiwan geopolitics; export law pressures allies", (-24,13,36), 'High', 'Core holding'),
 ('AVGO', "Broadcom ~$387 (-1.8%); revenue +97%, 20% off its high, about 13x forward earnings. Custom chips for US clouds, not China.",
  "Custom-chip ramps; Q1 results (Mar)", "Overbought (RSI 75); AI hardware selling", (-25,10,37), 'High', 'Leader, stretched'),
 ('NVDA', "Nvidia ~$135 (-1.3%), 44% off its high at about 8x forward earnings. The export law takes effect today; top-chip China sales stay barred, which is mostly priced in.",
  "CES (Jan); Q4 results Feb 24", "China countermeasures; 10-yr at 5.21% hits high-beta tech", (-36,12,48), 'Medium', 'Cheap leader under a cloud'),
 ('ASML', "Only maker of the most advanced chip-printing machines; -1.0% to ~$1,355, 32% off its high. SK Hynix plans ~$7B of its DUV machines through 2028.",
  "Q4 orders Jan 27", "Lost China orders; Dutch curbs", (-25,9,30), 'Medium', 'Quality, policy risk'),
 ('MU', "Micron -2.6% to ~$680, -12% in five days after target cuts. About 3.3x forward earnings with HBM sold out for 2027; analysts still see ~89% upside.",
  "HBM supply deals; Q2 results (Mar)", "Memory pricing turns; China retaliation", (-45,5,45), 'Medium', 'Cycle leader, targets falling'),
]
P[('long','ai','SGX')] = [
 ('V03.SI', "Venture -0.2% to S$14.64, 22% off its high; net cash, low swings. Analysts see ~28% upside.",
  "FY results Feb 25", "Slow revenue growth (+7%)", (-12,10,24), 'High', 'Steady value'),
 ('5DD.SI', "Micro-Mechanics -2.5% to S$2.38: revenue +45%, 38% off its high.",
  "Q1 FY27 results; chip recovery", "Small and thinly traded", (-24,10,36), 'Medium', 'Growth at a discount'),
 ('558.SI', "UMS +0.6% to S$1.73; revenue +61%, 41% off its high. Parts for chip-equipment makers.",
  "Chip-equipment spending outlook", "China curbs on US equipment", (-32,9,42), 'Medium', 'Equipment supplier'),
 ('E28.SI', "Frencken flat at S$1.72; modules for chip and medical equipment, 51% off its high.",
  "Equipment recovery", "Flat revenue", (-26,9,36), 'Medium', 'Recovery'),
 ('AWX.SI', "AEM -0.4% to S$4.70; 58% off its high. Analyst targets look stale after the Jefferies cut.",
  "Court filings; FY results (Feb)", "Cohu lawsuit; share loss to Advantest", (-45,4,48), 'Speculative', 'Downgraded, legal overhang'),
]
P[('swing','ai','US')] = [
 ('TSM', "TSMC -0.6% (RSI 58), steadiest big chip name again; results Jan 14.", "Q4 results Jan 14", "China retaliation headlines", (-11,3.5,12), 'Medium', 'Pullback in leader'),
 ('ASML', "-1.0% (RSI 61); flat over five days.", "Q4 orders Jan 27", "China curbs", (-12,3,13), 'Medium', 'Relative strength'),
 ('NVDA', "-1.3% (RSI 59); -4.2% in five days.", "CES (Jan)", "Rate fears hit tech", (-15,3,16), 'Medium', 'Range'),
 ('AVGO', "Broadcom +13% in a month; RSI 75 still stretched.", "Deal news", "Overbought; sector selling", (-12,1,10), 'Medium', 'Relative strength, stretched'),
 ('COHR', "Coherent -2.1% to ~$239 (RSI 50); laser supply is tight and optics prices are rising.", "Transceiver price hikes", "Optics selling continues", (-16,3.5,18), 'Speculative', 'Pullback in theme'),
]
P[('swing','ai','SGX')] = [
 ('V03.SI', "Venture -0.2% (RSI 68); low swings.", "Defensive bid", "Profit-taking", (-5,2,7), 'High', 'Defensive'),
 ('5DD.SI', "Micro-Mechanics -2.5% (RSI 52), still +3% in five days.", "Results; chip recovery", "Thin trading", (-8,2.5,10), 'Medium', 'Range'),
 ('558.SI', "UMS +0.6% (RSI 57), +3% in five days.", "Equipment demand", "China curbs", (-11,2.5,11), 'Medium', 'Pullback'),
 ('E28.SI', "Frencken flat (RSI 63), +4.9% in five days.", "Chip rebound", "Flat revenue", (-10,2,10), 'Medium', 'Range'),
 ('MZH.SI', "Nanofilm flat at S$0.735, +5% in five days; 55% off its high.", "Rebound", "Small and thin", (-12,2,12), 'Speculative', 'Rebound'),
]
P[('intraday','ai','US')] = [
 ('TSM', "-0.6%; held up best among big chips.", "First session of 2027 (Mon Jan 4)", "Export-law and China headlines", (-3,0.1,3), 'Medium', 'Range'),
 ('PLTR', "Palantir -1.2% to ~$210, 1% off its record (RSI 80).", "New-year inflows", "Profit-taking", (-3,0,3), 'Medium', 'Trend'),
 ('ANET', "Arista -2.3%, 3% off its high (RSI 81).", "Momentum", "Profit-taking", (-3,0,3), 'Medium', 'Trend'),
 ('NVDA', "-1.3%; first trade under the export law.", "CES run-up", "China countermeasures; higher yields", (-4,0,4), 'Medium', 'Pullback'),
 ('ASML', "-1.0%.", "Dip buying", "China curbs", (-3,0.1,3), 'Medium', 'Range'),
]
P[('intraday','ai','SGX')] = [
 ('V03.SI', "-0.2%; low swings.", "Next session (Mon Jan 4)", "Small range", (-2,0,2), 'Medium', 'Defensive'),
 ('5DD.SI', "-2.5%.", "Next session", "Thin trading", (-3,0,3), 'Medium', 'Range'),
 ('558.SI', "+0.6%.", "Next session: follows US chips (down Thursday)", "China curbs", (-3,-0.2,3), 'Medium', 'Range'),
 ('E28.SI', "Flat.", "Next session", "Small range", (-3,-0.1,3), 'Medium', 'Range'),
 ('AWX.SI', "-0.4%.", "Next session", "Lawsuit headlines", (-5,-0.2,5), 'Speculative', 'Pullback'),
]

# ---------- Health ----------
P[('long','hc','US')] = [
 ('LLY', "Obesity-drug leader: revenue +39%, 8% off its high; -1.0% Thursday to ~$1,327, RSI 33.",
  "Orforglipron launch; Q4 results Feb 3", "Drug-price policy; new rivals", (-16,8,25), 'High', 'Defensive growth'),
 ('VRTX', "Vertex ~$512 (-0.3%): steady growth (+12%), 9% off its high, low swings; about 26x forward earnings.",
  "Pain-drug launch; kidney data", "Valuation", (-14,8,22), 'Medium', 'Steady growth'),
 ('MRK', "Merck ~$137 (+0.1% on a down day), about 15x forward earnings, 12% off its high; analysts see ~18% upside.",
  "Keytruda subcutaneous rollout", "Keytruda patent cliff (2028)", (-14,7,19), 'Medium', 'Value'),
 ('GILD', "Gilead -0.5% to ~$164; about 16x forward earnings after its new FDA approval.",
  "Myeloma cell-therapy launch; Q4 results Feb 9", "Slow uptake; drug-price policy", (-14,7,21), 'Medium', 'New approval'),
 ('MDGL', "Madrigal ~$440 (-0.2%): liver drug Rezdiffra growing fast (revenue +50%); 26% off its high, ~58% analyst upside.",
  "Script data; EU rollout", "Competition from GLP-1 drugs", (-24,14,45), 'Medium', 'Growth'),
]
P[('long','hc','SGX')] = [
 ('Q0F.SI', "IHH runs hospitals across Asia; -1.7% to S$2.26, 26% off its high. Analysts see ~39% upside.", "Q4 results Feb 25", "Currency swings", (-12,10,24), 'Medium', 'Regional leader'),
 ('C2PU.SI', "Parkway Life REIT -1.0% to S$4.04: hospital leases, 5% off its high, lowest swings in the group.", "Dividend; rent reviews", "US 10-yr now 5.21%", (-10,6,15), 'Medium', 'Defensive income'),
 ('H02.SI', "Haw Par (Tiger Balm) about 10x earnings with a large cash and investment pile; +0.1% to S$12.53, 31% off its high.", "Results Feb 25", "Revenue down 8%", (-12,7,17), 'Medium', 'Value'),
 ('BSL.SI', "Raffles Medical +0.6% to S$0.84; 22% off its high.", "Results Feb 22", "Shrinking revenue (-7%)", (-10,7,17), 'Medium', 'Recovery'),
 ('AP4.SI', "Riverstone flat at S$0.74 (RSI 56); new CEO since Dec 1.", "New CEO's plans", "Glove price competition", (-15,8,22), 'Medium', 'Value'),
]
P[('swing','hc','US')] = [
 ('LLY', "Defensive leader, 8% off its high; RSI 33.", "Orforglipron news", "Money returns to chips", (-8,3,10), 'High', 'Oversold quality'),
 ('JNJ', "J&J -0.4% (RSI 49), 10% off its high; low swings.", "Q4 results Jan 26", "Talc litigation", (-6,2.5,7), 'Medium', 'Defensive'),
 ('ABBV', "AbbVie -0.5% (RSI 46), 3% off its high.", "Obesity licence details", "Drug-price policy", (-7,2.5,8), 'Medium', 'Defensive'),
 ('GILD', "Gilead (RSI 41) holding most of its approval gain.", "Launch news", "Gap fades", (-7,2.5,8), 'Medium', 'News momentum'),
 ('INSM', "Sanofi agreed to pay $175 cash; the stock is ~$170.3, a 2.8% gap. Close expected H1 2027.", "Deal approvals", "Deal breaks (falls back toward ~$120)", (-30,1.5,5), 'Medium', 'Merger arbitrage'),
]
P[('intraday','hc','US')] = [
 ('LLY', "-1.0%; low swings (1.1% a day), RSI 33.", "New-year defensive bid", "Small range", (-2,0.2,2), 'High', 'Oversold bounce'),
 ('MRK', "+0.1% on a down day.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'Medium', 'Defensive'),
 ('INSM', "Trades under the $175 cash offer.", "Spread narrows", "Deal risk", (-1,0.1,1), 'High', 'Merger arbitrage'),
 ('JNJ', "-0.4% (RSI 49).", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'Medium', 'Defensive'),
 ('MRNA', "Moderna -1.8% to ~$255 as its patent-win rally cools; the average analyst target sits ~33% below.", "Follow-through", "Profit-taking", (-5,0,5), 'Speculative', 'News momentum, fading'),
]
P[('swing','hc','SGX')] = [
 ('Q0F.SI', "IHH -1.7% (RSI 44).", "Results", "Ringgit swings", (-6,3,9), 'Medium', 'Rebound'),
 ('C2PU.SI', "Parkway Life REIT -1.0% (RSI 74), near its high.", "Defensive bid", "Rates; overbought", (-4,1,5), 'Medium', 'Defensive'),
 ('H02.SI', "Haw Par +0.1% (RSI 54); cash-rich.", "Support", "Low growth", (-5,2,6), 'Medium', 'Value'),
 ('AP4.SI', "Riverstone flat (RSI 56).", "New CEO's plans", "Glove prices", (-7,2.5,8), 'Medium', 'Rebound'),
 ('BSL.SI', "Raffles Medical +0.6% (RSI 64).", "Support", "Low growth", (-5,1.5,5), 'Medium', 'Range'),
]
P[('intraday','hc','SGX')] = [
 ('Q0F.SI', "-1.7%.", "Next session (Mon Jan 4)", "Small range", (-2,0,2), 'Medium', 'Range'),
 ('C2PU.SI', "-1.0%; RSI 74.", "Next session", "Rate worries (US 10-yr 5.21%)", (-1.5,0,1.5), 'Medium', 'Defensive'),
 ('BSL.SI', "+0.6%.", "Next session", "Small range", (-1.5,0,1.5), 'Medium', 'Range'),
 ('AP4.SI', "Flat.", "Next session", "Small range", (-2,0,2), 'Medium', 'Range'),
 ('H02.SI', "+0.1%.", "Next session", "Small range", (-1.5,0,1.5), 'Medium', 'Range'),
]

# ---------- Finance ----------
P[('long','fin','US')] = [
 ('JPM', "Best-run US bank, about 12x forward earnings, 16% off its high (RSI 53); analysts see ~21% upside. -1.0% Thursday as financials held up best.", "Q4 results Jan 14", "10-yr at 5.21%; more Fed hikes", (-16,8,22), 'High', 'Core holding'),
 ('V', "Visa: steady growth (+13%), 3% off its record (-2.0% Thursday on heavy volume). No chip, crypto or China exposure.", "Holiday spending; Q1 results Jan 26", "Card-fee regulation", (-12,6,18), 'High', 'Defensive growth'),
 ('GS', "About 11x forward earnings, 31% off its high; -0.8% Thursday. Leads the big tech IPOs and deals.",
  "Q4 results Jan 19; deal fees", "Market swings hit deals", (-24,9,28), 'Medium', 'Cyclical value'),
 ('SE', "Sea +3.0% on a down day to ~$74.7: revenue +43%, $1B buyback, 48% off its high. ~72% analyst upside.",
  "Q4 results (Mar)", "Credit costs at Monee; competition", (-30,15,50), 'Medium', 'Oversold growth'),
 ('NU', "Nubank -0.6%: revenue +34%, 32% off its high, about 12x forward earnings.", "Q4 results Feb 24", "Brazil credit; strong dollar", (-30,12,45), 'Medium', 'Growth at a discount'),
]
P[('long','fin','SGX')] = [
 ('D05.SI', "DBS -0.1% to S$61.63; RSI 34, 22% off its high, ~24% analyst upside. Selling was about results and deposit costs, not credit.",
  "Q4 results Feb 15; 81-cent quarterly dividend", "Margins keep shrinking; slower loans", (-12,9,18), 'High', 'Income leader on sale'),
 ('O39.SI', "OCBC +0.1% to S$24.89 (RSI 35); the only local bank to beat in Q3 and a 2026 standout per Zhitong.",
  "Q4 results Feb 26", "Margin squeeze", (-11,8,16), 'Medium', 'Income'),
 ('U11.SI', "UOB -0.4% to S$34.17, 24% off its high; cut margin guidance.", "Fee recovery", "More credit provisions", (-12,7,17), 'Medium', 'Oversold income'),
 ('S68.SI', "SGX -0.1% to S$20.66, 19% off its high; volatile markets lift its volumes.", "Monthly volume data", "Valuation (25x earnings)", (-12,8,18), 'Medium', 'Volatility winner'),
 ('AIY.SI', "iFAST -0.1% to S$7.55: fintech platform, revenue +23%, 31% off its high; ~51% analyst upside.", "HK pension business", "Market-driven volumes", (-18,13,36), 'Medium', 'Growth'),
]
P[('swing','fin','US')] = [
 ('JPM', "RSI 53; bank results start Jan 14 and financials were the most resilient sector Thursday.", "Results run-up", "Rates above 5%", (-9,3,9), 'Medium', 'Rebound into results'),
 ('V', "Visa -2.0% on 1.3x normal volume, 3% off its record (RSI 53).", "Q1 results Jan 26", "Broad selling", (-7,2.5,7), 'High', 'Steady'),
 ('MA', "Mastercard -1.9% on 1.4x volume, 3% off its record (RSI 50).", "Q4 results Jan 28", "Broad selling", (-7,2.5,7), 'High', 'Steady'),
 ('GS', "RSI 53 into results.", "Results Jan 19", "Risk-off continues", (-10,3,11), 'Medium', 'Rebound'),
 ('SCHW', "Schwab -1.3%: higher rates lift its interest income; RSI 49, low swings.", "Q4 results Jan 21", "Market swings", (-8,3,9), 'Medium', 'Rate winner'),
]
P[('swing','fin','SGX')] = [
 ('D05.SI', "DBS -0.1% (RSI 34), +1.3% in five days.", "Oversold bounce; dividend support", "Margin worries", (-6,3.5,8), 'High', 'Oversold income'),
 ('O39.SI', "OCBC +0.1% (RSI 35).", "Oversold bounce", "Margin squeeze", (-6,3,8), 'Medium', 'Oversold rebound'),
 ('U11.SI', "UOB -0.4% (RSI 41).", "Rebound", "Further downgrades", (-6,3,8), 'Medium', 'Oversold rebound'),
 ('AIY.SI', "iFAST -0.1%, +3.8% in five days (RSI 66).", "Momentum", "Market-driven volumes", (-8,2.5,11), 'Medium', 'Momentum'),
 ('S68.SI', "SGX -0.1% (RSI 42).", "Volume data", "Valuation", (-6,3,9), 'Medium', 'Rebound'),
]
P[('intraday','fin','US')] = [
 ('JPM', "-1.0%; RSI 53.", "Results run-up", "Rates above 5%", (-2,0.1,2), 'Medium', 'Range'),
 ('V', "-2.0%; low swings.", "Bounce after a heavy-volume dip", "Small range", (-1.5,0.1,1.5), 'High', 'Defensive'),
 ('MA', "-1.9%.", "Bounce after a heavy-volume dip", "Small range", (-1.5,0.1,1.5), 'High', 'Defensive'),
 ('SE', "Sea +3.0% on a down day.", "Follow-through", "Profit-taking", (-3,0.1,3), 'Medium', 'Relative strength'),
 ('COIN', "Coinbase +1.2% as Bitcoin rose ~1.2% to ~$49.4K.", "Crypto bounce", "Bitcoin slides again", (-5,0,5), 'Speculative', 'Bounce'),
]
P[('intraday','fin','SGX')] = [
 ('D05.SI', "-0.1% (RSI 34).", "Next session (Mon Jan 4)", "US banks fell Thursday", (-2,0,2), 'High', 'Range'),
 ('O39.SI', "+0.1%.", "Next session", "Margin worries", (-2,0,2), 'Medium', 'Range'),
 ('U11.SI', "-0.4%.", "Next session", "Margin worries", (-2,0,2), 'Medium', 'Range'),
 ('AIY.SI', "-0.1%.", "Next session", "Profit-taking", (-3,0,3), 'Medium', 'Range'),
 ('S68.SI', "-0.1%.", "Next session", "Small range", (-2,0,2), 'Medium', 'Range'),
]

# IPO tab (6-month view), all markets
P[('ipo','all','US')] = [
 ('SPCX', "SpaceX ~$152 (+0.8% on a down day), 13% above its $135 IPO price, after Wednesday's drop on the report that Anthropic cut off its model access.",
  "Starship progress; data-centre plans", "Valuation (55x); heavy capex; AI-partner news", (-35,7,40), 'Medium', 'Mega-cap IPO'),
 ('ASBH', "American Savings Bank (IPO $16) -0.4% to $17.80; low swings for a new stock, about 10x forward earnings.",
  "Q4 results", "Bank-sector selling", (-14,5,15), 'Medium', 'Steady post-IPO'),
 ('CHYM', "Chime (IPO $27) -0.7% to ~$32.8 (RSI 44), 21% above its IPO price. No chip exposure.",
  "Member growth; Q4 results Feb 24", "Fintech credit cycle", (-22,8,25), 'Medium', 'Steady post-IPO'),
 ('OIG', "Orion180 Insurance (IPO $12) -5.4% to $9.65, now 20% below its IPO price: revenue +58%, about 13x forward earnings.",
  "Q4 results", "Catastrophe losses; small float", (-28,12,40), 'Speculative', 'Below IPO price'),
 ('LYCA', "Lycia Therapeutics (IPO $18) -8.3% to $41.20, still +129% from its IPO and +21% in a month; ~37% analyst upside.",
  "Pipeline updates", "Spike reverses; small float", (-45,0,40), 'Speculative', 'Parabolic, cracking'),
]

# ---------- Power & grid (data-center power) ----------
P[('long','pwr','US')] = [
 ('GEV', "GE Vernova ~$796 (-1.4%): gas turbines and grid gear sold out for years, revenue +27%. 32% off its high; ~38% analyst upside.", "Q4 results Jan 27", "AI-funding doubts; valuation (30x)", (-28,11,38), 'High', 'Quality at a discount'),
 ('VST', "Vistra ~$139 (-2.7%), about 14x forward earnings, 23% off its high.",
  "Amazon/X-Energy project details; power deals", "Project is only a study; power names sold off", (-25,10,33), 'High', 'Value with a catalyst'),
 ('CEG', "Constellation -1.4% to ~$267, still +5% in a month; beat Q3 and raised guidance. 27% off its high.", "New long-term power deals", "Data-centre politics; PJM rules", (-22,9,28), 'Medium', 'Beat and raise'),
 ('PWR', "Quanta builds the grid: revenue +57%, 16% off its high; -1.6% Thursday. Less tied to any one AI customer.", "Utility capex plans", "Valuation (30x)", (-25,8,30), 'Medium', 'Grid builder'),
 ('ETN', "Eaton -2.0% to ~$325: electrical gear for data centres and utilities, 29% off its high; ~35% analyst upside.", "Q4 results Feb 2", "Data-centre orders slowing", (-22,10,28), 'Medium', 'Quality at a discount'),
]
P[('long','pwr','SGX')] = [
 ('U96.SI', "Sembcorp +0.5% to S$6.51 after the JPMorgan upgrade run and a ~S$660M gas-supply deal with Aster Power; about 11x earnings, but RSI 89 and only ~4% below analyst targets.", "New contracts", "Overbought; little upside to targets", (-12,5,15), 'High', 'Upgraded value'),
 ('BN4.SI', "Keppel -0.1% to S$8.84: power, data centres and asset management; 33% off its high. Closed a ~US$940M rig sale.", "M1 deal terms; asset sales", "Execution", (-14,10,25), 'Medium', 'Value'),
 ('DCRU.SI', "Digital Core REIT -1.1% to US$0.435: US data-centre REIT, cheap on earnings; RSI 64.", "Leasing news", "US 10-yr at 5.21%", (-18,9,26), 'Medium', 'Deep value'),
 ('AJBU.SI', "Keppel DC REIT -1.0% to S$2.04: data-centre rents, 15% off its high.", "Results Jan 25; dividend", "Rates", (-10,7,17), 'Medium', 'Income'),
 ('544.SI', "CSE Global flat at S$0.855, +5.6% in five days; electrification and data-centre work, 52% off its high.", "New orders", "Small and volatile", (-30,10,45), 'Speculative', 'Recovery'),
]
P[('swing','pwr','US')] = [
 ('GEV', "-1.4% (RSI 75); held up better than power peers.", "Q4 results Jan 27", "Rally fades", (-13,3.5,14), 'Medium', 'Trend'),
 ('PWR', "Quanta -1.6% (RSI 74).", "Utility capex", "AI hardware selling", (-11,3,12), 'Medium', 'Trend'),
 ('CEG', "Constellation -1.4% (RSI 69), -5% in five days.", "Power deals", "More profit-taking", (-12,2.5,13), 'Medium', 'Pullback in trend'),
 ('NEE', "NextEra -1.1%: lowest swings in the group; RSI 49.", "Q4 results Jan 27", "Rates above 5%", (-6,2,7), 'Medium', 'Defensive'),
 ('TLN', "Talen -0.9% to ~$433 (RSI 87), 3% off its record.", "Power deals", "Overbought; ~7% below analyst targets", (-12,1,12), 'Medium', 'Momentum, stretched'),
]
P[('swing','pwr','SGX')] = [
 ('BN4.SI', "Keppel -0.1% (RSI 69).", "Deal details; asset sales", "Execution", (-7,2.5,10), 'Medium', 'Trend'),
 ('AJBU.SI', "Keppel DC REIT -1.0% (RSI 62).", "Results Jan 25", "Rates", (-5,1.5,6), 'Medium', 'Range'),
 ('544.SI', "CSE Global flat, +5.6% in five days.", "New orders", "Thin trading", (-15,2,14), 'Speculative', 'Breakout try'),
 ('DCRU.SI', "Digital Core REIT -1.1% (RSI 64).", "Support", "US rates", (-9,1.5,8), 'Medium', 'Range'),
 ('U96.SI', "Sembcorp +0.5% (RSI 89), +18% in a month.", "Contract news", "Profit-taking", (-6,0.5,6), 'Medium', 'Overbought'),
]
P[('intraday','pwr','US')] = [
 ('GEV', "-1.4%, best of the big AI-power names again.", "Dip buying", "AI hardware selling", (-3,0.1,3), 'Medium', 'Range'),
 ('NEE', "-1.1%; low swings (RSI 49).", "Defensive bid", "Rates (10-yr 5.21%)", (-1.5,0.1,1.5), 'Medium', 'Defensive'),
 ('PWR', "Quanta -1.6%.", "Dip buying", "AI hardware selling", (-3,0.1,3), 'Medium', 'Range'),
 ('CEG', "-1.4%.", "Bounce try", "More profit-taking", (-3.5,0,3.5), 'Medium', 'Pullback'),
 ('VST', "-2.7%.", "Bounce try", "More profit-taking", (-3.5,0,3.5), 'Medium', 'Pullback'),
]
P[('intraday','pwr','SGX')] = [
 ('BN4.SI', "-0.1%.", "Next session (Mon Jan 4)", "Small range", (-2,0,2), 'Medium', 'Range'),
 ('AJBU.SI', "-1.0%.", "Next session", "Rate worries for REITs", (-1.2,0,1.2), 'Medium', 'Range'),
 ('U96.SI', "+0.5%; RSI 89.", "Next session", "Overbought", (-2,0,2), 'Medium', 'Cooling'),
 ('DCRU.SI', "-1.1%.", "Next session", "Thin trading", (-2.5,0,2.5), 'Medium', 'Range'),
 ('544.SI', "Flat.", "Next session", "Thin trading", (-4,0,4), 'Speculative', 'Range'),
]

# ---------- Defence & industrials ----------
P[('long','def','US')] = [
 ('RTX', "RTX ~$208 (-0.8%): missiles and engines, revenue +11%, steady; 8% off its high. Iran tension keeps air-defence demand high.", "Q4 results Jan 26", "Engine issues; tensions ease", (-12,9,23), 'High', 'Core defence'),
 ('GE', "GE Aerospace -3.0% to ~$341 as the oil spike hit airlines: jet-engine services boom, revenue +16%, 11% off its high.", "Q4 results Jan 21", "Valuation (36x); airlines cut flying if oil stays high", (-17,10,26), 'High', 'Quality on a dip'),
 ('HWM', "Howmet ~$239 (-2.6%): jet-engine parts, revenue +29%; 18% off its high.", "Aerospace build rates", "Valuation (36x)", (-20,11,30), 'Medium', 'Growth at a discount'),
 ('LHX', "L3Harris: space and missile sensors, 28% off its high; -1.0% Thursday (RSI 61).", "Golden Dome contracts", "Budget fights", (-15,11,28), 'Medium', 'Value'),
 ('AVAV', "AeroVironment -1.0%, -7.3% in five days, but +24% in a month after a beat and raise (backlog $2.0B); still 68% off its high.", "Drone and counter-drone orders", "Volatile (8% daily swings)", (-32,10,42), 'Speculative', 'Turnaround confirmed'),
]
P[('long','def','SGX')] = [
 ('S63.SI', "ST Engineering +0.8% to S$9.40, top STI gainer on the last day of 2026: record S$37.7B order book, revenue +11%; 18% off its high.", "Contract wins; FY results Feb 26", "Valuation (24x)", (-12,12,26), 'High', 'Quality on a dip'),
 ('BS6.SI', "Yangzijiang Shipbuilding -0.4% to S$4.61, about 7.8x earnings, revenue +36%; a 2026 standout, 12% off its high.", "New ship orders", "US port fees on Chinese ships", (-18,12,30), 'Medium', 'Value with momentum'),
 ('S59.SI', "SIA Engineering -1.4% to S$2.82: aircraft maintenance, 24% off its high.", "Air travel", "Revenue falling (-11%); oil spike hits airlines", (-10,8,22), 'Medium', 'Recovery'),
 ('C52.SI', "ComfortDelGro -0.8% to S$1.25, about 14x earnings.", "Overseas contracts", "Slow growth; fuel costs", (-10,7,16), 'Medium', 'Steady'),
 ('H22.SI', "Hong Leong Asia -1.0% to S$1.92 after its iEdge Next 50 add: engines and building materials at about 7.9x earnings, 50% off its high.", "Results (Feb); index buying", "China demand", (-28,14,50), 'Speculative', 'Deep value'),
]
P[('swing','def','US')] = [
 ('LMT', "Lockheed -1.0%, +1.2% in five days (RSI 55).", "Defence budget; Iran tension", "Money rotates to tech", (-6,2,7), 'Medium', 'Rotation into defence'),
 ('GD', "General Dynamics -0.7%, 4% off its high (RSI 54).", "Defence budget; Q4 results Jan 27", "Money rotates to tech", (-6,2.5,8), 'Medium', 'Trend'),
 ('NOC', "Northrop -0.3% (RSI 57), +1.3% in five days.", "Golden Dome; B-21", "Budget fights", (-7,2.5,8), 'Medium', 'Rotation into defence'),
 ('RTX', "RTX -0.8% (RSI 55), low swings.", "Air-defence orders", "Money rotates to tech", (-6,2,7), 'Medium', 'Steady'),
 ('HII', "Huntington Ingalls -1.1% (RSI 59), 30% off its high; Navy shipbuilder.", "Shipbuilding budget", "Yard delays", (-8,2.5,9), 'Medium', 'Rebound'),
]
P[('swing','def','SGX')] = [
 ('S63.SI', "ST Engineering +0.8% (RSI 64).", "Contract wins", "Holder selling", (-6,3.5,10), 'Medium', 'Trend'),
 ('BS6.SI', "Yangzijiang -0.4% (RSI 67).", "Orders", "Profit-taking; trade fees", (-8,2.5,10), 'Medium', 'Momentum'),
 ('H22.SI', "Hong Leong Asia +4.4% in five days on its index add (RSI 83).", "Index buying", "Gives back after inclusion", (-12,1,14), 'Speculative', 'Index add'),
 ('S59.SI', "SIA Engineering -1.4% (RSI 69).", "Air travel", "Oil spike hits airlines", (-6,1,7), 'Medium', 'Cooling'),
 ('C52.SI', "ComfortDelGro -0.8% (RSI 56), +3.3% in five days.", "Rebound", "Slow growth", (-6,2,6), 'Medium', 'Range'),
]
P[('intraday','def','US')] = [
 ('RTX', "-0.8%; low swings.", "Defensive bid; Iran headlines", "Small range", (-1.5,0.1,1.5), 'High', 'Defensive'),
 ('NOC', "-0.3%, best of the primes.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'Medium', 'Defensive'),
 ('GD', "-0.7%; low swings.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'Medium', 'Defensive'),
 ('LMT', "-1.0%.", "Iran headlines", "Small range", (-1.5,0.1,1.5), 'Medium', 'Defensive'),
 ('GE', "-3.0% on the oil spike.", "Bounce try", "Oil keeps rising", (-3,0.1,3), 'Medium', 'Pullback'),
]
P[('intraday','def','SGX')] = [
 ('S63.SI', "+0.8%, top STI gainer.", "Next session (Mon Jan 4)", "Small range", (-2,0,2), 'Medium', 'Momentum'),
 ('BS6.SI', "-0.4%.", "Next session", "Profit-taking", (-2.5,0,2.5), 'Medium', 'Range'),
 ('H22.SI', "-1.0%.", "Next session", "Sell-the-news", (-3,0,3), 'Speculative', 'Index add'),
 ('S59.SI', "-1.4%.", "Next session", "Oil weighs on airlines", (-1.5,0,1.5), 'Medium', 'Range'),
 ('C52.SI', "-0.8%.", "Next session", "Small range", (-2,0,2), 'Medium', 'Range'),
]

# ---------- Energy (oil and gas) ----------
P[('long','nrg','US')] = [
 ('XOM', "Exxon ~$164 (+1.1%) as Brent jumped ~6% on Iran-strike fears; about 13x forward earnings, 13% off its high.", "Buybacks; Q4 results Jan 29", "Oil falls back if Iran tension eases", (-17,7,20), 'High', 'Core energy'),
 ('CVX', "Chevron +1.2% to ~$216, +3.5% in five days: revenue +35%, 8% off its high.", "Q4 results Jan 29; buybacks", "Oil falls back", (-18,7,22), 'Medium', 'Core energy'),
 ('EOG', "EOG -0.1% even as oil jumped: about 9x forward earnings, revenue +43%, 10% off its high.", "Buybacks", "Oil price drop", (-20,7,22), 'Medium', 'Value'),
 ('LNG', "Cheniere: US gas exports on long contracts, so less tied to crude; -1.8% Thursday, 6% off its high.", "New export capacity", "Gas price swings", (-15,7,20), 'Medium', 'Steady'),
 ('FANG', "Diamondback -0.1%: low-cost Permian producer at about 8.4x forward earnings; ~33% analyst upside.", "Buybacks", "Oil price drop", (-24,8,30), 'Speculative', 'Value, oil-sensitive'),
]
P[('long','nrg','SGX')] = [
 ('5E2.SI', "Seatrium -0.6% to S$1.56 as energy and marine gave back some gains, still +29% in a month after its >S$3B LNG barge contract; CGS target S$1.80. 37% off its high.", "Contract execution (build from Q1 2027); more orders", "Gap fades; long build to Q4 2029", (-22,10,32), 'Medium', 'New order, recovery'),
 ('BN4.SI', "Keppel: energy infrastructure, data centres and asset management; 33% off its high, -0.1% Thursday.", "Asset sales; M1 deal terms", "Execution", (-13,10,22), 'Medium', 'Value'),
 ('RE4.SI', "Geo Energy -1.1% to S$0.44, -4.3% in five days since its index add. About 7x forward earnings.", "Firm coal prices", "Indonesian policy risk; volatile", (-35,6,40), 'Speculative', 'Index add fading'),
 ('5LY.SI', "Marco Polo Marine flat at S$0.104 after its profit warning.", "FY results", "Profit falling; thin trading", (-30,3,30), 'Speculative', 'Broken growth'),
 ('5WH.SI', "Rex International +2.3% to S$0.045 with oil; -77% from its high. No setup.", "Oil price", "Further losses", (-32,-5,22), 'Speculative', 'Avoid'),
]
P[('swing','nrg','US')] = [
 ('COP', "ConocoPhillips +0.7%, +3.0% in five days (RSI 57).", "Oil bid on Iran risk", "Oil falls back", (-9,2.5,10), 'Medium', 'Momentum'),
 ('XOM', "Exxon +1.1% on 1.7x volume (RSI 54).", "Oil bid", "Oil falls back", (-7,2.5,8), 'Medium', 'Quality'),
 ('OXY', "Occidental +0.6% (RSI 52), 20% off its high; ~31% analyst upside.", "Oil bid", "Oil falls back", (-9,2.5,10), 'Medium', 'Rebound'),
 ('PSX', "Phillips 66 +0.1% to ~$260 (RSI 64): refiner, revenue +46%.", "Refining margins", "Dearer crude squeezes margins", (-8,1.5,8), 'Medium', 'Momentum'),
 ('LNG', "Cheniere -1.8% (RSI 43); gas exports, less tied to crude.", "Export capacity news", "Gas price swings", (-7,2.5,8), 'Medium', 'Steady'),
]
P[('intraday','nrg','US')] = [
 ('XOM', "+1.1% as oil jumped.", "Iran headlines", "Oil reverses", (-2,0.1,2), 'Medium', 'Relative strength'),
 ('CVX', "+1.2%.", "Iran headlines", "Oil reverses", (-2,0.1,2), 'Medium', 'Relative strength'),
 ('COP', "+0.7%.", "Oil bid", "Oil reverses", (-2.5,0,2.5), 'Medium', 'Range'),
 ('OXY', "+0.6%.", "Oil bid", "Oil reverses", (-2.5,0,2.5), 'Medium', 'Range'),
 ('LNG', "-1.8%.", "Bounce try", "Gas swings", (-2,0,2), 'Medium', 'Range'),
]
P[('swing','nrg','SGX')] = [
 ('5E2.SI', "Seatrium -0.6% after its contract jump (RSI 76), +29% in a month.", "Broker upgrades; more orders", "Gap fills", (-12,2,13), 'Speculative', 'News gap'),
 ('BN4.SI', "Keppel -0.1% (RSI 69).", "Deal details", "Execution", (-7,2.5,10), 'Medium', 'Trend'),
 ('RE4.SI', "Geo Energy -1.1% as index buying faded.", "Coal prices", "More selling", (-15,1,16), 'Speculative', 'Post-index fade'),
 ('5LY.SI', "Marco Polo Marine flat (RSI 67).", "Results detail", "More selling", (-15,2,15), 'Speculative', 'Post-warning'),
 ('5WH.SI', "Rex International: penny stock in a downtrend.", "Oil price", "Further losses", (-12,-2,8), 'Speculative', 'Avoid'),
]
P[('intraday','nrg','SGX')] = [
 ('5E2.SI', "-0.6%; giving back part of Wednesday's gap.", "Next session (Mon Jan 4)", "Profit-taking after the gap", (-5,0,5), 'Speculative', 'News gap'),
 ('BN4.SI', "-0.1%.", "Next session", "Small range", (-2,0,2), 'Medium', 'Range'),
 ('RE4.SI', "-1.1%.", "Next session: bounce try", "Selling continues", (-6,0,6), 'Speculative', 'Pullback'),
 ('5LY.SI', "Flat.", "Next session", "Thin trading", (-5,0,5), 'Speculative', 'Range'),
 ('5WH.SI', "+2.3% with oil; penny stock in a downtrend.", "Oil price", "Further losses", (-5,-1,4), 'Speculative', 'Avoid'),
]

IPO_LIST = [
 # sym, name, ipo_date, ipo_price, sector, status
 # Renaissance calendar (stored Dec 30): no US IPOs set to price this week or in the coming weeks; blogs resume first week of Jan.
 ('OURA','Oura (smart rings; filed ~$2.1B IPO; Goldman; filed Dec 30 per Renaissance; no terms)','2026-12-30',None,'hc','Filed'),
 ('ADMI','A.D.A.M. Innovations (health care; ~$15M; Maxim; filed Dec 29 per Renaissance)','2026-12-29',None,'hc','Filed'),
 ('SRSPU','Siris Performance (SPAC; ~$150M; TD Cowen; filed Dec 29 per Renaissance)','2026-12-29',None,'fin','Filed'),
 ('KTC','KTC Group Holdings (SGX Mainboard; civil engineering; 116M shares at S$0.53, ~S$61.5M; retail offer Dec 30-Jan 8; lists Jan 12; ticker not shown; per IPOX)','2027-01-12',0.53,'def','Expected'),
 ('AXM','Axiom Solutions International (Flex data-centre infrastructure spin-off; Nasdaq; distribution expected Jan 4; joins the S&P 500 Jan 4; not an IPO, per IPOX)','2027-01-04',None,'pwr','Expected'),
 ('TZIC','Trinzic (KBR Mission Technology Solutions spin-off; NYSE; 1 share per 2 KBR shares; expected Jan 4; not an IPO, per IPOX)','2027-01-04',None,'def','Expected'),
 ('CTABU','ClearThink 2 Acquisition (SPAC; ~$150M; Lucid Capital Markets; filed Dec 28 per Renaissance)','2026-12-28',None,'fin','Filed'),
 ('SOTERIA','Soteria Battery Innovation Group (battery safety tech; filed for ~$18M IPO per Renaissance Dec 29; no ticker yet)','2026-12-29',None,'pwr','Filed'),
 ('FORP','Forest One Network (tech; ~$30M; Kingswood; filed Dec 23 per Renaissance)','2026-12-23',None,'ai','Filed'),
 ('RIGP','ReadySpaces (real estate; ~$100M; Siebert; filed Dec 23 per Renaissance)','2026-12-23',None,'fin','Filed'),
 ('ANT','Anthropic (Nasdaq: ANT; priced $83 vs $70-78 range; record close $155.07 Dec 18; ~$142, -7% intraday Dec 31 per Stocktitan; up to ~303M shares can be sold from Jan 5, then Jan 19 and Feb 2, per 24/7 Wall St.; not in our price feed)','2026-11-19',83.00,'ai','Listed'),
 ('LIS','LIS Technologies (Nasdaq; priced Dec 17 at $6, mid-range, ~$19M; +17.2% day one; +25% on Dec 24 after an NRC filing exemption, per StockTitan; not in our price feed)','2026-12-17',6.00,'pwr','Listed'),
 ('FFM','Fairmount Biotech Opportunities (stock-only SPAC; 7.5M shares at $10, ~$75M; Jefferies; trading from Dec 18 per IPOScoop)','2026-12-18',10.00,'hc','Listed'),
 ('LARSU','Laris Growth Acquisition (SPAC; 15M units at $10, ~$150M; BTIG; trading from Dec 18 per IPOScoop)','2026-12-18',10.00,'fin','Listed'),
 ('FFGG','FF Global Holdings (Nasdaq; $4-6; range set Dec 23 per StreetAlpha; no date)','2026-12-23',None,'fin','Filed'),
 ('YHTE','Primagrove ($4-6, 6.3M shares, ~$31.5M; MarketBeat dated Dec 21; pricing not confirmed)','2026-12-21',None,'fin','Expected'),
 ('KACQ.U','Kartoon Studios Acquisition (SPAC; NYSE; priced $115M IPO at $10 a unit, per Renaissance Dec 16)','2026-12-16',10.00,'fin','Listed'),
 ('RGNA','RegenLab USA (Nasdaq; 2.5M shares at $6-8; ~$18M; StoneX; dropped from MarketBeat and IPOScoop calendars)','2026-12-14',None,'hc','Expected'),
 ('JUDYU','Judys Acquisition (SPAC; ~$105M; tech, health and logistics; Arc Group Securities; filed week of Dec 7 per Renaissance)','2026-12-11',None,'fin','Filed'),
 ('MW','Tailored Brands (~$500M; refreshed filing with updated financials, per Renaissance Dec 11)','2026-12-11',None,'fin','Filed'),
 ('DDR','Artios Pharma (UK oncology biotech; filed ~$100M Nasdaq IPO; Jefferies; per Renaissance Dec 18; no terms)','2026-12-18',None,'hc','Filed'),
 ('DIAG','Diagonal Therapeutics (filed ~$100M IPO; JP Morgan; per Renaissance Dec 18; no terms)','2026-12-18',None,'hc','Filed'),
 ('SOUD','Hacker Interstellar (NYSE; $10.50-11.50; range set Dec 10 per StreetAlpha; no date)','2026-12-10',None,'ai','Filed'),
 ('LSTM','LibertyStream Infrastructure Partners (lithium extraction tech; $20M Nasdaq uplisting at a ~$95M market cap; 2.9M shares at $6-8; Lake Street; no date)','2026-12-08',None,'pwr','Filed'),
 ('KATX','KAT Construction Services (NYSE American; 3.0M shares at $5-7, ~$18M; range set Dec 2 per StreetAlpha; no date)','2026-12-02',None,'def','Filed'),
 ('ALZZ','ALGOBIZZ (Nasdaq; $4-6; range set Nov 25 per StreetAlpha; no date)','2026-11-25',None,'ai','Filed'),
 ('VME','VME Companies (Nasdaq; 4.0M shares at $4-5, ~$18M; Kingswood; range set Nov 10 per StreetAlpha; no date)','2026-11-10',None,'def','Filed'),
 ('TRCX','Tracx Logis (terms filed: $18-22, 1.0M shares, ~$20M, Nasdaq; MarketBeat date Dec 7; not confirmed priced)','2026-12-07',None,'ai','Filed'),
 ('RACV','Research Alliance Corp. V (SPAC; $10; Leerink; +3% day one, $10.42 on Dec 9)','2026-12-02',10.00,'hc','Listed'),
 ('FBLL','Football Manager SPAC (units at $10; ~$80M; Nasdaq; flat day one)','2026-12-04',10.00,'fin','Listed'),
 ('SBE','SB Energy (AI infrastructure; ~$5B on Nasdaq; filed, no terms; still on file into 2027 per Renaissance)','2026-12-15',None,'pwr','Filed'),
 ('AGKO','Aggreko (power for AI infrastructure; ~$1.5B on NYSE; filed, no terms)','2026-12-15',None,'pwr','Filed'),
 ('WELA','Wella (beauty; ~$500M on NYSE; filed, no terms)','2026-12-15',None,'hc','Filed'),
 ('TFP','TFP Group (specialty insurance MGA; ~$350M on NYSE; filed, no terms)','2026-12-15',None,'fin','Filed'),
 ('MDRN','Modern Mining Technology (NYSE American; filed Dec 15-22 per StreetAlpha; no terms)','2026-12-22',None,'nrg','Filed'),
 ('BLSR','BluGlass (Nasdaq; laser maker; filed Dec 15-22 per StreetAlpha; no terms)','2026-12-22',None,'ai','Filed'),
 ('DODC','DayOne Data Centers (delayed on AI-buildout concerns; reportedly looking to early 2027 per Renaissance)','2027-01-15',None,'ai','Postponed'),
 ('NSCL','Nscale (IPO delayed to 2027 per Reuters; West Virginia build paused Dec 10, restart aimed for Q1 2027)','2027-01-15',None,'ai','Postponed'),
 ('ABGC','American Barrick Gold (Barrick gold carve-out; ~$6B on NYSE; still on file into 2027 per Renaissance, not launched)','2026-12-01',None,'nrg','Filed'),
 ('CORE','Core Specialty (specialty P&C insurer; ~$250M on NYSE; not launched)','2026-12-01',None,'fin','Filed'),
 ('RZRA','Rezera ($11-13 range, 16.7M shares, ~$200M; Jefferies/TD Cowen; postponed Nov 13; StreetAlpha still lists it as expected)','2026-11-12',None,'hc','Postponed'),
 ('VVVV','vVardis (dental tech; NYSE; priced below range, -8% on day one)','2026-11-13',18.00,'hc','Listed'),
 ('WWB','Windward Bio (Nasdaq; priced at midpoint, +68% on day one)','2026-11-13',17.00,'hc','Listed'),
 ('AGLT','Agility Robotics (merger listing with Churchill Capital XI; holders approved Nov 2; close not confirmed)','2026-11-05',None,'ai','Expected'),
 ('LYCA','Lycia Therapeutics (-8.3% Dec 31, 12% off its high)','2026-10-23',18.00,'hc','Listed'),
 ('CTY','City Therapeutics (-6.4% Dec 31 after +7.6% Dec 30)','2026-10-16',18.00,'hc','Listed'),
 ('AMRO','Amaero','2026-10-15',4.25,'ai','Listed'),
 ('IAM','Iambic Therapeutics (-2.2% Dec 31 after -12.5% Dec 30; no news found)','2026-10-15',16.00,'hc','Listed'),
 ('RTSN','Retension Pharmaceuticals','2026-10-09',12.00,'hc','Listed'),
 ('TRXB','TRex Bio (-8.2% Dec 31 after -10.9% Dec 30; -16.5% in five days)','2026-10-09',14.00,'hc','Listed'),
 ('ACCV','Accelevation Holdings (-3.3% Dec 31; -9.7% in five days)','2026-09-30',18.00,'ai','Listed'),
 ('ADRX','ADARx Pharmaceuticals (-3.8% Dec 31; -13.9% in five days)','2026-09-25',17.00,'hc','Listed'),
 ('ETRA','Electra Therapeutics (-0.3% Dec 31; -7.8% in five days)','2026-09-18',15.00,'hc','Listed'),
 ('OIG','Orion180 Insurance Group (-5.4% Dec 31; 20% below IPO price)','2026-09-18',12.00,'fin','Listed'),
 ('ASBH','American Savings Bank','2026-09-16',16.00,'fin','Listed'),
 ('SPCX','SpaceX (+0.8% Dec 31 after -3.2% Dec 30 on the Anthropic report)','2026-06-12',135.00,'ai','Listed'),
 ('KLAR','Klarna','2025-09-10',40.00,'fin','Listed'),
 ('FIG','Figma','2025-07-31',33.00,'ai','Listed'),
 ('CHYM','Chime','2025-06-12',27.00,'fin','Listed'),
 ('CRCL','Circle','2025-06-05',31.00,'fin','Listed'),
 ('CRWV','CoreWeave','2025-03-28',40.00,'ai','Listed'),
]

SERENITY = {'NVDA','SPCX','AXTI','LITE','COHR','NBIS','MU','AVGO','AAOI','AEHR','GLW','SNDK','POET','IREN','TSEM','MRVL','AMD','ARM','INTC','TSM','CRDO','CRWV','ORCL','HOOD'}

# Jan 1 run: x.com can't be fetched. trackserenity.com, semiconstocks.com and serenitystock.com could not be read this run
# (fetch refused); texxr.com's copy is stale (newest post Mar 2026). No newer posts found; list unchanged from the Dec 31 run.
# Summaries are our own words; tickers are the tracker's tags. Dates are UTC.
X_POSTS = [
 ('2026-12-29','SIVE COHR TSEM AXTI', "Via tracker (trackserenity): asked for his runner-up optical picks, ranks Sivers first, then Coherent, then Tower; honourable mentions for AXT, Soitec and IQE. Says markets underrate photonics growth."),
 ('2026-12-29','SIVE AAOI POET STM', "Via tracker (trackserenity): calls Sivers his favourite optical stock for 2027, citing laser shortages and demand growth; says it is not advice."),
 ('2026-12-29','S', "Via tracker (trackserenity): notes Sherritt rose about 92% in one day on Cuba regime-change bets; in a reply says he holds no position, sees high risk and is only sharing thoughts."),
 ('2026-12-28','AAOI AVGO COHR LITE MRVL SIVE', "Via tracker (trackserenity): cites a Shanghai Securities News report of 800G and 1.6T optical transceiver price hikes and points to Marvell and Broadcom chips and lasers as bottlenecks."),
 ('2026-12-28','CVX XOM MTZ NCLH', "Via tracker (trackserenity): a 'thought exercise, not advice' on which listed companies could gain if US pressure leads to regime change in Cuba; tags include Chevron, Exxon, MasTec and Norwegian Cruise. Earlier posts read the Havana strike as part of a wider regime-change push."),
 ('2026-12-27','COHR SIVE STM', "Via tracker (trackserenity): says Western laser supply is tight through 2028 and a filing shows CW laser chips in short supply, which he sees as bullish for merchant laser makers such as Sivers."),
 ('2026-12-25','KLIN', "Via tracker (trackserenity): flags a take-private offer for Klingelnberg at CHF 12.50, far below its 2018 IPO price, and links it to humanoid-robot gear suppliers; calls the price disappointing."),
 ('2026-12-23','NVDA QCOM', "Via tracker (trackserenity): argues MediaTek was Nvidia's route into edge AI, which could pressure Qualcomm in robotics and edge markets; says he owns neither."),
 ('2026-12-23','AXTI COHR LITE', "Via tracker (trackserenity): restates the indium-phosphide substrate bottleneck behind AXT and says the chip-export bill and possible Chinese countermeasures add supply risk for COHR and LITE."),
 ('2026-12-22','NVDA', "Via tracker (trackserenity): says Ibiden's substrate capacity is reportedly near sold out to about 2035, and argues upstream supply chains matter more than total AI capex."),
]

EVENTS = [
 ('2026-12-30','Macro','S&P -0.84% to 7,331.42, Nasdaq -0.83%, Dow -0.98% (investingLive)', "Third straight loss; all 11 S&P sectors fell. FOMC minutes: almost all officials expect further hikes; a couple said hikes above 25bp could become appropriate (investingLive; Yahoo/Reuters). Crude -2.3% on a 4.96M-barrel EIA build."),
 ('2026-12-30','AI','Nvidia -2.5% to -3%; SK Hynix plans ~$7B of ASML DUV machines', "Bloomberg via Yahoo. SpaceX -3% after the NYT said Anthropic cut off its model access."),
 ('2026-12-30','SGX','STI -0.24% to ~4,858; Seatrium +9.8% on a >S$3B LNG barge contract', "Two process barges for the Amigo LNG project in Mexico (build from Q1 2027, delivery Q4 2029); CGS upgraded to Add, target S$1.80 (Business Times via KuCoin; Zhitong)."),
 ('2026-12-31','Macro','S&P -0.90% to 7,265.61, Nasdaq -0.96% to 24,493.17, Dow -0.88% to 49,520.78; 2026: S&P +6.1%, Nasdaq +5.4%, Dow +3.0% (Company Chronicle)', "Fourth straight loss; tech and industrials led, financials held up best. 10-yr jumped to 5.21% from 5.06%, 2-yr 4.98%. VIX 17.69. Brent ~+6% to ~$89.5 on fears of new US strikes on Iran (Trump: \"we haven't made a decision\"). Gold ~+1.5%; Bitcoin ~$49.4K. Airlines and cruise lines slid (JetBlue ~-13%)."),
 ('2026-12-31','Energy','US 15% tariff on refined copper from Jan 1 (30% from 2028); Comex copper ~+10%', "Freeport +12.5%, Southern Copper +4.5% (Stocktitan; Motley Fool via Yahoo). Ores and concentrates excluded."),
 ('2026-12-31','SGX','STI -0.2% to 4,846.56 in a half-day session; +4.3% for 2026', "ST Engineering +0.8% to S$9.40 (top gainer); DBS -0.1%, UOB -0.4%, OCBC +0.1%; energy and marine gave back gains. Losers 255, gainers 202. DRX (Seoul e-sports) lodged for Catalist, the sixth Catalist lodgement since Dec 22 (Business Times; Zhitong via Longbridge)."),
 ('2027-01-01','AI','Export Controls Modernization Act takes effect', "Bars licences for top AI chips (B200/B300) to China; Commerce has 60 days to set remote-GPU rules. China has threatened countermeasures; Reuters reported it is weighing rare-earth export limits (StockAnalysis; StockTwits)."),
 ('2027-01-01','Macro',"New Year's Day: US and SGX markets closed", "Next session in both markets Mon Jan 4."),
 ('2027-01-04','Macro','First trading day of 2027; Axiom (Flex spin-off) joins the S&P 500; Trinzic (KBR spin-off) starts on NYSE', "IonQ joins the S&P MidCap 400 (Motley Fool; IPOX)."),
 ('2027-01-05','IPO','Anthropic: up to ~303M more shares can be sold', "Further releases Jan 19 and Feb 2 (24/7 Wall St.). Also Jan 5: US JOLTS job openings."),
 ('2027-01-08','Macro','US December jobs report', ""),
 ('2027-01-10','Macro',"China's suspension of its Oct 2025 rare-earth export controls runs to this date", "The trade truce itself runs to Jul 10, 2027; watch for any Chinese response to the export law."),
 ('2027-01-12','IPO','KTC Group Holdings lists on SGX Mainboard (S$0.53 a share, ~S$61.5M)', "Retail offer Dec 30-Jan 8 (IPOX)."),
 ('2027-01-13','Macro','US December CPI', ""),
 ('2027-01-14','AI','TSMC Q4 results; JPMorgan, Citi, Wells Fargo, Morgan Stanley, BlackRock results', ""),
 ('2027-01-27','Macro','Fed decision (Jan 26-27 meeting)', "~85% odds of a 25bp hike to 4.25-4.50% before the Dec 30 minutes (investingLive; CME FedWatch via IG); no updated odds found after Thursday's yield jump."),
]
