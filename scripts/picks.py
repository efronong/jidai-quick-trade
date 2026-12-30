# Analyst picks for 2026-12-31 SGT, run Thu Dec 31 06:11 SGT (snapshot 2026-12-30 20:09 UTC: US = Wed Dec 30 at ~3:09pm ET,
# about an hour before the close; SGX = Wed Dec 30 close). Feed prices for US names are therefore late-session, not closes.
# Fields: sym, thesis, catalyst, risk, (low, base, high) % expected move, conviction, setup
# Horizons: long = 12 months, swing = ~4 weeks, intraday = next session (US Thu Dec 31; SGX Thu Dec 31, last session of 2026),
#   ipo = 6 months.
# Wed Dec 30 US close (investingLive; Yahoo Finance): S&P 500 -0.84% to 7,331.42 (third straight loss), Nasdaq -0.83% to 24,729.82,
#   Dow -0.98% to 49,967.99 (back below 50,000), Russell 2000 about -1.5%. All 11 S&P sectors fell. FOMC minutes (Dec 8-9 meeting):
#   almost all officials expect further hikes; most see inflation progress stalled; a couple wanted 50bp in December and a couple said
#   hikes larger than 25bp could become appropriate (investingLive; Yahoo/Reuters). Jan 27 hike odds ~85% before the minutes.
#   10-yr ~5.06%, 2-yr ~4.85%, 30-yr ~5.48%. Crude -2.3% to ~$77 after a 4.96M-barrel EIA build; Brent near $87. Dollar index ~106.9.
#   VIX ~16.9 (+8.6%). Bitcoin ~$48.2K. Gold -0.5%.
#   Stock news (Yahoo): SpaceX -3% after the NYT reported Anthropic cut off its model access; SK Hynix plans ~$7B of ASML DUV
#   machines; an unconfirmed Korean report says Apple will pay Samsung ~30% more for memory; cybersecurity names rose. IonQ +5.8%
#   ahead of its Jan 4 S&P MidCap 400 add (Motley Fool). Grab hit a 12-month low at $2.61 (Motley Fool).
# SGX Wed Dec 30: STI -0.24% to 4,877.56 (Business Upturn). Seatrium +9.8% to S$1.57 at the close (our feed: S$1.58, +10.5%) after
#   a >S$3B contract from LNG Alliance for two process barges of the Amigo LNG project in Mexico (6 Mtpa; build from Q1 2027,
#   delivery Q4 2029); CGS International upgraded it to Add, target S$1.80 (Business Times via KuCoin; BBRW).
# Our feed's biggest moves Wednesday: Iambic -12.5%, TRex Bio -10.9%, Electra -10.2%, ADARx -9.5%, Accelevation -8.8%,
#   IREN -7.7%, City Therapeutics +7.6%, Seatrium +10.5%; Oklo -5.7%, CoreWeave -5.8%, Nuscale -5.5%. No news found for the
#   biotech IPO drops; treat as post-IPO volatility. Constellation -3.8%, Vistra -3.5% led power lower.
# Next: US open Thu Dec 31; US and SGX closed Fri Jan 1; export law takes effect Jan 1; Axiom (Flex spin-off) joins the S&P 500 Jan 4.
P = {}

# ---------- AI & chips ----------
P[('long','ai','US')] = [
 ('TSM', "Makes almost every leading AI chip, whoever designs it. ~$340 (-0.7% Wednesday, held up better than the group), 30% off its high at about 15x forward earnings; analysts see ~74% upside.",
  "Q4 results Jan 14", "Taiwan geopolitics; export law pressures allies", (-24,13,36), 'High', 'Core holding'),
 ('AVGO', "Broadcom ~$392 (-1.6%); revenue +97%, 19% off its high, about 13x forward earnings. The Information says it financed Oracle's $15.7B chip deal; custom chips for US clouds, not China.",
  "Custom-chip ramps; Q1 results (Mar)", "Very overbought (RSI 80); AI hardware selling", (-25,10,37), 'High', 'Leader, stretched'),
 ('NVDA', "Nvidia ~$136 (-3.2%), 43% off its high at about 8x forward earnings. The export law takes effect Jan 1; top-chip China sales stay barred, which is mostly priced in.",
  "CES (Jan); Q4 results Feb 24", "China retaliation; more rate hikes hit high-beta tech", (-36,12,48), 'Medium', 'Cheap leader under a cloud'),
 ('ASML', "Only maker of the most advanced chip-printing machines; -0.9% to ~$1,362. SK Hynix plans ~$7B of its DUV machines through 2028 (Bloomberg via Yahoo).",
  "Q4 orders Jan 27", "Lost China orders; Dutch curbs", (-25,9,30), 'Medium', 'Quality, policy risk'),
 ('MU', "Micron -2.4% to ~$696, -10% in five days after target cuts. About 3.4x forward earnings with HBM sold out for 2027; an unconfirmed report of Samsung winning higher Apple memory prices is a mixed signal.",
  "HBM supply deals; Q2 results (Mar)", "Memory pricing turns; CXMT gains share", (-45,6,45), 'Medium', 'Cycle leader, targets falling'),
]
P[('long','ai','SGX')] = [
 ('V03.SI', "Venture -0.3% to S$14.67, 21% off its high; net cash, low swings. Analysts see ~28% upside.",
  "FY results (Feb)", "Slow revenue growth (+7%)", (-12,10,24), 'High', 'Steady value'),
 ('5DD.SI', "Micro-Mechanics +0.4% to S$2.44: revenue +45%, 37% off its high.",
  "Q1 FY27 results; chip recovery", "Small and thinly traded", (-24,10,36), 'Medium', 'Growth at a discount'),
 ('558.SI', "UMS flat at S$1.72; revenue +61%, 42% off its high. Parts for chip-equipment makers; SK Hynix's ASML order is a good sign for equipment demand.",
  "Chip-equipment spending outlook", "China sales curbs on US equipment", (-32,9,42), 'Medium', 'Equipment supplier'),
 ('E28.SI', "Frencken flat at S$1.72; modules for chip and medical equipment, 51% off its high.",
  "Equipment recovery", "Flat revenue", (-26,9,36), 'Medium', 'Recovery'),
 ('AWX.SI', "AEM -0.6% to S$4.75; 58% off its high. Analyst targets look stale after the Jefferies cut.",
  "Court filings; FY results (Feb)", "Cohu lawsuit; share loss to Advantest", (-45,4,48), 'Speculative', 'Downgraded, legal overhang'),
]
P[('swing','ai','US')] = [
 ('TSM', "TSMC -0.7% (RSI 49), the steadiest big chip name Wednesday; results Jan 14.", "Q4 results Jan 14", "China retaliation headlines", (-11,3.5,12), 'Medium', 'Pullback in leader'),
 ('ASML', "-0.9% (RSI 55); SK Hynix order news.", "Q4 orders Jan 27", "China curbs", (-12,3,13), 'Medium', 'Relative strength'),
 ('NVDA', "-3.2% (RSI 52); flat over five days.", "CES (Jan)", "Rate-hike fears hit tech", (-15,3,16), 'Medium', 'Range'),
 ('AVGO', "Broadcom +21% in a month; RSI 80 is stretched.", "Deal news", "Overbought; sector selling", (-12,1,10), 'Medium', 'Relative strength, stretched'),
 ('COHR', "Coherent -2.4% to ~$242 (RSI 51); laser supply is tight and optics prices are rising.", "Transceiver price hikes", "Optics selling continues", (-16,3.5,18), 'Speculative', 'Pullback in theme'),
]
P[('swing','ai','SGX')] = [
 ('V03.SI', "Venture -0.3% (RSI 63); low swings.", "Defensive bid", "Profit-taking", (-5,2,7), 'High', 'Defensive'),
 ('5DD.SI', "Micro-Mechanics +0.4% (RSI 57).", "Results; chip recovery", "Thin trading", (-8,2.5,10), 'Medium', 'Range'),
 ('558.SI', "UMS flat (RSI 54), +4.3% in five days.", "Equipment demand", "China curbs", (-11,2.5,11), 'Medium', 'Pullback'),
 ('E28.SI', "Frencken flat (RSI 62), +6.2% in five days.", "Chip rebound", "Flat revenue", (-10,2,10), 'Medium', 'Range'),
 ('MZH.SI', "Nanofilm flat at S$0.735, +6.5% in five days; 55% off its high.", "Rebound", "Small and thin", (-12,2,12), 'Speculative', 'Rebound'),
]
P[('intraday','ai','US')] = [
 ('TSM', "-0.7%; held up best among big chips.", "Year-end dip buying", "Export headlines", (-3,0.1,3), 'Medium', 'Range'),
 ('PLTR', "Palantir +0.6% to a record ~$210 (RSI 71) on a down day.", "Momentum", "Profit-taking", (-3,0.1,3), 'Medium', 'Trend'),
 ('ANET', "Arista -0.2%, 1% off its high (RSI 78).", "Momentum", "Profit-taking", (-3,0.1,3), 'Medium', 'Trend'),
 ('NVDA', "-3.2%, worse than the market.", "Bounce try", "Rate-hike worries; export law Jan 1", (-4,0,4), 'Medium', 'Pullback'),
 ('ASML', "-0.9%.", "Dip buying", "China curbs", (-3,0.1,3), 'Medium', 'Range'),
]
P[('intraday','ai','SGX')] = [
 ('V03.SI', "-0.3%; low swings.", "Next session (Thu, last of 2026)", "Small range", (-2,0,2), 'Medium', 'Defensive'),
 ('5DD.SI', "+0.4%.", "Next session", "Thin trading", (-3,0,3), 'Medium', 'Range'),
 ('558.SI', "Flat.", "Next session: follows US chips (down Wednesday)", "China curbs", (-3,-0.2,3), 'Medium', 'Range'),
 ('E28.SI', "Flat.", "Next session", "Small range", (-3,-0.1,3), 'Medium', 'Range'),
 ('AWX.SI', "-0.6%.", "Next session", "Lawsuit headlines", (-5,-0.2,5), 'Speculative', 'Pullback'),
]

# ---------- Health ----------
P[('long','hc','US')] = [
 ('LLY', "Obesity-drug leader: revenue +39%, 7% off its high; -0.8% Wednesday to ~$1,339, RSI 28.",
  "Orforglipron launch; Q4 results (Feb)", "Drug-price policy; new rivals", (-16,8,25), 'High', 'Defensive growth'),
 ('VRTX', "Vertex ~$514 (-1.5%): steady growth (+12%), 9% off its high, low swings; about 26x forward earnings.",
  "Pain-drug launch; kidney data", "Valuation", (-14,8,22), 'Medium', 'Steady growth'),
 ('MRK', "Merck ~$137 (-0.6%), about 15x forward earnings, 12% off its high; analysts see ~18% upside.",
  "Keytruda subcutaneous rollout", "Keytruda patent cliff (2028)", (-14,7,19), 'Medium', 'Value'),
 ('GILD', "Gilead -0.8% to ~$165; about 16x forward earnings after its new FDA approval.",
  "Myeloma cell-therapy launch; Q4 results (Feb)", "Slow uptake; drug-price policy", (-14,7,21), 'Medium', 'New approval'),
 ('MDGL', "Madrigal ~$434 (-2.4%): liver drug Rezdiffra growing fast (revenue +50%); 27% off its high, ~60% analyst upside.",
  "Script data; EU rollout", "Competition from GLP-1 drugs", (-24,14,45), 'Medium', 'Growth'),
]
P[('long','hc','SGX')] = [
 ('Q0F.SI', "IHH runs hospitals across Asia; flat at S$2.30, 25% off its high. Analysts see ~37% upside.", "Q4 results (Feb)", "Currency swings", (-12,10,24), 'Medium', 'Regional leader'),
 ('C2PU.SI', "Parkway Life REIT +0.2% to S$4.09: hospital leases, 4% off its high, lowest swings in the group.", "Dividend; rent reviews", "US 10-yr above 5%", (-10,6,15), 'Medium', 'Defensive income'),
 ('H02.SI', "Haw Par (Tiger Balm) about 10x earnings with a large cash and investment pile; -0.7% to S$12.51, 32% off its high.", "Results (Feb)", "Revenue down 8%", (-12,7,17), 'Medium', 'Value'),
 ('BSL.SI', "Raffles Medical -1.8% to S$0.84; 22% off its high.", "Results (Feb)", "Shrinking revenue (-7%)", (-10,7,17), 'Medium', 'Recovery'),
 ('AP4.SI', "Riverstone -0.7% to S$0.74 (RSI 52); new CEO since Dec 1.", "New CEO's plans", "Glove price competition", (-15,8,22), 'Medium', 'Value'),
]
P[('swing','hc','US')] = [
 ('LLY', "Defensive leader, 7% off its high; RSI 28.", "Orforglipron news", "Money returns to chips", (-8,3,10), 'High', 'Oversold quality'),
 ('JNJ', "J&J -0.7% (RSI 34), 10% off its high; low swings.", "Q4 results Jan 26", "Talc litigation", (-6,2.5,7), 'Medium', 'Oversold defensive'),
 ('ABBV', "AbbVie -0.9% (RSI 51), 3% off its high.", "Obesity licence details", "Drug-price policy", (-7,2.5,8), 'Medium', 'Defensive'),
 ('GILD', "Gilead (RSI 40) holding most of its approval gain.", "Launch news", "Gap fades", (-7,2.5,8), 'Medium', 'News momentum'),
 ('INSM', "Sanofi agreed to pay $175 cash; the stock is ~$170.2, a 2.8% gap. Close expected H1 2027.", "Deal approvals", "Deal breaks (falls back toward ~$120)", (-30,1.5,5), 'Medium', 'Merger arbitrage'),
]
P[('intraday','hc','US')] = [
 ('MRNA', "Moderna +2.9% to ~$258 on a down day, extending its patent-win rally; the average analyst target sits ~34% below.", "Follow-through", "Profit-taking; Arbutus seeks review", (-5,0,5), 'Speculative', 'News momentum'),
 ('LLY', "-0.8%; low swings (1.2% a day), RSI 28.", "Defensive bid", "Small range", (-2,0.2,2), 'High', 'Oversold bounce'),
 ('INSM', "Trades under the $175 cash offer.", "Spread narrows", "Deal risk", (-1,0.1,1), 'High', 'Merger arbitrage'),
 ('JNJ', "-0.7% (RSI 34).", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'Medium', 'Oversold defensive'),
 ('ABBV', "-0.9%.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'Medium', 'Defensive'),
]
P[('swing','hc','SGX')] = [
 ('Q0F.SI', "IHH flat (RSI 46), +3.1% in five days.", "Results", "Ringgit swings", (-6,3,9), 'Medium', 'Rebound'),
 ('C2PU.SI', "Parkway Life REIT (RSI 81), near its high.", "Defensive bid", "Rates; overbought", (-4,1,5), 'Medium', 'Defensive'),
 ('H02.SI', "Haw Par -0.7% (RSI 52); cash-rich.", "Support", "Low growth", (-5,2,6), 'Medium', 'Value'),
 ('AP4.SI', "Riverstone -0.7% (RSI 52).", "New CEO's plans", "Glove prices", (-7,2.5,8), 'Medium', 'Rebound'),
 ('BSL.SI', "Raffles Medical -1.8% (RSI 62).", "Support", "Low growth", (-5,1.5,5), 'Medium', 'Range'),
]
P[('intraday','hc','SGX')] = [
 ('Q0F.SI', "Flat.", "Next session (Thu, last of 2026)", "Small range", (-2,0,2), 'Medium', 'Range'),
 ('C2PU.SI', "+0.2%; RSI 81.", "Next session", "Rate worries (US 10-yr ~5.06%)", (-1.5,0,1.5), 'Medium', 'Defensive'),
 ('BSL.SI', "-1.8%.", "Next session", "Small range", (-1.5,0,1.5), 'Medium', 'Range'),
 ('AP4.SI', "-0.7%.", "Next session", "Small range", (-2,0,2), 'Medium', 'Range'),
 ('H02.SI', "-0.7%.", "Next session", "Small range", (-1.5,0,1.5), 'Medium', 'Range'),
]

# ---------- Finance ----------
P[('long','fin','US')] = [
 ('JPM', "Best-run US bank, about 12x forward earnings, 16% off its high (RSI 45); analysts see ~20% upside. -1.1% Wednesday.", "Q4 results Jan 14", "10-yr above 5%; more Fed hikes", (-16,8,22), 'High', 'Core holding'),
 ('V', "Visa: steady growth (+13%), 1% off its record (-0.9% Wednesday). No chip, crypto or China exposure.", "Holiday spending", "Card-fee regulation", (-12,6,18), 'High', 'Defensive growth'),
 ('GS', "About 11x forward earnings, 31% off its high; -1.7% Wednesday. Leads the big tech IPOs and deals.",
  "Q4 results Jan 19; deal fees", "Market swings hit deals", (-24,9,28), 'Medium', 'Cyclical value'),
 ('SE', "Sea: revenue +43%, $1B buyback; -2.1% Wednesday, 49% off its high. ~77% analyst upside.",
  "Q4 results (Mar)", "Credit costs at Monee; competition", (-30,15,50), 'Medium', 'Oversold growth'),
 ('NU', "Nubank -2% Wednesday: revenue +34%, 32% off its high, about 12x forward earnings.", "Q4 results (Feb)", "Brazil credit; strong dollar (DXY ~107)", (-30,12,45), 'Medium', 'Growth at a discount'),
]
P[('long','fin','SGX')] = [
 ('D05.SI', "DBS -0.4% to S$61.92; RSI 34, 21% off its high, ~24% analyst upside. Selling was about results and deposit costs, not credit.",
  "Q4 results (Feb); 81-cent quarterly dividend", "Margins keep shrinking; slower loans", (-12,9,18), 'High', 'Income leader on sale'),
 ('O39.SI', "OCBC -0.6% to S$25.01 (RSI 36); the only local bank to beat in Q3.",
  "Q4 results (Feb)", "Margin squeeze", (-11,8,16), 'Medium', 'Income'),
 ('U11.SI', "UOB -0.8% to S$34.29, 24% off its high; cut margin guidance.", "Fee recovery", "More credit provisions", (-12,7,17), 'Medium', 'Oversold income'),
 ('S68.SI', "SGX -0.7% to S$20.68, 19% off its high; volatile markets lift its volumes.", "Monthly volume data", "Valuation (25x earnings)", (-12,8,18), 'Medium', 'Volatility winner'),
 ('AIY.SI', "iFAST -0.9% to S$7.57: fintech platform, revenue +23%, 31% off its high; ~50% analyst upside.", "HK pension business", "Market-driven volumes", (-18,13,36), 'Medium', 'Growth'),
]
P[('swing','fin','US')] = [
 ('V', "Visa -0.9%, 1% off its record (RSI 53).", "Holiday spending data", "Broad selling", (-7,2.5,7), 'High', 'Steady'),
 ('MA', "Mastercard -1%, 1% off its record (RSI 50).", "Holiday spending data", "Broad selling", (-7,2.5,7), 'High', 'Steady'),
 ('JPM', "RSI 45; bank results start Jan 14.", "Results run-up", "Rates above 5%", (-9,3,9), 'Medium', 'Rebound into results'),
 ('GS', "RSI 44 into results.", "Results Jan 19", "Risk-off continues", (-10,3,11), 'Medium', 'Rebound'),
 ('SCHW', "Schwab -1.5%: higher rates lift its interest income; RSI 50, low swings.", "Monthly client metrics", "Market swings", (-8,3,9), 'Medium', 'Rate winner'),
]
P[('swing','fin','SGX')] = [
 ('D05.SI', "DBS -0.4% (RSI 34), +2.4% in five days.", "Oversold bounce; dividend support", "Margin worries", (-6,3.5,8), 'High', 'Oversold income'),
 ('O39.SI', "OCBC -0.6% (RSI 36).", "Oversold bounce", "Margin squeeze", (-6,3,8), 'Medium', 'Oversold rebound'),
 ('U11.SI', "UOB -0.8% (RSI 42).", "Rebound", "Further downgrades", (-6,3,8), 'Medium', 'Oversold rebound'),
 ('AIY.SI', "iFAST -0.9%, +5.3% in five days (RSI 66).", "Momentum", "Market-driven volumes", (-8,2.5,11), 'Medium', 'Momentum'),
 ('S68.SI', "SGX -0.7% (RSI 44).", "Volume data", "Valuation", (-6,3,9), 'Medium', 'Rebound'),
]
P[('intraday','fin','US')] = [
 ('V', "-0.9%; low swings.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'High', 'Defensive'),
 ('MA', "-1%.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'High', 'Defensive'),
 ('JPM', "-1.1%; RSI 45.", "Results run-up", "Rates above 5%", (-2,0.1,2), 'Medium', 'Range'),
 ('CHYM', "Chime +1.8% on a down day (RSI 29).", "Oversold bounce", "Fintech credit worries", (-3,0.1,3), 'Medium', 'Oversold bounce'),
 ('COIN', "Coinbase -3.7% to ~$93 even as Bitcoin edged up (~$48.2K).", "Crypto bounce", "Bitcoin slides again", (-5,0,5), 'Speculative', 'Pullback'),
]
P[('intraday','fin','SGX')] = [
 ('D05.SI', "-0.4% (RSI 34).", "Next session (Thu, last of 2026)", "US banks fell Wednesday", (-2,0,2), 'High', 'Range'),
 ('O39.SI', "-0.6%.", "Next session", "Margin worries", (-2,0,2), 'Medium', 'Range'),
 ('U11.SI', "-0.8%.", "Next session", "Margin worries", (-2,0,2), 'Medium', 'Range'),
 ('AIY.SI', "-0.9%.", "Next session", "Profit-taking", (-3,0,3), 'Medium', 'Range'),
 ('S68.SI', "-0.7%.", "Next session", "Small range", (-2,0,2), 'Medium', 'Range'),
]

# IPO tab (6-month view), all markets
P[('ipo','all','US')] = [
 ('SPCX', "SpaceX ~$150 (-3.2%) after the NYT reported Anthropic cut off its access to Anthropic models (Yahoo); still 11% above its $135 IPO price.",
  "Starship progress; data-centre plans", "Valuation (45x); heavy capex; AI-partner news", (-35,7,40), 'Medium', 'Mega-cap IPO'),
 ('ASBH', "American Savings Bank (IPO $16) -1.7% to $17.98; low swings for a new stock, about 10x forward earnings.",
  "Q4 results", "Bank-sector selling", (-14,5,15), 'Medium', 'Steady post-IPO'),
 ('CHYM', "Chime (IPO $27) +1.8% to ~$32.8 on a down day (RSI 29), 22% above its IPO price. No chip exposure.",
  "Member growth; Q4 results (Feb)", "Fintech credit cycle", (-22,8,25), 'Medium', 'Oversold post-IPO'),
 ('OIG', "Orion180 Insurance (IPO $12) -1.7% to $10.22: revenue +58%, about 14x forward earnings.",
  "Q4 results", "Catastrophe losses; small float", (-25,12,38), 'Medium', 'Below IPO price'),
 ('LYCA', "Lycia Therapeutics (IPO $18) -2.1% to $45.02, 4% off its high and +30% in a month; ~25% analyst upside left.",
  "Pipeline updates", "Spike reverses; small float", (-45,0,40), 'Speculative', 'Parabolic'),
]

# ---------- Power & grid (data-center power) ----------
P[('long','pwr','US')] = [
 ('GEV', "GE Vernova ~$798 (-1.4%): gas turbines and grid gear sold out for years, revenue +27%. 32% off its high; ~38% analyst upside.", "Q4 results Jan 27", "AI-funding doubts; valuation (30x)", (-28,11,38), 'High', 'Quality at a discount'),
 ('VST', "Vistra ~$142 (-3.5%), about 15x forward earnings, 21% off its high.",
  "Amazon/X-Energy project details; power deals", "Project is only a study; power names sold off", (-25,10,33), 'High', 'Value with a catalyst'),
 ('CEG', "Constellation -3.8% to ~$268, still +12% in a month; beat Q3 and raised guidance. 27% off its high.", "New long-term power deals", "Data-centre politics; PJM rules", (-22,9,28), 'Medium', 'Beat and raise'),
 ('PWR', "Quanta builds the grid: revenue +57%, 16% off its high; -0.9% Wednesday. Less tied to any one AI customer.", "Utility capex plans", "Valuation (30x)", (-25,8,30), 'Medium', 'Grid builder'),
 ('ETN', "Eaton -1.1% to ~$329: electrical gear for data centres and utilities, 28% off its high; ~33% analyst upside.", "Q4 results (Feb)", "Data-centre orders slowing", (-22,10,28), 'Medium', 'Quality at a discount'),
]
P[('long','pwr','SGX')] = [
 ('U96.SI', "Sembcorp -0.2% to S$6.47 after the JPMorgan upgrade run; about 10x earnings, but RSI 88 and only ~5% below analyst targets.", "New contracts", "Overbought; little upside to targets", (-12,5,15), 'High', 'Upgraded value'),
 ('BN4.SI', "Keppel +0.2% to S$8.90: power, data centres and asset management; 32% off its high.", "M1 deal terms; asset sales", "Execution", (-14,10,25), 'Medium', 'Value'),
 ('DCRU.SI', "Digital Core REIT -2.3% to US$0.435: US data-centre REIT, cheap on earnings; RSI 64.", "Leasing news", "US 10-yr above 5%", (-18,9,26), 'Medium', 'Deep value'),
 ('AJBU.SI', "Keppel DC REIT flat at S$2.08: data-centre rents, 13% off its high.", "Dividend", "Rates", (-10,7,17), 'Medium', 'Income'),
 ('544.SI', "CSE Global flat at S$0.855, +7.5% in five days; electrification and data-centre work, 52% off its high.", "New orders", "Small and volatile", (-30,10,45), 'Speculative', 'Recovery'),
]
P[('swing','pwr','US')] = [
 ('GEV', "-1.4% (RSI 61); held up better than power peers.", "Q4 results Jan 27", "Rally fades", (-13,3.5,14), 'Medium', 'Trend'),
 ('PWR', "Quanta -0.9% (RSI 57), +11% in a month.", "Utility capex", "AI hardware selling", (-11,3,12), 'Medium', 'Trend'),
 ('CEG', "Constellation -3.8% (RSI 64), +12% in a month.", "Power deals", "More profit-taking", (-12,2.5,13), 'Medium', 'Pullback in trend'),
 ('TLN', "Talen -2.5% to ~$434 (RSI 73), 2% off its record.", "Power deals", "Overbought; ~7% below analyst targets", (-12,1.5,12), 'Medium', 'Momentum, stretched'),
 ('NEE', "NextEra -1.3%: lowest swings in the group; RSI 42.", "Defensive rotation", "Rates above 5%", (-6,2,7), 'Medium', 'Defensive'),
]
P[('swing','pwr','SGX')] = [
 ('BN4.SI', "Keppel +0.2% (RSI 73).", "Deal details; asset sales", "Execution; overbought", (-7,2.5,10), 'Medium', 'Trend'),
 ('AJBU.SI', "Keppel DC REIT flat (RSI 68).", "Dividend support", "Rates", (-5,1.5,6), 'Medium', 'Range'),
 ('544.SI', "CSE Global flat, +7.5% in five days.", "New orders", "Thin trading", (-15,2,14), 'Speculative', 'Breakout try'),
 ('DCRU.SI', "Digital Core REIT -2.3% (RSI 64).", "Support", "US rates", (-9,1.5,8), 'Medium', 'Range'),
 ('U96.SI', "Sembcorp -0.2% (RSI 88) after the upgrade run.", "Contract news", "Profit-taking", (-6,0.5,6), 'Medium', 'Overbought'),
]
P[('intraday','pwr','US')] = [
 ('GEV', "-1.4%, best of the big AI-power names.", "Dip buying", "AI hardware selling", (-3,0.1,3), 'Medium', 'Range'),
 ('PWR', "Quanta -0.9%.", "Dip buying", "AI hardware selling", (-3,0.1,3), 'Medium', 'Range'),
 ('NEE', "-1.3%; low swings (RSI 42).", "Defensive bid", "Rates", (-1.5,0.1,1.5), 'Medium', 'Defensive'),
 ('CEG', "-3.8%.", "Bounce try", "More profit-taking", (-3.5,0,3.5), 'Medium', 'Pullback'),
 ('VST', "-3.5%.", "Bounce try", "More profit-taking", (-3.5,0,3.5), 'Medium', 'Pullback'),
]
P[('intraday','pwr','SGX')] = [
 ('BN4.SI', "+0.2%.", "Next session (Thu, last of 2026)", "Small range", (-2,0,2), 'Medium', 'Range'),
 ('AJBU.SI', "Flat.", "Next session", "Rate worries for REITs", (-1.2,0,1.2), 'Medium', 'Range'),
 ('U96.SI', "-0.2%; RSI 88.", "Next session", "Overbought", (-2,0,2), 'Medium', 'Cooling'),
 ('DCRU.SI', "-2.3%.", "Next session", "Thin trading", (-2.5,0,2.5), 'Medium', 'Range'),
 ('544.SI', "Flat.", "Next session", "Thin trading", (-4,0,4), 'Speculative', 'Range'),
]

# ---------- Defence & industrials ----------
P[('long','def','US')] = [
 ('GE', "GE Aerospace ~$350 (-1.3%): jet-engine services boom, revenue +16%, 8% off its high.", "Q4 results Jan 21", "Valuation (37x)", (-16,10,26), 'High', 'Quality'),
 ('RTX', "RTX ~$208 (-0.6%): missiles and engines, revenue +11%, steady; 8% off its high. Mideast and Cuba tension keep air-defence demand high.", "Q4 results Jan 26", "Engine issues; tensions ease", (-12,9,23), 'High', 'Core defence'),
 ('HWM', "Howmet ~$246 (-0.9%): jet-engine parts, revenue +29%; 16% off its high, +11% in a month.", "Aerospace build rates", "Valuation (37x)", (-20,11,30), 'Medium', 'Growth at a discount'),
 ('LHX', "L3Harris: space and missile sensors, 28% off its high; +0.1% Wednesday on a down day (RSI 65).", "Golden Dome contracts", "Budget fights", (-15,11,28), 'Medium', 'Value'),
 ('AVAV', "AeroVironment -0.4%, -8.3% in five days, but +27% in a month after a beat and raise (backlog $2.0B); still 68% off its high.", "Drone and counter-drone orders", "Volatile (8% daily swings)", (-32,10,42), 'Speculative', 'Turnaround confirmed'),
]
P[('long','def','SGX')] = [
 ('S63.SI', "ST Engineering -0.9% to S$9.33: record S$37.7B order book, revenue +11%; 19% off its high.", "Contract wins; FY results (Feb)", "Valuation (24x)", (-12,12,26), 'High', 'Quality on a dip'),
 ('BS6.SI', "Yangzijiang Shipbuilding +0.4% to S$4.63, about 7.8x earnings, revenue +36%; RSI 70, 12% off its high.", "New ship orders", "US port fees on Chinese ships", (-18,12,30), 'Medium', 'Value with momentum'),
 ('S59.SI', "SIA Engineering +0.4% to S$2.86: aircraft maintenance, 23% off its high.", "Air travel", "Revenue falling (-11%); RSI 85", (-10,9,24), 'Medium', 'Recovery'),
 ('C52.SI', "ComfortDelGro +0.8% to S$1.26, about 14x earnings.", "Overseas contracts", "Slow growth", (-10,7,16), 'Medium', 'Steady'),
 ('H22.SI', "Hong Leong Asia +0.5% to S$1.95, +7.2% in five days since its iEdge Next 50 add: engines and building materials at about 7.9x earnings, 50% off its high.", "Results (Feb); index buying", "China demand", (-28,14,50), 'Speculative', 'Deep value'),
]
P[('swing','def','US')] = [
 ('LMT', "Lockheed +0.6% on a down day, +2.7% in five days (RSI 55).", "Defence budget", "Money rotates to tech", (-6,2,7), 'Medium', 'Rotation into defence'),
 ('GD', "General Dynamics +0.1%, 4% off its high (RSI 51).", "Defence budget; jet deliveries", "Money rotates to tech", (-6,2.5,8), 'Medium', 'Trend'),
 ('NOC', "Northrop +0.3% (RSI 57).", "Golden Dome; B-21", "Budget fights", (-7,2.5,8), 'Medium', 'Rotation into defence'),
 ('RTX', "RTX -0.6% (RSI 53), low swings.", "Air-defence orders", "Money rotates to tech", (-6,2,7), 'Medium', 'Steady'),
 ('HII', "Huntington Ingalls -0.7% (RSI 62), 29% off its high; Navy shipbuilder.", "Shipbuilding budget", "Yard delays", (-8,2.5,9), 'Medium', 'Rebound'),
]
P[('swing','def','SGX')] = [
 ('S63.SI', "ST Engineering -0.9% (RSI 63).", "Contract wins", "Holder selling", (-6,3.5,10), 'Medium', 'Trend'),
 ('BS6.SI', "Yangzijiang +0.4% (RSI 70).", "Orders", "Profit-taking; trade fees", (-8,2.5,10), 'Medium', 'Momentum'),
 ('H22.SI', "Hong Leong Asia +7.2% in five days on its index add (RSI 79).", "Index buying", "Gives back after inclusion", (-12,1.5,14), 'Speculative', 'Index add'),
 ('S59.SI', "SIA Engineering +0.4% (RSI 85).", "Air travel", "Overbought", (-6,1,7), 'Medium', 'Overbought'),
 ('C52.SI', "ComfortDelGro +0.8% (RSI 58), +5% in five days.", "Rebound", "Slow growth", (-6,2,6), 'Medium', 'Range'),
]
P[('intraday','def','US')] = [
 ('LMT', "Lockheed +0.6% on a down day.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'Medium', 'Defensive'),
 ('NOC', "+0.3%.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'Medium', 'Defensive'),
 ('GD', "+0.1%; low swings.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'Medium', 'Defensive'),
 ('AXON', "Axon +0.5% on a down day, +18% in a month.", "Momentum", "Profit-taking", (-3,0.1,3), 'Medium', 'Momentum'),
 ('RTX', "-0.6%; low swings.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'High', 'Defensive'),
]
P[('intraday','def','SGX')] = [
 ('S63.SI', "-0.9%.", "Next session (Thu, last of 2026)", "Small range", (-2,0,2), 'Medium', 'Range'),
 ('BS6.SI', "+0.4%.", "Next session", "Profit-taking", (-2.5,0,2.5), 'Medium', 'Momentum'),
 ('H22.SI', "+0.5%.", "Next session", "Sell-the-news", (-3,0,3), 'Speculative', 'Index add'),
 ('S59.SI', "+0.4%; RSI 85.", "Next session", "Overbought", (-1.5,0,1.5), 'Medium', 'Range'),
 ('C52.SI', "+0.8%.", "Next session", "Small range", (-2,0,2), 'Medium', 'Range'),
]

# ---------- Energy (oil and gas) ----------
P[('long','nrg','US')] = [
 ('XOM', "Exxon ~$162 (-0.7%), about 13x forward earnings, 14% off its high; crude fell 2.3% on a big US stock build.", "Buybacks; Q4 results (late Jan)", "Oil falls back if Mideast and Cuba risk eases", (-17,7,20), 'High', 'Core energy'),
 ('CVX', "Chevron -0.9% to ~$213, +2.4% in five days: revenue +35%, 10% off its high.", "Hess integration; buybacks", "Oil falls back", (-18,7,22), 'Medium', 'Core energy'),
 ('LNG', "Cheniere: US gas exports on long contracts, so less tied to crude; -0.2% Wednesday, 4% off its high.", "New export capacity", "Gas price swings", (-15,7,20), 'Medium', 'Steady'),
 ('EOG', "EOG -0.9%: about 9x forward earnings, revenue +43%, 10% off its high.", "Buybacks", "Oil price drop", (-20,6,22), 'Medium', 'Value'),
 ('FANG', "Diamondback -1.3%: low-cost Permian producer at about 8.4x forward earnings; ~33% analyst upside.", "Buybacks", "Oil price drop", (-24,8,30), 'Speculative', 'Value, oil-sensitive'),
]
P[('long','nrg','SGX')] = [
 ('5E2.SI', "Seatrium +10.5% to S$1.58 (+17% in five days) after a >S$3B contract to build two LNG process barges for LNG Alliance's Amigo project in Mexico, its first big LNG newbuild. CGS upgraded to Add (target S$1.80); still 36% off its high.", "Contract execution (build from Q1 2027); more orders", "Gap fades; long build to Q4 2029", (-22,10,32), 'Medium', 'New order, recovery'),
 ('BN4.SI', "Keppel: energy infrastructure, data centres and asset management; 32% off its high, +0.2% Wednesday.", "Asset sales; M1 deal terms", "Execution", (-13,10,22), 'Medium', 'Value'),
 ('RE4.SI', "Geo Energy -2.2% to S$0.44, -6.4% in five days since its index add. About 7x forward earnings.", "Firm coal prices", "Indonesian policy risk; volatile", (-35,6,40), 'Speculative', 'Index add fading'),
 ('5LY.SI', "Marco Polo Marine -1.9% to S$0.104 after its profit warning.", "FY results", "Profit falling; thin trading", (-30,3,30), 'Speculative', 'Broken growth'),
 ('5WH.SI', "Rex International flat at S$0.044; -77% from its high. No setup.", "None", "Further losses", (-32,-6,20), 'Speculative', 'Avoid'),
]
P[('swing','nrg','US')] = [
 ('LNG', "Cheniere -0.2% (RSI 45); gas exports, less tied to crude's drop.", "Export capacity news", "Gas price swings", (-7,2.5,8), 'Medium', 'Steady'),
 ('PSX', "Phillips 66 -1.3% to ~$259 (RSI 58): refiner, revenue +46%; cheaper crude helps margins.", "Refining margins", "Margins ease", (-8,2,8), 'Medium', 'Momentum'),
 ('COP', "ConocoPhillips -0.7%, +2.5% in five days (RSI 54).", "Oil bid on Mideast risk", "Oil falls back", (-9,2,9), 'Medium', 'Range'),
 ('XOM', "Exxon -0.7% (RSI 48).", "Oil bid", "Oil falls back", (-7,2,7), 'Medium', 'Quality'),
 ('OXY', "Occidental -1.4% (RSI 43), 21% off its high; ~32% analyst upside.", "Oil bid", "Oil falls back", (-9,2,10), 'Medium', 'Rebound'),
]
P[('intraday','nrg','US')] = [
 ('LNG', "-0.2%; held up as crude fell.", "Defensive bid", "Gas swings", (-2,0.1,2), 'Medium', 'Relative strength'),
 ('XOM', "-0.7%.", "Oil steadies", "Oil keeps falling", (-2,0,2), 'Medium', 'Range'),
 ('CVX', "-0.9%.", "Oil steadies", "Oil keeps falling", (-2,0,2), 'Medium', 'Range'),
 ('PSX', "-1.3%.", "Cheaper crude helps refiners", "Margins ease", (-2.5,0,2.5), 'Medium', 'Range'),
 ('COP', "-0.7%.", "Oil steadies", "Oil keeps falling", (-2.5,0,2.5), 'Medium', 'Range'),
]
P[('swing','nrg','SGX')] = [
 ('5E2.SI', "Seatrium +10.5% on the LNG contract (RSI 78), +27% in a month.", "Broker upgrades; more orders", "Gap fills", (-12,2,13), 'Speculative', 'News gap'),
 ('BN4.SI', "Keppel +0.2% (RSI 73).", "Deal details", "Execution", (-7,2.5,10), 'Medium', 'Trend'),
 ('RE4.SI', "Geo Energy -2.2% as index buying faded.", "Coal prices", "More selling", (-15,1,16), 'Speculative', 'Post-index fade'),
 ('5LY.SI', "Marco Polo Marine -1.9% (RSI 57).", "Results detail", "More selling", (-15,2,15), 'Speculative', 'Post-warning'),
 ('5WH.SI', "Rex International: penny stock in a downtrend.", "None", "Further losses", (-12,-2,8), 'Speculative', 'Avoid'),
]
P[('intraday','nrg','SGX')] = [
 ('5E2.SI', "+10.5% on the contract; peaked near S$1.73 at the open before fading.", "Next session (Thu, last of 2026)", "Profit-taking after the gap", (-5,0,5), 'Speculative', 'News gap'),
 ('BN4.SI', "+0.2%.", "Next session", "Small range", (-2,0,2), 'Medium', 'Range'),
 ('RE4.SI', "-2.2%.", "Next session: bounce try", "Selling continues", (-6,0,6), 'Speculative', 'Pullback'),
 ('5LY.SI', "-1.9%.", "Next session", "Thin trading", (-5,0,5), 'Speculative', 'Range'),
 ('5WH.SI', "Flat; penny stock in a downtrend.", "None", "Further losses", (-5,-1,4), 'Speculative', 'Avoid'),
]

IPO_LIST = [
 # sym, name, ipo_date, ipo_price, sector, status
 # Renaissance calendar (week of Dec 28): no US IPOs scheduled this week or in the coming weeks.
 ('KTC','KTC Group Holdings (SGX Mainboard; civil engineering; 116M shares at S$0.53, ~S$61.5M; retail offer Dec 30-Jan 8; lists Jan 12; ticker not shown; per IPOX)','2027-01-12',0.53,'def','Expected'),
 ('AXM','Axiom Solutions International (Flex data-centre infrastructure spin-off; Nasdaq; distribution expected Jan 4; joins the S&P 500 Jan 4; not an IPO, per IPOX)','2027-01-04',None,'pwr','Expected'),
 ('TZIC','Trinzic (KBR Mission Technology Solutions spin-off; NYSE; 1 share per 2 KBR shares; expected Jan 4; not an IPO, per IPOX)','2027-01-04',None,'def','Expected'),
 ('CTABU','ClearThink 2 Acquisition (SPAC; ~$150M; Lucid Capital Markets; filed Dec 28 per Renaissance)','2026-12-28',None,'fin','Filed'),
 ('SOTERIA','Soteria Battery Innovation Group (battery safety tech; filed for ~$18M IPO per Renaissance Dec 29; no ticker yet)','2026-12-29',None,'pwr','Filed'),
 ('FORP','Forest One Network (tech; ~$30M; Kingswood; filed Dec 23 per Renaissance)','2026-12-23',None,'ai','Filed'),
 ('RIGP','ReadySpaces (real estate; ~$100M; Siebert; filed Dec 23 per Renaissance)','2026-12-23',None,'fin','Filed'),
 ('ANT','Anthropic (Nasdaq: ANT; priced $83 vs $70-78 range; record close $155.07 Dec 18; next releases of up to ~303M shares Jan 5, then Jan 19 and Feb 2, per 24/7 Wall St.; not in our price feed)','2026-11-19',83.00,'ai','Listed'),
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
 ('LYCA','Lycia Therapeutics (-2.1% Dec 30, 4% off its high)','2026-10-23',18.00,'hc','Listed'),
 ('CTY','City Therapeutics (+7.6% Dec 30 after -9.6% Dec 29)','2026-10-16',18.00,'hc','Listed'),
 ('AMRO','Amaero','2026-10-15',4.25,'ai','Listed'),
 ('IAM','Iambic Therapeutics (-12.5% Dec 30; no news found)','2026-10-15',16.00,'hc','Listed'),
 ('RTSN','Retension Pharmaceuticals','2026-10-09',12.00,'hc','Listed'),
 ('TRXB','TRex Bio (-10.9% Dec 30; still +50% in a month)','2026-10-09',14.00,'hc','Listed'),
 ('ACCV','Accelevation Holdings (-8.8% Dec 30; +13% in a month)','2026-09-30',18.00,'ai','Listed'),
 ('ADRX','ADARx Pharmaceuticals (-9.5% Dec 30)','2026-09-25',17.00,'hc','Listed'),
 ('ETRA','Electra Therapeutics (-10.2% Dec 30, -11.9% in five days)','2026-09-18',15.00,'hc','Listed'),
 ('OIG','Orion180 Insurance Group','2026-09-18',12.00,'fin','Listed'),
 ('ASBH','American Savings Bank','2026-09-16',16.00,'fin','Listed'),
 ('SPCX','SpaceX (-3.2% Dec 30 after NYT report that Anthropic cut off its model access)','2026-06-12',135.00,'ai','Listed'),
 ('KLAR','Klarna','2025-09-10',40.00,'fin','Listed'),
 ('FIG','Figma','2025-07-31',33.00,'ai','Listed'),
 ('CHYM','Chime','2025-06-12',27.00,'fin','Listed'),
 ('CRCL','Circle','2025-06-05',31.00,'fin','Listed'),
 ('CRWV','CoreWeave','2025-03-28',40.00,'ai','Listed'),
]

SERENITY = {'NVDA','SPCX','AXTI','LITE','COHR','NBIS','MU','AVGO','AAOI','AEHR','GLW','SNDK','POET','IREN','TSEM','MRVL','AMD','ARM','INTC','TSM','CRDO','CRWV','ORCL','HOOD'}

# Dec 31 run: x.com can't be fetched. trackserenity.com still lists posts only to Dec 29 16:03 UTC (homepage 'Updated' Dec 29
# 19:31 UTC; no Dec 30 day page yet); serenitystock.com shows no mentions in the last 2 days. No new posts to add. Summaries are our own words; tickers are the tracker's tags. Dates are UTC.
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
 ('2026-12-29','Macro','S&P -0.34%, Nasdaq -0.61%, Dow -0.05% (StockTitan, citing AP/Yahoo)', "Second straight loss; the S&P's 50-day average fell below its 200-day ('death cross'), first since Apr 2025. 10-yr ~5.07% after a weak 7-yr auction (bid-to-cover 2.30, lowest since Dec 2021). Yahoo intraday: VIX ~15.8, Brent near $88, Bitcoin ~-1.4%; Jan Fed hike odds ~82%."),
 ('2026-12-29','AI','Micron -4.5% on target cuts; SMH chip fund -1.7%', "Wells Fargo cut its target to $860 from $1,400 (Invezz also reports a downgrade to Equal Weight); Morgan Stanley to $1,000, Argus and TD Cowen to $1,200. TrendForce sees Q1 DRAM contract prices up only 3-8% (Yahoo/GuruFocus). Alphabet -1.6% after disclosing code was copied from a Gemini test environment."),
 ('2026-12-29','Health','Moderna +6.9% after an appeals-court patent win', "The Federal Circuit ruled Moderna immune from Arbutus/Genevant claims on government-bought COVID doses, sparing up to $1.3B in further settlement payments; Arbutus -18% (Yahoo/Investing.com; Axios; StockTitan)."),
 ('2026-12-29','SGX','STI +1.28% to 4,889.53, all 30 STI names up (Trading Economics; Longbridge)', "DBS +1.4% to S$62.17, OCBC +1.3%, UOB +1.2%, Keppel +1.6%, SGX +1.9%; Seatrium +2.1% top STI gainer (Longbridge). Gainers 377, losers 162."),
 ('2026-12-30','Macro','S&P -0.84% to 7,331.42, Nasdaq -0.83% to 24,729.82, Dow -0.98% to 49,967.99, Russell ~-1.5% (investingLive)', "Third straight loss; all 11 S&P sectors fell. FOMC minutes: almost all officials expect further hikes; most see inflation progress stalled; a couple said hikes above 25bp could become appropriate (investingLive; Yahoo/Reuters). 10-yr ~5.06%, 2-yr ~4.85%; crude -2.3% to ~$77 on a 4.96M-barrel EIA build; VIX ~16.9; dollar index ~106.9."),
 ('2026-12-30','AI','Nvidia -2.5% to -3%; SK Hynix plans ~$7B of ASML DUV machines', "Yahoo: Bloomberg reports the SK Hynix order (deliveries through 2028); an unconfirmed Korean report says Apple will pay Samsung ~30% more for memory; The Information says Broadcom financed Oracle's $15.7B chip deal. SpaceX -3% after the NYT said Anthropic cut off its model access. IonQ +5.8% ahead of its Jan 4 S&P MidCap 400 add (Motley Fool)."),
 ('2026-12-30','SGX','STI -0.24% to 4,877.56 (Business Upturn); Seatrium +9.8% to S$1.57', "Seatrium won a >S$3B contract from LNG Alliance to build two process barges for the 6 Mtpa Amigo LNG project in Mexico (build from Q1 2027, delivery Q4 2029); CGS International upgraded to Add, target S$1.80 (Business Times via KuCoin; BBRW). Grab hit a 12-month low at US$2.61 (Motley Fool)."),
 ('2027-01-01','AI','Export Controls Modernization Act takes effect', "Bars licences for top AI chips to China; China has threatened 'resolute countermeasures' (StockTitan; Invezz)."),
 ('2027-01-01','Macro',"New Year's Day: US and SGX markets closed", ""),
 ('2027-01-04','Macro','First trading day of 2027; Axiom (Flex spin-off) joins the S&P 500; Trinzic (KBR spin-off) starts on NYSE', "IonQ joins the S&P MidCap 400 (Motley Fool; IPOX)."),
 ('2027-01-05','IPO','Anthropic: up to ~303M more shares can be sold', "Further releases Jan 19 and Feb 2 (24/7 Wall St.). Also Jan 5: US JOLTS job openings."),
 ('2027-01-08','Macro','US December jobs report', ""),
 ('2027-01-10','Macro',"China's suspension of its Oct 2025 rare-earth export controls runs to this date", "The trade truce itself runs to Jul 10, 2027; watch for any Chinese response to the export law."),
 ('2027-01-12','IPO','KTC Group Holdings lists on SGX Mainboard (S$0.53 a share, ~S$61.5M)', "Retail offer Dec 30-Jan 8 (IPOX)."),
 ('2027-01-13','Macro','US December CPI', ""),
 ('2027-01-14','AI','TSMC Q4 results; JPMorgan, Citi, Wells Fargo, Morgan Stanley, BlackRock results', ""),
 ('2027-01-27','Macro','Fed decision (Jan 26-27 meeting)', "~85% odds of a 25bp hike to 4.25-4.50% before the Dec 30 minutes (investingLive; CME FedWatch via IG)."),
]
