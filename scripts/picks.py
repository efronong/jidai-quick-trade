# Analyst picks for 2026-12-08 SGT (snapshot 2026-12-07 20:14 UTC: US prices = Mon Dec 7 at ~3:14pm ET, 45 minutes before the close; SGX = Mon Dec 7 close).
# Fields: sym, thesis, catalyst, risk, (low, base, high) % expected move, conviction, setup
# Horizons: long = 12 months, swing = ~4 weeks, intraday = rest of session (US) / next session (SGX), ipo = 6 months.
# Fri Dec 4: S&P -1.47% to 7,297.07 (headline, bbntimes); QQQ -2.64%, SPY -1.50%, DIA -0.81% (StockTitan). Chip ETF -6.6%.
#   November payrolls -6,000 vs ~+86,000 expected; unemployment 4.0%; Sep+Oct revised down 78,000 (BLS via StockTitan).
#   Nvidia filed a late-filing notice (NT 10-Q) after the close: material weaknesses in internal controls; past control conclusions
#   "should no longer be relied upon"; board probe of relationships involving Huang and ex-EVP Ajay Puri and possible export-rule breaches.
#   NVDA -7.81% to $138.81. CoreWeave -12%, Nebius -11.5%, IREN -11%, Arm -10%, Oracle -9.4%, AMD -8%, Broadcom -7.8%.
#   WSJ (via Fool/heygotrade): OpenAI ended November near $50B annualised revenue, ~20% under its internal goal.
# Mon Dec 7 (Fool, Open Press; intraday, not closes): S&P ~-1.1% (~7,217), Nasdaq ~-1.6% (~23,810), Dow ~-0.7%.
#   NVDA ~-6% more on the filing delay; Tesla ~-10% after merger talks with SpaceX ended; SPCX ~-2%.
#   Memory hit hardest: SanDisk ~-11%, Micron ~-8%; Seagate/WDC ~-6%. Meta +4%, Microsoft +1.9%.
#   Data-centre cooling maker Modexus Solutions +34% on a reported $15B Samsung bid (Fool; not in our universe).
#   Bitcoin ~$47.6K after a weekend low near $41.2K (Open Press). 10-yr yield ~5.01%.
# Fed decides Wed Dec 9: CME page (Dec 4) put a 25bp hike at 94.6%, 50bp at 5.4%. November CPI Thu Dec 10. Broadcom reports Dec 9.
# Oil: Brent ~$93, WTI ~$84 (+1.4%) Monday morning on tanker attacks near Fujairah (hdfcsky, finscans); Open Press later had WTI $82.05 (-1.3%). Sources disagree.
# SGX Mon: STI -1.21% to 4,947.59 (Business Upturn); Fri close 5,008.41 (-0.13%). Banks led losses (OCBC ~-2.9%, UOB ~-1.6%, DBS ~-1.4% mid-afternoon).
#   SGX closed before Monday's US chip sell-off, so Tuesday's SGX chip names face that read-across.
# SGX volume ratios in the snapshot look inflated again, so they are not quoted.
P = {}

# ---------- AI & chips ----------
P[('long','ai','US')] = [
 ('TSM', "Makes almost every leading AI chip, whoever designs it, so it gains whoever wins. Revenue +51% at about 15x forward earnings; 30% off its high after -6.6% in five days.",
  "November sales (~Dec 10); Q4 results Jan 14", "Taiwan geopolitics; AI spending doubts after OpenAI's revenue miss", (-22,15,38), 'High', 'Core holding'),
 ('AVGO', "Custom AI chips plus networking: revenue +86% at about 16x forward earnings, 36% off its high. Morgan Stanley's new top AI chip pick.",
  "Q4 results Dec 9", "Lumpy custom-chip orders; OpenAI spending doubts", (-26,16,45), 'High', 'Leader at a discount'),
 ('MU', "Memory is still the tightest part of AI servers: revenue +379% at about 3.6x forward earnings. Fell ~8% Monday with memory; 45% off its high.",
  "FQ1 results Dec 17", "Memory pricing turns in 2027; 8% daily swings", (-45,15,58), 'Medium', 'Cycle leader, more risk'),
 ('ASML', "Only maker of the most advanced chip-printing machines and cannot build them fast enough. Held flat Monday while chips fell; about 21x forward earnings, 33% off its high.",
  "Q4 orders Jan 27", "Machine delays; China export rules", (-22,13,35), 'Medium', 'Quality, held up'),
 ('NVDA', "Cheap at about 8x forward earnings with revenue +103%, but now a governance case: late 10-Q, material control weaknesses, board probe of Huang's relationships and export compliance. -14.5% in five days.",
  "10-Q filed within the extension (~Dec 9); probe findings", "Restatement, fines or leadership change; Senate hearing Dec 17", (-45,10,50), 'Speculative', 'Cheap, broken trust'),
]
P[('long','ai','SGX')] = [
 ('V03.SI', "Venture: net cash, about 15x earnings, low swings; analysts see about 34% upside.",
  "Analyst upgrades", "Slow revenue growth (+7%)", (-12,11,25), 'High', 'Steady value'),
 ('558.SI', "UMS makes precision parts for chip-equipment makers: revenue +61%, about 17x earnings, 42% off its high.",
  "Chip-equipment spending outlook", "Follows US equipment makers (Lam -2.7%, Applied -2.9% Monday)", (-32,12,45), 'Medium', 'Equipment supplier'),
 ('5DD.SI', "Micro-Mechanics: revenue +45%, about 20x earnings, 39% off its high.",
  "Q1 FY27 results", "Small and thinly traded", (-24,12,36), 'Medium', 'Growth at a discount'),
 ('AWX.SI', "AEM: revenue doubled in Q3; about 15x earnings, 48% off its high at S$5.79.",
  "Court filings; FY results (Feb)", "Cohu lawsuit; one large customer", (-45,10,55), 'Speculative', 'Legal overhang'),
 ('E28.SI', "Frencken builds modules for chip and medical equipment; about 14x earnings, 53% off its high.",
  "Equipment recovery", "Flat revenue", (-26,10,36), 'Medium', 'Recovery'),
]
P[('swing','ai','US')] = [
 ('AVGO', "Results Dec 9 fall inside the window; -4.5% in five days, RSI 43. Results can reset the AI mood after Nvidia's filing delay.",
  "Q4 results Dec 9", "Results disappoint or guide soft", (-15,6,20), 'Medium', 'Into results'),
 ('ANET', "Arista +4.7% in five days while chips fell; 12% off its high, RSI 52. Network gear is less tied to Nvidia's problems.",
  "Data-centre network orders", "AI hardware selling", (-12,5,15), 'Medium', 'Relative strength'),
 ('PLTR', "Palantir +5.2% in five days, only -0.5% Monday; software has held up better than chips.",
  "Government contracts", "Valuation (about 69x forward)", (-14,5,16), 'Medium', 'Relative strength'),
 ('MU', "-7.6% Monday; results Dec 17 fall inside the window. RSI 46.",
  "FQ1 results Dec 17", "Memory selling continues", (-22,6,25), 'Medium', 'Into results'),
 ('CIEN', "Ciena reports Dec 10; optical demand from AI data centres. 57% off its high.",
  "Results Dec 10", "Sell-the-news; 6.5% daily swings", (-18,5,22), 'Speculative', 'Into results'),
]
P[('swing','ai','SGX')] = [
 ('V03.SI', "Venture -0.7% Monday (RSI 39); the steadiest name in the group.", "Analyst upgrades", "Low growth", (-6,3,9), 'High', 'Oversold range'),
 ('5DD.SI', "Micro-Mechanics -1.3% (RSI 53), +2% in five days.", "Results", "Thin trading", (-10,3,11), 'Medium', 'Support'),
 ('558.SI', "UMS -2.3% Monday (RSI 46).", "Equipment read-across", "US chips keep falling", (-16,3,16), 'Medium', 'Rebound'),
 ('E28.SI', "Frencken -2.4% (RSI 39).", "Equipment recovery", "US chip selling", (-13,3,14), 'Speculative', 'Rebound'),
 ('AWX.SI', "AEM -2% to S$5.79 (RSI 39).", "Rebound", "Legal headlines; US chip selling", (-20,3,20), 'Speculative', 'Washout rebound'),
]
P[('intraday','ai','US')] = [
 ('ASML', "+0.4% Monday while the chip ETF fell ~4%.", "Holds up into the close", "Late selling", (-2.5,0.2,2.5), 'Medium', 'Relative strength'),
 ('PLTR', "-0.5% Monday, +5% in five days.", "Software bid", "Tech selling", (-3,0.2,3), 'Medium', 'Relative strength'),
 ('NVDA', "-6.1% Monday after -7.8% Friday on the filing delay.", "Oversold bounce (RSI 39)", "More filing or probe news", (-5,0.2,5), 'Speculative', 'Bounce watch'),
 ('SNDK', "SanDisk -11.3% Monday as memory sold off.", "Oversold bounce", "10% daily swings", (-7,0.2,7), 'Speculative', 'Bounce watch'),
 ('AVGO', "-2.3% Monday, two days before results.", "Into-results bid", "Chip selling", (-3.5,0.2,3.5), 'Medium', 'Into results'),
]
P[('intraday','ai','SGX')] = [
 ('V03.SI', "-0.7% Monday; least tied to AI chips.", "Next session", "Small range", (-2,0,2), 'Medium', 'Defensive'),
 ('5DD.SI', "-1.3% Monday.", "Next session", "US chip sell-off read-across", (-3,-0.3,2.5), 'Medium', 'Range'),
 ('558.SI', "-2.3% Monday; US chip-equipment makers fell ~3% after SGX closed.", "Next session", "Follows US lower", (-4,-0.5,3), 'Speculative', 'Weak read-across'),
 ('E28.SI', "-2.4% Monday.", "Next session", "Follows US lower", (-4,-0.5,3), 'Speculative', 'Weak read-across'),
 ('AWX.SI', "-2% Monday.", "Next session", "Follows US lower", (-5,-0.5,4), 'Speculative', 'Weak read-across'),
]

# ---------- Health ----------
P[('long','hc','US')] = [
 ('LLY', "Obesity-drug leader: revenue +39%, 1.6% off its high and barely moved in the tech sell-off. Little analyst upside left, so the base case is modest.",
  "Orforglipron launch; Q4 results (Feb)", "Drug-price policy", (-16,8,25), 'High', 'Defensive growth'),
 ('MDGL', "Madrigal's liver drug Rezdiffra is growing fast (revenue +50%); 26% off its high with 55% analyst upside.",
  "Script data; EU rollout", "Competition from GLP-1 drugs", (-22,16,45), 'Medium', 'Growth'),
 ('VRTX', "Vertex: steady growth (+12%), 3% off its high; +5.4% in five days.",
  "Pain-drug launch; kidney data", "Valuation (27x)", (-14,8,22), 'Medium', 'Steady growth'),
 ('MRK', "Merck: about 16x forward earnings, 8.5% off its high, 13% analyst upside.",
  "Keytruda subcutaneous rollout", "Keytruda patent cliff (2028)", (-14,6,18), 'Medium', 'Value'),
 ('ARGX', "argenx at a record (+20% in five days) after the EMPASSION Phase 3 win. Revenue +52%; analyst targets have not caught up.",
  "Target upgrades; filings for the new drug", "Very overbought (RSI 86)", (-20,6,25), 'Medium', 'Growth leader'),
]
P[('long','hc','SGX')] = [
 ('Q0F.SI', "IHH runs hospitals across Asia; analysts see 34% upside at about 26x earnings.", "Q4 results (Feb)", "Currency swings", (-12,11,24), 'Medium', 'Regional leader'),
 ('C2PU.SI', "Parkway Life REIT: steady hospital and nursing-home rents, 7% off its high; +0.5% Monday as the STI fell 1.2%.", "Dividend", "US 10-yr yield above 5%; Fed hike", (-9,6,15), 'High', 'Income'),
 ('H02.SI', "Haw Par (Tiger Balm) trades near 10x earnings with a large cash and investment pile; 31% off its high.", "Results (Feb)", "Revenue down 8%", (-12,7,17), 'Medium', 'Value'),
 ('AP4.SI', "Riverstone: Q3 revenue at a 3-year high; about 14x earnings with 21% analyst upside; new CEO since Dec 1.", "New CEO's plans", "Glove price competition", (-15,8,22), 'Medium', 'Value'),
 ('BSL.SI', "Raffles Medical +1.2% Monday; Singapore hospital group, 22% off its high.", "Results (Feb)", "Shrinking revenue (-7%)", (-10,7,17), 'Medium', 'Recovery'),
]
P[('swing','hc','US')] = [
 ('LLY', "Defensive leader, 1.6% off its high (RSI 48); money is moving from chips into health.", "Orforglipron news", "Rotation back into tech", (-8,3,10), 'High', 'Defensive'),
 ('REGN', "Regeneron at a record, +6.7% in five days (RSI 69); about 14x forward earnings.", "Pipeline news", "Above the average analyst target", (-9,3,10), 'Medium', 'Relative strength'),
 ('INSM', "Sanofi agreed to pay $175 cash; the stock is ~$170.5, a 2.6% gap. Close expected H1 2027.", "Deal approvals", "Deal breaks (falls back toward ~$120)", (-30,1.5,5), 'Medium', 'Merger arbitrage'),
 ('MDGL', "Madrigal +12% in a month (RSI 58); 55% analyst upside.", "Script data; deal talk", "Biotech risk-off", (-12,5,17), 'Medium', 'Trend'),
 ('BIIB', "Biogen +13% in five days after its skin-lupus Phase 3 win; -2.3% Monday (RSI 69).", "Filing plans; target upgrades", "Already above the average target", (-12,3,12), 'Speculative', 'Post-news momentum'),
]
P[('intraday','hc','US')] = [
 ('DXCM', "DexCom +5.3% Monday, bouncing after Thursday's 16% drop on the draft Medicare rule.", "Bounce continues; rule is only a draft", "More downgrades", (-4,0.2,4), 'Speculative', 'Bounce'),
 ('REGN', "+1.6% Monday to a record.", "Momentum", "Overbought", (-2.5,0.2,2.5), 'Medium', 'Momentum'),
 ('ARGX', "+0.5% Monday to another record.", "Momentum", "Very overbought (RSI 86)", (-3,0.1,3), 'Speculative', 'Momentum'),
 ('LLY', "-0.3% Monday while tech fell.", "Defensive bid", "Small range", (-2,0.1,2), 'High', 'Defensive'),
 ('INSM', "Trades ~2.6% under the $175 cash offer.", "Spread narrows", "Deal risk", (-1,0.1,1), 'High', 'Merger arbitrage'),
]
P[('swing','hc','SGX')] = [
 ('C2PU.SI', "Parkway Life REIT +0.5% Monday (RSI 41); the lowest-volatility name in the group.", "Dividend", "Rates", (-4,1.5,5), 'High', 'Range'),
 ('BSL.SI', "Raffles Medical +1.2% Monday (RSI 48).", "Support", "Low volume", (-5,2,6), 'Medium', 'Range'),
 ('H02.SI', "Haw Par -0.4% (RSI 54); cash-rich.", "Support", "Low growth", (-5,2,6), 'Medium', 'Value'),
 ('AP4.SI', "Riverstone -0.7% (RSI 59).", "New CEO's plans", "Glove prices", (-8,3,10), 'Medium', 'Pause'),
 ('Q0F.SI', "IHH flat; RSI deeply oversold after -4.5% in five days.", "Results", "Ringgit swings", (-6,3,9), 'Medium', 'Oversold'),
]
P[('intraday','hc','SGX')] = [
 ('BSL.SI', "Rose 1.2%.", "Next session", "Small range", (-1.5,0.2,1.5), 'Medium', 'Momentum'),
 ('C2PU.SI', "Rose 0.5% on a down day.", "Next session", "REIT weakness", (-1,0.1,1), 'Medium', 'Defensive'),
 ('Q0F.SI', "Flat after a 4.5% weekly slide.", "Next session: bounce", "More selling", (-2,0.2,2), 'Medium', 'Bounce watch'),
 ('H02.SI', "Fell 0.4%.", "Next session", "Small range", (-1.5,0.1,1.5), 'Medium', 'Range'),
 ('AP4.SI', "Fell 0.7%.", "Next session", "Small range", (-2.5,0.1,2.5), 'Medium', 'Range'),
]

# ---------- Finance ----------
P[('long','fin','US')] = [
 ('JPM', "Best-run US bank at about 12.4x forward earnings, 14% off its high (RSI 28). A Fed hike supports interest income.", "Q4 results Jan 14", "Weak jobs data turns into credit losses", (-15,8,22), 'High', 'Core holding'),
 ('V', "Visa: steady growth (+13%), 0.6% off its high; +0.7% Monday. No crypto or AI exposure.", "Holiday spending", "Card-fee regulation", (-12,6,18), 'High', 'Defensive growth'),
 ('GS', "About 11x forward earnings, 30% off its high; leads the big tech IPOs and deals.",
  "Deal fees; Q4 results Jan 19", "Market swings hit deals and trading", (-22,10,28), 'Medium', 'Cyclical value'),
 ('NU', "Nubank: revenue +34% at about 11x forward earnings, 35% off its high; +1% Monday.", "Q4 results (Feb)", "Brazil credit; strong dollar", (-30,14,45), 'Medium', 'Growth at a discount'),
 ('SE', "Sea: revenue +43%; $1B buyback. About 15x forward earnings, 50% off its high; +3% Monday.",
  "Q4 results (Mar)", "Credit costs at Monee; competition", (-30,16,50), 'Medium', 'Oversold growth'),
]
P[('long','fin','SGX')] = [
 ('D05.SI', "DBS at S$65.71, 16.5% off its high (RSI 25); 81-cent quarterly dividend.",
  "Q4 results (Feb)", "Margins if rates fall; stronger SGD", (-10,8,16), 'High', 'Income leader'),
 ('O39.SI', "OCBC was the only local bank to beat in Q3 and raised loan-growth guidance; -2.7% Monday as banks led the STI lower.",
  "Q4 results (Feb)", "Margin squeeze", (-10,7,15), 'Medium', 'Income'),
 ('U11.SI', "UOB: missed Q3 and cut margin guidance; 21% off its high, -1.8% Monday.", "Fee recovery", "More credit provisions", (-12,7,17), 'Medium', 'Oversold income'),
 ('S68.SI', "SGX gains from volatile, busy markets; 20% off its high and flat Monday. From Jan 2027 its RegCo reviews IPO prospectuses.", "Monthly volume data", "Already priced (25x earnings)", (-12,8,18), 'Medium', 'Volatility winner'),
 ('AIY.SI', "iFAST: fintech platform, revenue +23%, 34% off its high with 58% analyst upside.", "HK pension business", "Market-driven volumes", (-18,14,36), 'Medium', 'Growth'),
]
P[('swing','fin','US')] = [
 ('MA', "Mastercard at its high (RSI 56), +1% Monday while tech fell.", "Holiday spending data", "Rotation back into tech", (-6,2.5,7), 'High', 'Steady'),
 ('V', "Visa 0.6% off its high (RSI 55).", "Holiday spending data", "Rotation back into tech", (-6,2.5,7), 'High', 'Steady'),
 ('JPM', "JPMorgan RSI 28 after -7% in a month; Fed hike is priced.", "Oversold bounce; Fed Dec 9", "Weak jobs data", (-7,3,9), 'Medium', 'Oversold quality'),
 ('SCHW', "Schwab +1.8% Monday; about 11.5x forward earnings, 20% off its high. Higher rates lift its cash income.", "Monthly client data", "Market swings", (-8,4,11), 'Medium', 'Rate winner'),
 ('CHYM', "Chime +2.2% Monday to a record (RSI 59).", "Member growth", "Fintech selling", (-10,4,12), 'Medium', 'Relative strength'),
]
P[('swing','fin','SGX')] = [
 ('D05.SI', "DBS -1.5% Monday (RSI 25).", "Dividend support", "Margin worries", (-4,3,7), 'High', 'Oversold income'),
 ('O39.SI', "OCBC -2.7% Monday (RSI 25).", "Post-results recovery", "Margin squeeze", (-5,2.5,7), 'Medium', 'Oversold rebound'),
 ('U11.SI', "UOB -1.8% (RSI 29).", "Rebound", "Further downgrades", (-5,3,8), 'Medium', 'Oversold rebound'),
 ('S68.SI', "SGX flat Monday (RSI 50); busy markets lift volumes.", "Volume data", "Valuation", (-5,3,8), 'Medium', 'Volatility winner'),
 ('AIY.SI', "iFAST -1% (RSI 29).", "Rebound", "Market-driven volumes", (-8,4,12), 'Medium', 'Oversold growth'),
]
P[('intraday','fin','US')] = [
 ('COIN', "Coinbase +7.4% Monday as bitcoin bounced to ~$47.6K from a weekend low near $41K.", "Bitcoin bounce extends", "Bitcoin rolls over again", (-6,0.3,6), 'Speculative', 'Bounce'),
 ('SE', "Sea +3% Monday.", "Follow-through", "Tech selling", (-3,0.2,3), 'Medium', 'Momentum'),
 ('CHYM', "Chime +2.2% to a record.", "Momentum", "Profit-taking", (-3,0.2,3), 'Medium', 'Momentum'),
 ('SCHW', "Schwab +1.8% Monday.", "Follow-through", "Small range", (-2,0.2,2), 'Medium', 'Momentum'),
 ('MA', "+1% Monday to a record.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'High', 'Defensive'),
]
P[('intraday','fin','SGX')] = [
 ('S68.SI', "Flat Monday.", "Next session", "Small range", (-1.5,0.2,1.5), 'Medium', 'Range'),
 ('D05.SI', "Fell 1.5% (RSI 25).", "Next session: bounce", "Fed-day nerves", (-1.5,0.2,1.5), 'High', 'Bounce watch'),
 ('U11.SI', "Fell 1.8%.", "Next session: bounce", "Trend down", (-1.5,0.2,1.5), 'Medium', 'Bounce watch'),
 ('O39.SI', "Fell 2.7%, the weakest bank.", "Next session: bounce", "More selling", (-1.8,0.2,1.8), 'Medium', 'Bounce watch'),
 ('AIY.SI', "Fell 1%.", "Next session", "Volatile", (-2.5,0.1,2.5), 'Medium', 'Range'),
]

# IPO tab (6-month view), all markets
P[('ipo','all','US')] = [
 ('SPCX', "SpaceX (IPO $135) is about $129, 39% under its high. Merger talks with Tesla ended Monday over terms (Tesla ~-10%, SpaceX only ~-2%).",
  "Starship progress; orbital data-centre plans; lock-up expiries", "Valuation; heavy capex; chip-plan delays (Terafab)", (-35,10,45), 'Medium', 'Mega-cap IPO'),
 ('CHYM', "Chime (IPO $27) trades about 33% above its IPO price, at a record high.",
  "Member growth", "Fintech credit cycle; weak jobs data", (-18,8,25), 'Medium', 'Post-IPO uptrend'),
 ('LYCA', "Lycia Therapeutics (IPO $18) near $42.4, +47% in a month; 27% analyst upside left.",
  "Pipeline updates", "Very extended (RSI 85)", (-35,6,40), 'Speculative', 'Post-IPO momentum'),
 ('IAM', "Iambic Therapeutics (IPO $16) about $18.7, +60% in a month; revenue +142%, 46% analyst upside.",
  "Pipeline updates", "11% daily swings", (-40,9,45), 'Speculative', 'Post-IPO momentum'),
 ('ASBH', "American Savings Bank (IPO $16) is up about 19% since listing with low swings for a new stock (RSI 25 now).",
  "Q4 results", "Bank-sector selling", (-12,5,15), 'Medium', 'Steady post-IPO'),
]

# ---------- Power & grid (data-center power) ----------
P[('long','pwr','US')] = [
 ('GEV', "GE Vernova: gas turbines and grid gear sold out for years, revenue +27%. Fell 7.8% Monday with AI names; 38% off its high with 58% analyst upside.", "Q4 results Jan 27", "AI-spending doubts; valuation (30x)", (-27,14,42), 'High', 'Quality at a discount'),
 ('CEG', "Constellation beat Q3 and raised 2026 guidance; 36% off its high at about 18.5x forward earnings.", "New long-term power deals", "Data-centre politics; PJM rules", (-22,13,32), 'High', 'Beat and raise'),
 ('ETN', "Eaton: electrical gear for data centres and utilities, 29% off its high at about 21x forward earnings.", "Q4 results Feb 2", "Data-centre orders slowing", (-20,12,32), 'Medium', 'Quality at a discount'),
 ('PWR', "Quanta builds the grid: revenue +57%; 21% off its high. Grid work is less tied to any one AI customer.", "Utility capex plans", "Valuation (30x)", (-25,10,32), 'Medium', 'Grid builder'),
 ('VRT', "Vertiv: data-centre cooling and power, revenue +61% at about 19x forward earnings, 54% off its high. A reported $15B Samsung bid for a cooling peer shows what the assets are worth.", "Order backlog updates", "Most exposed to an AI-spending slowdown", (-38,16,55), 'Medium', 'Oversold growth'),
]
P[('long','pwr','SGX')] = [
 ('U96.SI', "Sembcorp: power and renewables at about 9x earnings, 20% off its high; flat Monday as the STI fell.", "New contracts", "Power prices", (-12,8,18), 'Medium', 'Value'),
 ('BN4.SI', "Keppel: power, data centres and asset management, about 15x earnings with 41% analyst upside.", "M1 deal terms; asset sales", "Execution", (-14,11,25), 'Medium', 'Value'),
 ('DCRU.SI', "Digital Core REIT: US data-centre REIT, about 9x earnings with 65% analyst upside.", "Leasing news", "Tenant concentration; US 10-yr above 5%", (-16,10,26), 'Medium', 'Deep value'),
 ('AJBU.SI', "Keppel DC REIT: data-centre rents, 16% off its high; RSI 18.", "Dividend", "Rates; Fed hike", (-10,7,17), 'Medium', 'Income'),
 ('544.SI', "CSE Global: electrification and data-centre work, about 10x earnings, 55% off its high; -3% Monday.", "New orders", "Small and volatile", (-30,12,45), 'Speculative', 'Recovery'),
]
P[('swing','pwr','US')] = [
 ('NEE', "NextEra -0.8% Monday (RSI 58); the steadiest power name while AI power stocks fell 4-10%.", "Rate-decision relief", "Fed hike lifts yields", (-6,3,8), 'Medium', 'Defensive'),
 ('VST', "Vistra -1.5% Monday, held up better than peers; about 13x forward earnings with 55% analyst upside.", "Power deals", "Power prices", (-12,5,16), 'Medium', 'Relative strength'),
 ('NRG', "NRG -2% Monday, +21% in a month (RSI 54); about 10x forward earnings.", "Power deals", "Power prices", (-12,5,15), 'Medium', 'Trend'),
 ('CEG', "Constellation -3% Monday (RSI 35).", "Power deals", "Data-centre politics", (-11,4,14), 'Medium', 'Oversold'),
 ('TLN', "Talen -4.2% Monday, +15.5% in a month; about 12x forward earnings.", "Capacity deals", "Data-centre politics", (-13,4,16), 'Medium', 'Pullback'),
]
P[('swing','pwr','SGX')] = [
 ('U96.SI', "Sembcorp flat Monday (RSI 52).", "Contracts", "Power prices", (-5,2.5,7), 'Medium', 'Support'),
 ('AJBU.SI', "Keppel DC REIT -0.5% (RSI 18).", "Oversold bounce", "Rates", (-5,1.5,6), 'Medium', 'Oversold'),
 ('BN4.SI', "Keppel -1.3% Monday (RSI 25).", "Deal details; asset sales", "Execution", (-7,3,10), 'Medium', 'Oversold rebound'),
 ('DCRU.SI', "Digital Core REIT -1.2% (RSI 33).", "Support", "US data-centre worries", (-8,2,8), 'Medium', 'Range'),
 ('544.SI', "CSE Global -3% Monday.", "New orders", "Volatile", (-15,3,16), 'Speculative', 'Base building'),
]
P[('intraday','pwr','US')] = [
 ('NEE', "-0.8% Monday while AI power names fell.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'Medium', 'Defensive'),
 ('VST', "-1.5% Monday.", "Holds up", "AI power selling", (-3,0.1,3), 'Medium', 'Relative strength'),
 ('VRT', "Vertiv -8.7% Monday.", "Oversold bounce", "AI hardware selling", (-5,0.2,5), 'Speculative', 'Bounce watch'),
 ('BE', "Bloom -9.8% Monday.", "Oversold bounce", "10% daily swings", (-7,0.2,7), 'Speculative', 'Bounce watch'),
 ('GEV', "-7.8% Monday.", "Oversold bounce", "AI power selling", (-4,0.2,4), 'Speculative', 'Bounce watch'),
]
P[('intraday','pwr','SGX')] = [
 ('U96.SI', "Flat Monday.", "Next session", "Small range", (-1.5,0.1,1.5), 'Medium', 'Range'),
 ('AJBU.SI', "Fell 0.5% (RSI 18).", "Next session: bounce", "Rates", (-1.2,0.2,1.2), 'Medium', 'Bounce watch'),
 ('BN4.SI', "Fell 1.3%.", "Next session", "Trend down", (-2,0.1,2), 'Medium', 'Range'),
 ('DCRU.SI', "Fell 1.2%.", "Next session", "US data-centre selling", (-2,-0.2,2), 'Medium', 'Weak'),
 ('544.SI', "Fell 3%.", "Next session", "Volatile", (-5,-0.3,4), 'Speculative', 'Weak'),
]

# ---------- Defence & industrials ----------
P[('long','def','US')] = [
 ('GE', "GE Aerospace: jet-engine services boom, revenue +16%, 13% off its high.", "Q4 results Jan 21", "Valuation (36x)", (-15,10,26), 'High', 'Quality'),
 ('RTX', "RTX: missiles and engines, revenue +11%, steady; 12% analyst upside. Gulf tanker attacks keep air-defence demand high.", "Q4 results Jan 26", "Engine issues", (-12,9,23), 'High', 'Core defence'),
 ('HWM', "Howmet: jet-engine parts, revenue +29%, 22% off its high with 31% analyst upside; only -0.8% Monday.", "Aerospace build rates", "Valuation (34x)", (-20,13,32), 'Medium', 'Growth at a discount'),
 ('LHX', "L3Harris: space and missile sensors, 30% off its high, 26% analyst upside.", "Golden Dome contracts", "Budget fights", (-15,12,30), 'Medium', 'Value'),
 ('NOC', "Northrop: B-21 and missile defence, about 20x earnings, 25% off its high.", "Golden Dome contracts", "Budget fights", (-15,9,27), 'Medium', 'Value'),
]
P[('long','def','SGX')] = [
 ('S63.SI', "ST Engineering: record S$37.7B order book and nine-month revenue +10%; 22% off its high with 29% analyst upside.", "Contract wins; FY results (Feb)", "Valuation (23x)", (-12,12,26), 'High', 'Quality on a dip'),
 ('BS6.SI', "Yangzijiang Shipbuilding: about 7x earnings, revenue +36%; 19% off its high.", "New ship orders", "US port fees on Chinese ships; tariffs", (-18,13,32), 'Medium', 'Value'),
 ('S59.SI', "SIA Engineering: aircraft maintenance, 26% off its high, 36% analyst upside.", "Air travel", "Revenue falling (-11%)", (-10,10,24), 'Medium', 'Recovery'),
 ('C52.SI', "ComfortDelGro: steady transport earnings at about 13.5x; +1.6% Monday as the STI fell.", "Overseas contracts", "Slow growth", (-8,7,15), 'Medium', 'Steady'),
 ('H22.SI', "Hong Leong Asia: engines and building materials at about 7.4x earnings, 54% off its high.", "Results (Feb)", "China demand; no floor yet", (-28,14,50), 'Speculative', 'Deep value'),
]
P[('swing','def','US')] = [
 ('NOC', "Northrop +3% in five days (RSI 65); missile defence in focus with Gulf attacks.", "Golden Dome news", "Overbought", (-6,3,9), 'Medium', 'Relative strength'),
 ('GD', "General Dynamics 6% off its high (RSI 60); subs and Gulfstream jets.", "Defence budget; jet deliveries", "Budget fights", (-6,3,9), 'Medium', 'Trend'),
 ('LMT', "Lockheed RSI 62; Gulf missile threats keep demand high.", "Defensive rotation", "F-35 issues", (-6,3,9), 'Medium', 'Rotation'),
 ('HWM', "Howmet +2.5% in five days (RSI 62).", "Aerospace data", "Valuation", (-8,4,11), 'Medium', 'Trend'),
 ('AVAV', "AeroVironment reports Dec 8 (per Yahoo); 75% off its high, -4.5% Monday. Won a $99.8M Air Force contract last week.", "Results Dec 8", "Volatile; results disappoint", (-20,5,22), 'Speculative', 'Into results'),
]
P[('swing','def','SGX')] = [
 ('C52.SI', "ComfortDelGro +1.6% Monday (RSI 47).", "Support", "Slow growth", (-4,1.5,5), 'Medium', 'Relative strength'),
 ('S63.SI', "ST Engineering -1.1% (RSI 46).", "Contract wins", "Holder selling", (-6,4,10), 'Medium', 'Pullback'),
 ('BS6.SI', "Yangzijiang flat (RSI 38).", "Orders", "Trade fees", (-8,4,12), 'Medium', 'Support'),
 ('S59.SI', "SIA Engineering -0.4% (RSI 29).", "Air travel", "Slow growth", (-6,2,7), 'Medium', 'Oversold'),
 ('H22.SI', "Hong Leong Asia -1.7% (RSI 29).", "Bounce", "China demand", (-12,3,14), 'Speculative', 'Base building'),
]
P[('intraday','def','US')] = [
 ('AXON', "Axon +4% Monday against the tech sell-off (RSI 75).", "Follow-through", "Overbought", (-3,0.2,3), 'Medium', 'Momentum'),
 ('AVAV', "-4.5% Monday ahead of Dec 8 results.", "Into-results bid", "Volatile", (-5,0.2,5), 'Speculative', 'Into results'),
 ('HWM', "-0.8% Monday, held up.", "Defensive bid", "Small range", (-2.5,0.1,2.5), 'Medium', 'Relative strength'),
 ('GD', "-1.5% Monday.", "Defence bid", "Small range", (-2,0.1,2), 'Medium', 'Range'),
 ('NOC', "-1.9% Monday after a strong week.", "Defence bid", "Profit-taking", (-2,0.1,2), 'Medium', 'Pullback'),
]
P[('intraday','def','SGX')] = [
 ('C52.SI', "Rose 1.6%.", "Next session", "Small range", (-1.5,0.2,1.5), 'Medium', 'Momentum'),
 ('BS6.SI', "Flat.", "Next session", "Tariff headlines", (-2.5,0.1,2.5), 'Medium', 'Range'),
 ('S59.SI', "Fell 0.4%.", "Next session", "Small range", (-1.5,0.1,1.5), 'Medium', 'Range'),
 ('S63.SI', "Fell 1.1%.", "Next session", "Trend down", (-2.5,0.1,2.5), 'Medium', 'Range'),
 ('H22.SI', "Fell 1.7%.", "Next session", "Thin trading", (-3,0.1,3), 'Speculative', 'Range'),
]

# ---------- Energy (oil and gas) ----------
P[('long','nrg','US')] = [
 ('CVX', "Chevron: revenue +35%, about 13x earnings, 10% off its high. Barely moved in the tech sell-off; tanker attacks near Fujairah keep Gulf supply at risk.", "Hess integration; buybacks", "Oil falls if Gulf exports recover", (-16,8,24), 'High', 'Core energy'),
 ('XOM', "Exxon: steady cash flow, about 13x earnings, 14% analyst upside; RSI 40.", "Buybacks; higher oil", "Oil price drop", (-15,8,21), 'High', 'Core energy'),
 ('LNG', "Cheniere: US gas exports on long contracts; joins the S&P 500 before the Dec 21 open. 3% off its high (RSI 66).", "S&P 500 inclusion; new export capacity", "Gas price swings", (-15,6,20), 'Medium', 'Steady'),
 ('FANG', "Diamondback: low-cost Permian producer at about 8.6x earnings, 31% analyst upside.", "Buybacks; higher oil", "Oil price drop", (-22,12,32), 'Medium', 'Value'),
 ('EOG', "EOG: about 9x earnings, revenue +43%, 10% off its high.", "Buybacks", "Oil price drop", (-16,7,22), 'Medium', 'Value'),
]
P[('long','nrg','SGX')] = [
 ('BN4.SI', "Keppel: energy infrastructure, data centres and asset management at about 15x earnings; 41% analyst upside.", "Asset sales; M1 deal terms", "Execution", (-13,10,22), 'Medium', 'Value'),
 ('5E2.SI', "Seatrium S$1.26, RSI 13 and -35% in a month. About 9x earnings and 82% analyst upside, but no floor yet.", "New orders; higher oil", "Order book shrinking; contract delays", (-22,8,30), 'Speculative', 'Recovery, falling knife'),
 ('RE4.SI', "Geo Energy S$0.455, -3% Monday; about 7.4x earnings, 83% analyst upside.", "Firm energy prices", "Indonesian policy risk; volatile", (-35,8,40), 'Speculative', 'Rebound'),
 ('5LY.SI', "Marco Polo Marine flat at S$0.10 after a profit warning; about 9x earnings.", "FY results", "Profit falling; thin trading", (-30,5,30), 'Speculative', 'Broken growth'),
 ('5WH.SI', "Rex International in a long downtrend (-78% from its high); no setup.", "None", "Further losses", (-30,-5,20), 'Speculative', 'Avoid'),
]
P[('swing','nrg','US')] = [
 ('DVN', "Devon (RSI 45); about 8.5x earnings, 38% analyst upside; more oil-price leverage than the majors.", "Oil steadies above $80", "Oil price drop", (-10,5,14), 'Medium', 'Oil leverage'),
 ('FANG', "Diamondback -1% Monday (RSI 55).", "Higher oil; buybacks", "Oil price drop", (-10,4,12), 'Medium', 'Value'),
 ('OXY', "Occidental flat Monday; about 10x earnings, 18% off its high (RSI 36).", "Higher oil", "Debt; oil price drop", (-10,4,13), 'Medium', 'Oil leverage'),
 ('XOM', "Exxon flat Monday (RSI 40).", "Defensive bid", "Oil price drop", (-7,3,9), 'Medium', 'Quality'),
 ('MPC', "Marathon Petroleum: refiner at about 6.6x earnings (RSI 34); gains if crude falls.", "Refining margins", "Margin squeeze", (-10,4,13), 'Medium', 'Refiner hedge'),
]
P[('intraday','nrg','US')] = [
 ('LNG', "Near its high; S&P 500 inclusion ahead.", "Index buying", "Gas price swings", (-2.5,0.2,2.5), 'Medium', 'Index add'),
 ('OXY', "Flat Monday while the market fell.", "Oil bid on Gulf attacks", "Oil fades", (-2.5,0.1,2.5), 'Medium', 'Range'),
 ('XOM', "Flat Monday.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'High', 'Defensive'),
 ('CVX', "-0.1% Monday.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'High', 'Defensive'),
 ('DVN', "-0.5% Monday.", "Oil bid", "Oil fades", (-3,0.1,3), 'Medium', 'Range'),
]
P[('swing','nrg','SGX')] = [
 ('BN4.SI', "Keppel -1.3% (RSI 25).", "Deal details", "Execution", (-7,3,10), 'Medium', 'Oversold rebound'),
 ('5E2.SI', "Seatrium +0.8% Monday from RSI 13.", "Oversold bounce; orders", "More selling", (-12,4,14), 'Speculative', 'Oversold bounce'),
 ('RE4.SI', "Geo Energy -3% Monday, +6% in five days.", "Firm coal prices", "Gives back gains", (-20,3,20), 'Speculative', 'Pullback'),
 ('5LY.SI', "Marco Polo Marine flat.", "Results detail", "More selling", (-15,2,15), 'Speculative', 'Post-warning'),
 ('5WH.SI', "Rex International: no setup.", "None", "Further losses", (-12,-2,8), 'Speculative', 'Avoid'),
]
P[('intraday','nrg','SGX')] = [
 ('5E2.SI', "Rose 0.8% from RSI 13.", "Next session: bounce", "More selling", (-4,0.2,4), 'Speculative', 'Bounce'),
 ('BN4.SI', "Fell 1.3%.", "Next session", "Trend down", (-2,0.1,2), 'Medium', 'Range'),
 ('RE4.SI', "Fell 3%.", "Next session", "More selling", (-6,0,6), 'Speculative', 'Pullback'),
 ('5LY.SI', "Flat.", "Next session", "Thin trading", (-5,0,5), 'Speculative', 'Range'),
 ('5WH.SI', "Penny stock in a downtrend; avoid.", "None", "Further losses", (-5,-1,4), 'Speculative', 'Avoid'),
]

IPO_LIST = [
 # sym, name, ipo_date, ipo_price, sector, status
 ('ANT','Anthropic (Nasdaq: ANT; priced $83; record $122.18 intraday Dec 3; ~303M more insider shares unlock Dec 15; not in our price feed)','2026-11-19',83.00,'ai','Listed'),
 ('TRCX','Tracx Logis ($18-22; ~$20M; Roth Capital; expected week of Dec 7 per IPOScoop - Renaissance shows no pricings that week)','2026-12-07',None,'ai','Expected'),
 ('RGNA','RegenLab USA (Nasdaq; $6-8; ~$18M; StoneX; date not public)','2026-12-14',None,'hc','Expected'),
 ('YHTE','Primagrove ($4-6; ~$30.5M; expected week of Dec 21 per IPOScoop)','2026-12-21',None,'fin','Expected'),
 ('RACV','Research Alliance Corp. V (SPAC; priced $10, closed day one at $10.33)','2026-12-02',10.00,'hc','Listed'),
 ('FBLLU','Football Manager SPAC (8M units at $10; was expected Dec 4; pricing not confirmed)','2026-12-04',10.00,'fin','Expected'),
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
 ('SPCX','SpaceX (merger talks with Tesla ended Dec 7)','2026-06-12',135.00,'ai','Listed'),
 ('KLAR','Klarna','2025-09-10',40.00,'fin','Listed'),
 ('FIG','Figma','2025-07-31',33.00,'ai','Listed'),
 ('CHYM','Chime','2025-06-12',27.00,'fin','Listed'),
 ('CRCL','Circle','2025-06-05',31.00,'fin','Listed'),
 ('CRWV','CoreWeave','2025-03-28',40.00,'ai','Listed'),
]

SERENITY = {'NVDA','SPCX','AXTI','LITE','COHR','NBIS','MU','AVGO','AAOI','AEHR','GLW','SNDK','POET','IREN','TSEM','MRVL','AMD','ARM','INTC','TSM','CRDO','CRWV','ORCL','HOOD'}

# Dec 8 run: trackserenity.com and semiconstocks.com could not be opened (fetch not approved in this unattended run); x.com blocks fetching.
# The three newest posts below come from web-search snippets of the X posts (time from the post ID); nothing dated Dec 5-7 turned up.
# Older entries: via trackserenity.com (Dec 4 run).
X_POSTS = [
 ('2026-12-04T10:44','LITE COHR', "Via search snippet: says the laser shortage is a multi-year bottleneck; the best window for new laser makers to get qualified is 2026-2027, after which lower-power lasers come too late while demand for higher-power parts stays heavy."),
 ('2026-12-03T19:53','NVDA', "Via search snippet: backs Huang's argument that it helps the US when the world builds on American technology, comparing it to US dependence on Chinese rare earths in reverse."),
 ('2026-12-03T05:36','', "Via search snippet: a short reply calling a Cloudflare CEO comment a 'pretty urgent signal'."),
 ('2026-12-02T17:50','LITE MRVL', "Via tracker: reads Marvell's comments as hinting hyperscaler capex growth slows to ~15-20% from 2028, which markets may dislike; still bullish on optical supply chains as 800G/1.6T demand grows."),
 ('2026-12-02T14:07','AAOI AXTI HOOD LITE NBIS', "Via tracker: says funds have approached him and he turned down offers to run one; reviews his themes (photonics, memory, neoclouds, bottlenecks), admits Q3 deleveraging and trusting AAOI management hurt, and saves new ideas for 2027."),
 ('2026-12-01T16:43','', "Via tracker: says Swedish investors undervalue Sivers' growth; sees a path to ~$2B yearly revenue from the laser shortage and expects a US listing to help a re-rating."),
 ('2026-12-01T16:25','NBIS', "Via tracker: notes AI stocks from Nebius to smaller names started December well and asks if a Santa rally is coming."),
 ('2026-12-01T14:06','NVDA MU TSM GLW LITE', "Via tracker: Nvidia news roundup (partner deals, orbital computing, up to $500B of US infrastructure with suppliers) and shares Huang's opening statement to Congress."),
 ('2026-12-01T13:42','AEHR', "Via tracker: says Aehr won its first order from photonics maker OpenLight."),
 ('2026-12-01T03:36','COHR LITE NVDA', "Via tracker: argues high-power lasers for co-packaged optics are worth far more per unit than pluggable lasers; says Lumentum and Coherent capacity is mostly allocated to that."),
]

EVENTS = [
 ('2026-12-04','Macro','S&P -1.47% to 7,297.07; QQQ -2.6%, SPY -1.5%, DIA -0.8%', "November payrolls -6,000 vs ~+86,000 expected; unemployment 4.0%; Sep-Oct revised down 78,000. Chip ETF -6.6%."),
 ('2026-12-04','AI','Nvidia delays its 10-Q; stock -7.8% to $138.81', "Late-filing notice cites material weaknesses in internal controls and a board probe of relationships involving Huang and ex-EVP Puri and possible export-rule breaches. Past control conclusions 'should no longer be relied upon'."),
 ('2026-12-04','AI','AI cloud sell-off: CoreWeave -12%, Nebius -11.5%, IREN -11%, Oracle -9.4%', "WSJ: OpenAI ended November near $50B annualised revenue, about 20% under its internal goal. Arm -10%, AMD -8%, Broadcom -7.8%."),
 ('2026-12-04','Finance','SEC charges Freedom Holding and its CEO with fraud; stock -25%', "The company says the allegations lack merit."),
 ('2026-12-04','SGX','STI -0.13% to 5,008.41', ""),
 ('2026-12-07','Macro','Stocks fall again: S&P ~-1.1%, Nasdaq ~-1.6% (intraday)', "Nvidia ~-6% more; memory hit hardest (SanDisk ~-11%, Micron ~-8%). Tesla ~-10% after SpaceX merger talks ended; SpaceX ~-2%. 10-yr yield ~5.01%."),
 ('2026-12-07','Finance','Bitcoin back near $47.6K after a weekend low near $41.2K', "Coinbase +7.4%."),
 ('2026-12-07','Energy','Oil firm on tanker attacks near Fujairah', "Brent ~$93, WTI ~$84 in the morning (+1.4%); later reports had WTI lower. Sources disagree."),
 ('2026-12-07','SGX','STI -1.21% to 4,947.59', "Banks led losses: OCBC ~-2.9%, UOB ~-1.6%, DBS ~-1.4% (mid-afternoon). SGX closed before the US chip sell-off."),
 ('2026-12-08','Defence','AeroVironment results (date per Yahoo)', ""),
 ('2026-12-09','Macro','Fed rate decision (Dec 8-9)', "CME (Dec 4): 94.6% odds of a 25bp hike, 5.4% for 50bp. Includes new projections."),
 ('2026-12-09','AI','Broadcom Q4 results (after the close)', "Nvidia's 10-Q extension runs about five days from the Dec 4 notice."),
 ('2026-12-10','Macro','US November CPI', ""),
 ('2026-12-10','AI','Ciena results; TSMC November sales', "Nvidia's records-preservation confirmation due to Senate Banking."),
 ('2026-12-14','AI','Oracle results (date per Yahoo)', ""),
 ('2026-12-15','IPO','Anthropic lock-up: ~303M more insider shares', "Per the prospectus, as reported."),
 ('2026-12-17','AI','Micron FQ1 results (date per Yahoo)', "Senate Banking hearing with Commerce Secretary Lutnick; subpoena authorised if he does not appear."),
 ('2026-12-21','Energy','Cheniere joins the S&P 500 before the open', "Roivant also joins."),
]
