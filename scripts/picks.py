# Analyst picks for 2026-12-25 SGT, run Fri Dec 25 06:11 SGT (Christmas; snapshot 2026-12-24 19:06 UTC: US = Thu Dec 24 half-day,
# quotes at 12:55pm ET just before the 1pm close; SGX = Thu Dec 24 half-day close at noon SGT).
# Fields: sym, thesis, catalyst, risk, (low, base, high) % expected move, conviction, setup
# Horizons: long = 12 months, swing = ~4 weeks, intraday = next session (US and SGX both reopen Mon Dec 28), ipo = 6 months.
# Feed note: the US previous-close bug is fixed; "today" now is Thursday's one-day move for all names.
# Thu Dec 24 US close (Company Chronicle; StockTitan): S&P 500 +0.7% to 7,430.93; Nasdaq +0.6% to ~25,187; Dow +0.9% to 50,539.15;
#   Russell 2000 +0.5%; VIX ~14.9. Bessent and Greer extended the US-China trade truce to Jul 10, 2027 (from Jan 10); China confirmed.
#   Trump told NBC he will sign the chip-export bill "soon" and ruled out a veto, reversing Wednesday's doubts. Chip index -0.9% (StockTitan).
#   10-yr ~5.03%. Sources conflict on oil prices. Rare-earth stocks recovered from early losses (MP +3.8%).
# SGX Thu Dec 24 half-day: STI closed above 4,825 (Business Upturn headline; article could not be read).
# Our feed's biggest moves Thursday: Lycia +9.7%, Electra +9.3%, IREN +8.6% and NuScale +6.1% (no company news found for either), Axon +4%;
#   AXT -4%, Aehr -3.7%, Tower -3.7%, AEM -2.8%.
# Next: US and SGX shut Fri Dec 25; both reopen Mon Dec 28; iEdge Next 50 changes Dec 28; New Year's Day closed.
P = {}

# ---------- AI & chips ----------
P[('long','ai','US')] = [
 ('TSM', "Makes almost every leading AI chip, whoever designs it. ~$349 (-0.3% Thursday), 28% off its high at about 15x forward earnings; analysts see ~70% upside. Little direct China exposure in the export bill.",
  "Q4 results Jan 14", "Taiwan geopolitics; export bill pressures allies", (-24,13,36), 'High', 'Core holding'),
 ('AVGO', "Broadcom ~$398 (-0.3%); revenue +97%, 17% off its high, about 13x forward earnings. Custom chips for US clouds, not China.",
  "Custom-chip ramps (OpenAI, Anthropic, Meta); Q1 results (Mar 3)", "Overbought (RSI 82); AI hardware selling", (-25,11,38), 'High', 'Leader, results confirmed'),
 ('MU', "Micron ~$761 (-1.3%), about 4x forward earnings; revenue +366% and HBM sold out for 2027. -11.5% in five days.",
  "HBM supply deals; buyback", "Memory pricing turns; export rules", (-45,10,50), 'Medium', 'Cycle leader, more risk'),
 ('NVDA', "Nvidia ~$142 (+0.7%), 41% off its high at about 9x forward earnings. Trump now says he will sign the export bill, so China sales stay at risk; probe and S&P downgrade remain.",
  "CES (Jan); Q4 results Feb 24", "Bill signed and China retaliates; probe findings", (-36,12,48), 'Medium', 'Cheap leader under a cloud'),
 ('ASML', "Only maker of the most advanced chip-printing machines; ~$1,346 (-1.4%), 32% off its high. The bill pushes the Netherlands to tighten China sales.",
  "Q4 orders Jan 27", "Lost China orders; machine delays", (-25,8,30), 'Medium', 'Quality, policy risk'),
]
P[('long','ai','SGX')] = [
 ('V03.SI', "Venture S$14.55 (+0.6% Thursday), 22% off its high; net cash, low swings. Analysts see ~29% upside.",
  "FY results (Feb 25)", "Slow revenue growth (+7%)", (-12,10,24), 'High', 'Steady value'),
 ('5DD.SI', "Micro-Mechanics S$2.32 (+0.4%): revenue +45%, 40% off its high.",
  "Q1 FY27 results; chip recovery", "Small and thinly traded", (-24,10,36), 'Medium', 'Growth at a discount'),
 ('558.SI', "UMS S$1.67 (-0.6%); revenue +61%, 43% off its high. Parts for chip-equipment makers, which the US bill targets in China.",
  "Chip-equipment spending outlook", "Bill signed; US equipment names weak", (-32,9,42), 'Medium', 'Equipment supplier'),
 ('E28.SI', "Frencken flat at S$1.64 on 2x volume; modules for chip and medical equipment, 54% off its high.",
  "Equipment recovery", "Flat revenue", (-26,9,36), 'Medium', 'Recovery'),
 ('AWX.SI', "AEM -2.8% to S$4.60 on 4.1x volume; RSI 27, 59% off its high. Analyst targets look stale after the Jefferies cut.",
  "Court filings; FY results (Feb)", "Cohu lawsuit; share loss to Advantest", (-45,4,48), 'Speculative', 'Downgraded, legal overhang'),
]
P[('swing','ai','US')] = [
 ('TSM', "TSMC ~$349 (RSI 46), flat over the month; results Jan 14 are the next test.", "Q4 results Jan 14", "More export news", (-11,3.5,12), 'Medium', 'Pullback in leader'),
 ('MU', "Micron -11.5% in five days to ~$761 (RSI 54) at about 4x forward earnings.", "HBM news; dip buyers", "Memory selling continues", (-16,4,18), 'Medium', 'Pullback in uptrend'),
 ('AVGO', "Broadcom +32% in a month; RSI 82 is stretched.", "Target raises", "Overbought; sector selling", (-12,1.5,11), 'Medium', 'Relative strength, stretched'),
 ('NVDA', "+0.7% Thursday (RSI 52) even after Trump said he will sign the bill; truce extension helps.", "CES (Jan)", "China countermeasures; probe headlines", (-15,3,16), 'Medium', 'Rebound, headline risk'),
 ('PLTR', "Palantir at its high (RSI 76). Software, so the export bill matters less.",
  "Government contracts", "Valuation (81x); overbought", (-14,2,13), 'Medium', 'Rotation within AI'),
]
P[('swing','ai','SGX')] = [
 ('V03.SI', "Venture +0.6% on 1.4x volume (RSI 60); low swings.", "Defensive bid", "Profit-taking", (-5,2,7), 'High', 'Defensive'),
 ('558.SI', "UMS -0.6% on 1.6x volume (RSI 44).", "Chip rebound", "Bill signed", (-11,2.5,11), 'Medium', 'Pullback'),
 ('5DD.SI', "Micro-Mechanics +0.4% (RSI 41).", "Results; chip recovery", "Thin trading", (-8,2.5,10), 'Medium', 'Range'),
 ('E28.SI', "Frencken flat on 2x volume (RSI 45).", "Chip rebound", "Flat revenue", (-9,2,10), 'Medium', 'Base building'),
 ('AWX.SI', "AEM RSI 27, -21% in a month on heavy volume.", "Washout bounce", "More downgrades; lawsuit", (-15,2,16), 'Speculative', 'Oversold'),
]
P[('intraday','ai','US')] = [
 ('NVDA', "+0.7% Thursday; Monday is the first full session after Trump's signing pledge.", "Truce extension", "Signing or China countermeasure headlines", (-4,0.1,4), 'Medium', 'Range'),
 ('TSM', "-0.3% (RSI 46); less China exposure than US chip designers.", "Dip buying", "Export headlines", (-3,0.2,3), 'Medium', 'Range'),
 ('IREN', "IREN +8.6% to $13.73 on thin volume (0.8x); no company news found. 80% off its high, 6.7% daily swings.", "Follow-through", "Gives back a no-news jump", (-8,0,8), 'Speculative', 'Momentum spike'),
 ('AVGO', "-0.3%; RSI 82.", "Relative strength", "Profit-taking", (-3,0,3), 'Medium', 'Stretched leader'),
 ('PLTR', "+0.2%, at its high.", "Momentum", "Profit-taking", (-3,0.1,3), 'Medium', 'Relative strength'),
]
P[('intraday','ai','SGX')] = [
 ('V03.SI', "+0.6% on 1.4x volume.", "Next session (Mon)", "Small range", (-2,0.1,2), 'Medium', 'Defensive'),
 ('E28.SI', "Flat on 2x volume.", "Next session", "Small range", (-3,0.1,3), 'Medium', 'Range'),
 ('558.SI', "-0.6% on 1.6x volume.", "Next session: follows US chips", "Bill signing", (-3,0.1,3), 'Medium', 'Range'),
 ('5DD.SI', "+0.4%.", "Next session", "Thin trading", (-3,0,3), 'Medium', 'Range'),
 ('AWX.SI', "-2.8% on 4.1x volume; RSI 27.", "Next session: bounce try", "Lawsuit headlines", (-5,0,5), 'Speculative', 'Oversold'),
]

# ---------- Health ----------
P[('long','hc','US')] = [
 ('LLY', "Obesity-drug leader: revenue +39%, 7% off its high; +1.3% Thursday to ~$1,347 but RSI still 26.",
  "Orforglipron launch; Q4 results (Feb 3)", "Drug-price policy; new rivals", (-16,8,25), 'High', 'Defensive growth'),
 ('VRTX', "Vertex ~$525 (+0.6%): steady growth (+12%), 7% off its high, low swings; about 26x forward earnings.",
  "Pain-drug launch; kidney data", "Valuation", (-14,8,22), 'Medium', 'Steady growth'),
 ('MRK', "Merck ~$139 (+0.7%), about 16x forward earnings, 11% off its high; analysts see ~16% upside.",
  "Keytruda subcutaneous rollout", "Keytruda patent cliff (2028)", (-14,7,19), 'Medium', 'Value'),
 ('GILD', "Gilead ~$163 (+0.9%) holding last week's FDA-approval jump; about 16x forward earnings.",
  "Myeloma cell-therapy launch; Q4 results (Feb 9)", "Slow uptake; drug-price policy", (-14,8,22), 'Medium', 'New approval'),
 ('MDGL', "Madrigal ~$456 (-0.2%): liver drug Rezdiffra growing fast (revenue +50%); 24% off its high, ~52% analyst upside.",
  "Script data; EU rollout", "Competition from GLP-1 drugs", (-24,14,45), 'Medium', 'Growth'),
]
P[('long','hc','SGX')] = [
 ('Q0F.SI', "IHH runs hospitals across Asia; +2.2% to S$2.30, 25% off its high. Analysts see ~37% upside.", "Q4 results (Feb 25)", "Currency swings", (-12,10,24), 'Medium', 'Regional leader'),
 ('C2PU.SI', "Parkway Life REIT S$4.05 (+0.2%): hospital leases, 5% off its high, lowest swings in the group.", "Dividend; rent reviews", "US 10-yr above 5%", (-10,6,15), 'Medium', 'Defensive income'),
 ('H02.SI', "Haw Par (Tiger Balm) about 10x earnings with a large cash and investment pile; S$12.52 on 2.7x volume, 31% off its high.", "Results (Feb 25)", "Revenue down 8%", (-12,7,17), 'Medium', 'Value'),
 ('BSL.SI', "Raffles Medical +1.2% to S$0.845; 21% off its high.", "Results (Feb 22)", "Shrinking revenue (-7%)", (-10,7,17), 'Medium', 'Recovery'),
 ('AP4.SI', "Riverstone +1.4% to S$0.735 (RSI 38); new CEO since Dec 1.", "New CEO's plans", "Glove price competition", (-15,8,22), 'Medium', 'Value'),
]
P[('swing','hc','US')] = [
 ('LLY', "Defensive leader, 7% off its high; RSI 26 even after Thursday's +1.3%.", "Orforglipron news", "Money returns to chips", (-8,3,10), 'High', 'Oversold quality'),
 ('GILD', "RSI 32 but holding the approval gap.", "Launch news", "Gap fades", (-7,3,9), 'Medium', 'News momentum'),
 ('REGN', "Regeneron +0.6%, 1% off a record (RSI 61).", "Pipeline news", "At the average analyst target", (-9,2,9), 'Medium', 'Relative strength'),
 ('ABBV', "AbbVie +0.7% (RSI 56), 3% off its high; new obesity licence.", "Deal details", "Drug-price policy", (-7,3,9), 'Medium', 'Defensive'),
 ('INSM', "Sanofi agreed to pay $175 cash; the stock is ~$169.9, a 3.0% gap. Close expected H1 2027.", "Deal approvals", "Deal breaks (falls back toward ~$120)", (-30,1.5,5), 'Medium', 'Merger arbitrage'),
]
P[('intraday','hc','US')] = [
 ('LLY', "+1.3% Thursday; low swings (1.2% a day), RSI 26.", "Defensive bid", "Small range", (-2,0.2,2), 'High', 'Oversold bounce'),
 ('INSM', "Trades under the $175 cash offer.", "Spread narrows", "Deal risk", (-1,0.1,1), 'High', 'Merger arbitrage'),
 ('VKTX', "Viking +2.2% to $28.75, steadying after last week's -30% (RSI 41).", "Bounce", "More selling as buyout bets unwind", (-7,0,7), 'Speculative', 'Washout'),
 ('ABBV', "+0.7%; low swings.", "Defensive bid", "Small range", (-2,0.1,2), 'Medium', 'Defensive'),
 ('MRK', "+0.7% (RSI 36).", "Defensive bid", "Small range", (-2,0.1,2), 'Medium', 'Oversold defensive'),
]
P[('swing','hc','SGX')] = [
 ('Q0F.SI', "IHH +2.2% (RSI 46) off a long slide.", "Results", "Ringgit swings", (-6,3,9), 'Medium', 'Rebound'),
 ('C2PU.SI', "Parkway Life REIT (RSI 62).", "Defensive bid", "Rates", (-4,2,6), 'Medium', 'Defensive'),
 ('H02.SI', "Haw Par on 2.7x volume (RSI 44); cash-rich.", "Support", "Low growth", (-5,2,6), 'Medium', 'Value'),
 ('BSL.SI', "Raffles Medical +1.2% (RSI 65).", "Support", "Low growth", (-5,2,6), 'Medium', 'Range'),
 ('QC7.SI', "Q&M Dental -2.2% on 2x volume (RSI 69) after +7% in five days; no news found.", "Momentum", "Thin, small stock", (-8,1.5,10), 'Speculative', 'Volume spike fading'),
]
P[('intraday','hc','SGX')] = [
 ('Q0F.SI', "+2.2%.", "Next session (Mon)", "Gives back", (-2,0.1,2), 'Medium', 'Bounce'),
 ('C2PU.SI', "+0.2%.", "Next session", "Rate worries (US 10-yr 5%)", (-1.5,0,1.5), 'Medium', 'Defensive'),
 ('BSL.SI', "+1.2%.", "Next session", "Small range", (-1.5,0.1,1.5), 'Medium', 'Range'),
 ('AP4.SI', "+1.4%.", "Next session", "Small range", (-2,0.1,2), 'Medium', 'Range'),
 ('H02.SI', "+0.1% on heavy volume.", "Next session", "Small range", (-1.5,0,1.5), 'Medium', 'Range'),
]

# ---------- Finance ----------
P[('long','fin','US')] = [
 ('JPM', "Best-run US bank, about 12x forward earnings, 15% off its high (RSI 44); analysts see ~19% upside. +0.9% Thursday.", "Q4 results Jan 14", "10-yr above 5%; more Fed hikes", (-16,8,22), 'High', 'Core holding'),
 ('V', "Visa: steady growth (+13%), at a record (+1.4% Thursday). No chip, crypto or China exposure.", "Holiday spending", "Card-fee regulation", (-12,6,18), 'High', 'Defensive growth'),
 ('GS', "About 11x forward earnings, 29% off its high; +0.5% Thursday. Leads the big tech IPOs and deals.",
  "Q4 results Jan 19; deal fees", "Market swings hit deals", (-24,9,28), 'Medium', 'Cyclical value'),
 ('SE', "Sea: revenue +43%, $1B buyback; +18% in a month (RSI 69) but still 46% off its high. ~68% analyst upside.",
  "Q4 results (Mar 2)", "Credit costs at Monee; competition", (-30,15,50), 'Medium', 'Oversold growth'),
 ('NU', "Nubank +1.5% Thursday: revenue +34%, 28% off its high, about 13x forward earnings.", "Q4 results (Feb 24)", "Brazil credit; strong dollar", (-30,13,45), 'Medium', 'Growth at a discount'),
]
P[('long','fin','SGX')] = [
 ('D05.SI', "DBS S$61.13 (+0.5% on 2.6x volume); RSI 22, 22% off its high, ~25% analyst upside. Selling was about missed results and deposit costs, not credit.",
  "Q4 results (Feb 15); 81-cent quarterly dividend", "Margins keep shrinking; slower loans", (-12,9,18), 'High', 'Income leader on sale'),
 ('O39.SI', "OCBC S$24.86 (+0.3%; RSI 23); the only local bank to beat in Q3.",
  "Q4 results (Feb 26)", "Margin squeeze", (-11,8,16), 'Medium', 'Income'),
 ('U11.SI', "UOB +0.4% to S$34.14, 24% off its high; cut margin guidance.", "Fee recovery", "More credit provisions", (-12,7,17), 'Medium', 'Oversold income'),
 ('S68.SI', "SGX +0.7% to S$20.45 on 2x volume, 20% off its high; volatile markets lift its volumes.", "Monthly volume data", "Valuation (25x earnings)", (-12,8,18), 'Medium', 'Volatility winner'),
 ('AIY.SI', "iFAST +1.4% to S$7.37 on 2.8x volume: fintech platform, revenue +23%, 33% off its high; ~55% analyst upside.", "HK pension business", "Market-driven volumes", (-18,13,36), 'Medium', 'Growth'),
]
P[('swing','fin','US')] = [
 ('MA', "Mastercard +1.5% Thursday to a record (RSI 59).", "Holiday spending data", "Broad selling", (-7,2.5,7), 'High', 'Steady'),
 ('V', "Visa +1.4% to a record (RSI 63).", "Holiday spending data", "Broad selling", (-7,2.5,7), 'High', 'Steady'),
 ('JPM', "RSI 44; bank results start Jan 14.", "Results run-up", "Rates above 5%", (-9,3,9), 'Medium', 'Rebound into results'),
 ('GS', "RSI 50 into results.", "Results Jan 19", "Risk-off returns", (-10,3,11), 'Medium', 'Rebound'),
 ('SCHW', "Schwab +0.2%: higher rates lift its interest income; RSI 66, low swings.", "Monthly client metrics", "Market swings", (-8,3,9), 'Medium', 'Rate winner'),
]
P[('swing','fin','SGX')] = [
 ('D05.SI', "DBS RSI 22, +2.7% in five days on rising volume.", "Oversold bounce; dividend support", "Margin worries", (-6,3.5,8), 'High', 'Oversold income'),
 ('O39.SI', "OCBC RSI 23.", "Oversold bounce", "Margin squeeze", (-6,3,8), 'Medium', 'Oversold rebound'),
 ('U11.SI', "UOB RSI 32.", "Rebound", "Further downgrades", (-6,3,8), 'Medium', 'Oversold rebound'),
 ('AIY.SI', "iFAST +1.4% on 2.8x volume (RSI 56).", "Rebound", "Market-driven volumes", (-8,3,12), 'Medium', 'Oversold growth'),
 ('S68.SI', "SGX +0.7% on 2x volume (RSI 48).", "Volume data", "Valuation", (-6,3,9), 'Medium', 'Pullback'),
]
P[('intraday','fin','US')] = [
 ('V', "+1.4%; low swings.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'High', 'Defensive'),
 ('MA', "+1.5%, at a record.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'High', 'Defensive'),
 ('JPM', "+0.9%; RSI 44.", "Bounce continues", "Rates above 5%", (-2,0.2,2), 'Medium', 'Bounce'),
 ('COIN', "Coinbase +3.5% to $101.67, +9.5% in five days; regulators weighing softer stablecoin rules (CryptoProwl headline).", "Follow-through", "Crypto weakness", (-5,0,5), 'Speculative', 'Momentum'),
 ('NU', "+1.5%, +13% in a month.", "Momentum", "Brazil swings", (-3.5,0.1,3.5), 'Medium', 'Trend'),
]
P[('intraday','fin','SGX')] = [
 ('D05.SI', "+0.5% on 2.6x volume (RSI 22).", "Next session (Mon)", "Selling resumes", (-2,0.1,2), 'High', 'Bounce'),
 ('O39.SI', "+0.3%.", "Next session", "Margin worries", (-2,0.1,2), 'Medium', 'Bounce'),
 ('U11.SI', "+0.4%.", "Next session", "Margin worries", (-2,0.1,2), 'Medium', 'Bounce'),
 ('AIY.SI', "+1.4% on 2.8x volume.", "Next session", "Risk-off", (-3,0.1,3), 'Medium', 'Momentum'),
 ('S68.SI', "+0.7% on 2x volume.", "Next session", "Small range", (-2,0.1,2), 'Medium', 'Range'),
]

# IPO tab (6-month view), all markets
P[('ipo','all','US')] = [
 ('SPCX', "SpaceX ~$155 (+0.1% Thursday), 15% above its $135 IPO price (RSI 77); held up after its main lock-up ended Dec 8.",
  "Starship progress; Colossus 3 data centre; orbital data-centre plans", "Valuation (57x); heavy capex; AI funding scare", (-35,9,42), 'Medium', 'Mega-cap IPO'),
 ('CHYM', "Chime (IPO $27) ~$34.0 (+0.3%), 26% above its IPO price, 7% off its high. No chip exposure.",
  "Member growth; Q4 results (Feb 24)", "Fintech credit cycle", (-20,7,25), 'Medium', 'Post-IPO uptrend'),
 ('ASBH', "American Savings Bank (IPO $16) at $18.19 (+0.8%); low swings for a new stock, about 10x forward earnings.",
  "Q4 results", "Bank-sector selling", (-14,5,15), 'Medium', 'Steady post-IPO'),
 ('OIG', "Orion180 Insurance (IPO $12) +4% to $10.37: revenue +58%, about 14x forward earnings.",
  "Q4 results", "Catastrophe losses; small float", (-25,12,38), 'Medium', 'Below IPO price'),
 ('LYCA', "Lycia Therapeutics (IPO $18) +9.7% to $46.59, near its high and +50% in a month; ~21% analyst upside left.",
  "Pipeline updates", "Spike reverses; small float", (-45,0,40), 'Speculative', 'Parabolic'),
]

# ---------- Power & grid (data-center power) ----------
P[('long','pwr','US')] = [
 ('GEV', "GE Vernova ~$816 (+0.1%): gas turbines and grid gear sold out for years, revenue +27%. 31% off its high; ~35% analyst upside.", "Q4 results Jan 27", "AI-funding doubts; valuation (31x)", (-28,11,38), 'High', 'Quality at a discount'),
 ('VST', "Vistra ~$149 (+0.7%), +10% in five days after its nuclear-study news. About 15x forward earnings, 17% off its high.",
  "Amazon/X-Energy project details; power deals", "Project is only a study; RSI 72", (-25,10,33), 'High', 'Value with a catalyst'),
 ('CEG', "Constellation ~$281 (-0.4%); beat Q3 and raised guidance. 23% off its high.", "New long-term power deals", "Data-centre politics; PJM rules", (-22,9,28), 'Medium', 'Beat and raise'),
 ('PWR', "Quanta builds the grid: revenue +57%, 15% off its high; +0.7% Thursday. Less tied to any one AI customer.", "Utility capex plans", "Valuation (31x)", (-25,8,30), 'Medium', 'Grid builder'),
 ('ETN', "Eaton flat at ~$336: electrical gear for data centres and utilities, 27% off its high; ~30% analyst upside.", "Q4 results Feb 2", "Data-centre orders slowing", (-22,10,28), 'Medium', 'Quality at a discount'),
]
P[('long','pwr','SGX')] = [
 ('U96.SI', "Sembcorp +0.6% to S$6.45 on 2x volume after the JPMorgan upgrade run; about 10x earnings, but RSI 86 and only ~5% below analyst targets.", "New contracts", "Overbought; little upside to targets", (-12,5,15), 'High', 'Upgraded value'),
 ('BN4.SI', "Keppel +0.5% to S$8.76: power, data centres and asset management; 34% off its high.", "M1 deal terms; asset sales", "Execution", (-14,10,25), 'Medium', 'Value'),
 ('DCRU.SI', "Digital Core REIT flat at US$0.445: US data-centre REIT, cheap on earnings; RSI 69.", "Leasing news", "US 10-yr above 5%", (-18,9,26), 'Medium', 'Deep value'),
 ('AJBU.SI', "Keppel DC REIT +0.5% to S$2.07: data-centre rents, 13% off its high.", "Dividend", "Rates", (-10,7,17), 'Medium', 'Income'),
 ('544.SI', "CSE Global flat at S$0.81; electrification and data-centre work, 55% off its high. Leaves the iEdge Next 50 on Dec 28.", "New orders", "Index-exit selling; small and volatile", (-30,10,45), 'Speculative', 'Recovery'),
]
P[('swing','pwr','US')] = [
 ('VST', "Vistra +10% in five days (RSI 72).", "Project details", "Overbought", (-12,3,14), 'Medium', 'News momentum'),
 ('GEV', "Flat Thursday (RSI 55); 31% off its high.", "AI-power rebound", "Rally fades", (-13,3.5,14), 'Medium', 'Pullback'),
 ('NRG', "NRG +1.3%, +21% in a month (RSI 70).", "Power deals", "Power prices", (-13,3,14), 'Medium', 'Trend'),
 ('CEG', "-0.4% (RSI 69).", "Power deals", "Data-centre politics", (-12,3,13), 'Medium', 'Rebound'),
 ('NEE', "NextEra +0.5%: lowest swings in the group; RSI 37.", "Defensive rotation", "Rates above 5%", (-6,2,7), 'Medium', 'Oversold defensive'),
]
P[('swing','pwr','SGX')] = [
 ('BN4.SI', "Keppel +0.5% (RSI 58).", "Deal details; asset sales", "Execution", (-7,3,10), 'Medium', 'Rebound'),
 ('AJBU.SI', "Keppel DC REIT +0.5% (RSI 60).", "Dividend support", "Rates", (-5,2,6), 'Medium', 'Range'),
 ('DCRU.SI', "Digital Core REIT +7% in five days (RSI 69).", "Support", "US rates", (-9,2,8), 'Medium', 'Trend'),
 ('U96.SI', "Sembcorp RSI 86 after the upgrade run.", "Contract news", "Profit-taking", (-6,0.5,6), 'Medium', 'Overbought'),
 ('544.SI', "CSE Global flat; index exit Dec 28.", "New orders", "Index-exit selling", (-15,1,14), 'Speculative', 'Base building'),
]
P[('intraday','pwr','US')] = [
 ('VST', "+0.7%; +10% in five days.", "Follow-through", "Profit-taking", (-3,0.1,3), 'Medium', 'Holding gains'),
 ('SMR', "NuScale +6.1% to $3.04, +13% in five days; no company news found. 85% off its high.", "Follow-through", "Fades; dilution", (-8,0,8), 'Speculative', 'Bounce from lows'),
 ('NEE', "+0.5%; low swings (RSI 37).", "Defensive bid", "Rates", (-1.5,0.1,1.5), 'Medium', 'Defensive'),
 ('GEV', "Flat.", "Dip buying", "AI hardware selling", (-3,0.1,3), 'Medium', 'Range'),
 ('NRG', "+1.3% (RSI 70).", "Momentum", "Profit-taking", (-3,0.1,3), 'Medium', 'Trend'),
]
P[('intraday','pwr','SGX')] = [
 ('U96.SI', "+0.6% on 2x volume; RSI 86.", "Next session (Mon)", "Overbought", (-2,0,2), 'Medium', 'Momentum'),
 ('BN4.SI', "+0.5%.", "Next session", "Small range", (-2,0.1,2), 'Medium', 'Range'),
 ('AJBU.SI', "+0.5%.", "Next session", "Rate worries for REITs", (-1.2,0,1.2), 'Medium', 'Range'),
 ('DCRU.SI', "Flat.", "Next session", "Thin trading", (-2.5,0,2.5), 'Medium', 'Range'),
 ('544.SI', "Flat on 1.3x volume; leaves the Next 50 on Monday.", "Next session", "Index selling", (-4,-0.3,4), 'Speculative', 'Index exit'),
]

# ---------- Defence & industrials ----------
P[('long','def','US')] = [
 ('GE', "GE Aerospace +1.2% to ~$360: jet-engine services boom, revenue +16%, 6% off its high.", "Q4 results Jan 21", "Valuation (39x)", (-16,10,26), 'High', 'Quality'),
 ('RTX', "RTX +0.9% to ~$211: missiles and engines, revenue +11%, steady; 6% off its high. Mideast tension keeps air-defence demand high.", "Q4 results Jan 26", "Engine issues; Mideast easing", (-12,9,23), 'High', 'Core defence'),
 ('HWM', "Howmet +0.9%: jet-engine parts, revenue +29%; 15% off its high, +19% in a month.", "Aerospace build rates", "Valuation (38x)", (-20,11,30), 'Medium', 'Growth at a discount'),
 ('LHX', "L3Harris: space and missile sensors, 27% off its high; flat Thursday, +6% in five days.", "Golden Dome contracts", "Budget fights", (-15,11,28), 'Medium', 'Value'),
 ('AVAV', "AeroVironment -1.6% but +51% in a month after a beat and raise (backlog $2.0B); still 66% off its high.", "Drone and counter-drone orders", "Overbought (RSI 67); volatile", (-32,10,42), 'Speculative', 'Turnaround confirmed'),
]
P[('long','def','SGX')] = [
 ('S63.SI', "ST Engineering +0.3% to S$9.29 on 2.3x volume: record S$37.7B order book, revenue +11%; 19% off its high.", "Contract wins; FY results (Feb 26)", "Valuation (24x)", (-12,12,26), 'High', 'Quality on a dip'),
 ('BS6.SI', "Yangzijiang Shipbuilding +0.4% to S$4.52, about 7.6x earnings, revenue +36%; RSI 71, 14% off its high.", "New ship orders", "US port fees on Chinese ships", (-18,12,30), 'Medium', 'Value with momentum'),
 ('S59.SI', "SIA Engineering +0.4% to S$2.84: aircraft maintenance, 24% off its high.", "Air travel", "Revenue falling (-11%)", (-10,10,24), 'Medium', 'Recovery'),
 ('C52.SI', "ComfortDelGro about 14x earnings, flat Thursday.", "Overseas contracts", "Slow growth", (-10,7,16), 'Medium', 'Steady'),
 ('H22.SI', "Hong Leong Asia: engines and building materials at about 7.5x earnings, 52% off its high; flat on 1.6x volume.", "Results (Feb)", "China demand", (-28,14,50), 'Speculative', 'Deep value'),
]
P[('swing','def','US')] = [
 ('RTX', "RTX +7% in five days (RSI 58), low swings.", "Air-defence orders", "Money rotates to tech", (-6,2,7), 'Medium', 'Steady'),
 ('GD', "General Dynamics +0.3%, 4% off its high (RSI 53).", "Defence budget; jet deliveries", "Money rotates to tech", (-6,2.5,8), 'Medium', 'Trend'),
 ('NOC', "Northrop +6% in five days (RSI 47).", "Golden Dome; B-21", "Budget fights", (-7,2.5,8), 'Medium', 'Rotation into defence'),
 ('HWM', "Howmet +19% in a month (RSI 68).", "Aerospace build rates", "Profit-taking", (-9,3,10), 'Medium', 'Momentum'),
 ('KTOS', "Kratos -0.9% (RSI 63), 74% off its high; ~111% analyst upside.", "Drone contracts", "Dilution", (-18,4,20), 'Speculative', 'Rebound'),
]
P[('swing','def','SGX')] = [
 ('S63.SI', "ST Engineering +0.3% on 2.3x volume (RSI 61).", "Contract wins", "Holder selling", (-6,3.5,10), 'Medium', 'Trend'),
 ('BS6.SI', "Yangzijiang +0.4% (RSI 71).", "Orders", "Profit-taking; trade fees", (-8,2.5,10), 'Medium', 'Momentum'),
 ('S59.SI', "SIA Engineering +0.4% (RSI 65).", "Air travel", "Slow growth", (-6,2.5,7), 'Medium', 'Recovery'),
 ('C52.SI', "ComfortDelGro flat (RSI 48).", "Rebound", "Slow growth", (-6,2,6), 'Medium', 'Range'),
 ('H22.SI', "Hong Leong Asia flat on 1.6x volume (RSI 56).", "Bounce", "China demand", (-12,3,14), 'Speculative', 'Base building'),
]
P[('intraday','def','US')] = [
 ('AXON', "Axon +4% to $440.68 (RSI 71), +38% in a month; no single news item found.", "Momentum", "Profit-taking", (-4,0,4), 'Speculative', 'Overbought'),
 ('GE', "+1.2%.", "Follow-through", "Small range", (-2,0.1,2), 'Medium', 'Momentum'),
 ('RTX', "+0.9%; low swings.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'High', 'Defensive'),
 ('HII', "Huntington Ingalls +1.5%, +8.5% in five days.", "Shipbuilding budget", "Small range", (-2,0.1,2), 'Medium', 'Momentum'),
 ('GD', "+0.3%; low swings.", "Defensive bid", "Small range", (-1.5,0.1,1.5), 'Medium', 'Defensive'),
]
P[('intraday','def','SGX')] = [
 ('S63.SI', "+0.3% on 2.3x volume.", "Next session (Mon)", "Small range", (-2,0.1,2), 'Medium', 'Range'),
 ('BS6.SI', "+0.4%.", "Next session", "Profit-taking", (-2.5,0,2.5), 'Medium', 'Momentum'),
 ('S59.SI', "+0.4%.", "Next session", "Small range", (-1.5,0.1,1.5), 'Medium', 'Range'),
 ('C52.SI', "Flat.", "Next session", "Small range", (-2,0,2), 'Medium', 'Range'),
 ('H22.SI', "Flat on 1.6x volume.", "Next session", "Thin trading", (-3,0,3), 'Speculative', 'Range'),
]

# ---------- Energy (oil and gas) ----------
P[('long','nrg','US')] = [
 ('XOM', "Exxon ~$160 (+0.5%), about 13x forward earnings, 15% off its high; +6.6% in five days.", "Buybacks", "Oil falls back if Mideast risk eases", (-17,7,20), 'High', 'Core energy'),
 ('CVX', "Chevron ~$210 (+0.7%): revenue +35%, 11% off its high.", "Hess integration; buybacks", "Oil falls back", (-18,7,22), 'Medium', 'Core energy'),
 ('LNG', "Cheniere: US gas exports on long contracts, so less tied to crude; +1.5% Thursday, 5% off its high.", "New export capacity", "Gas price swings", (-15,7,20), 'Medium', 'Steady'),
 ('EOG', "EOG +1.3%: about 9x forward earnings, revenue +43%, 10% off its high.", "Buybacks", "Oil price drop", (-20,6,22), 'Medium', 'Value'),
 ('FANG', "Diamondback +1.6%: low-cost Permian producer at about 8.5x forward earnings; ~33% analyst upside.", "Buybacks", "Oil price drop", (-24,8,30), 'Speculative', 'Value, oil-sensitive'),
]
P[('long','nrg','SGX')] = [
 ('BN4.SI', "Keppel: energy infrastructure, data centres and asset management; 34% off its high, +0.5% Thursday.", "Asset sales; M1 deal terms", "Execution", (-13,10,22), 'Medium', 'Value'),
 ('5E2.SI', "Seatrium -1.4% to S$1.43 after a four-day run (+11% in five days, RSI 72); still 42% off its high. S$12.2B order book and ongoing buybacks.", "New orders; offshore wind work", "Gives back a no-news run; contract delays", (-24,8,30), 'Speculative', 'Recovery attempt'),
 ('RE4.SI', "Geo Energy +2.2% to S$0.47 on 1.5x volume; joins the iEdge Next 50 on Dec 28. About 7.4x forward earnings.", "Index buying; firm coal prices", "Indonesian policy risk; volatile", (-35,6,40), 'Speculative', 'Index add'),
 ('5LY.SI', "Marco Polo Marine S$0.102 (+1%) after a profit warning.", "FY results", "Profit falling; thin trading", (-30,3,30), 'Speculative', 'Broken growth'),
 ('5WH.SI', "Rex International flat at S$0.044; -77% from its high. No setup.", "None", "Further losses", (-32,-6,20), 'Speculative', 'Avoid'),
]
P[('swing','nrg','US')] = [
 ('SLB', "SLB +1.7%, +8.7% in five days (RSI 46); ~31% analyst upside.", "Oil bid", "Oil falls back", (-9,3,10), 'Medium', 'Rebound'),
 ('OXY', "Occidental +1.3% (RSI 42), 21% off its high.", "Oil bid", "Oil falls back", (-9,2.5,10), 'Medium', 'Rebound'),
 ('COP', "ConocoPhillips +0.7% (RSI 48).", "Oil bid", "Oil falls back", (-9,2.5,9), 'Medium', 'Oil momentum'),
 ('XOM', "Exxon +0.5% (RSI 46).", "Oil bid", "Oil falls back", (-7,2.5,7), 'Medium', 'Quality'),
 ('PSX', "Phillips 66 +0.8%: refiner, revenue +46%; RSI 52.", "Refining margins", "Demand slowdown", (-9,3,11), 'Medium', 'Refiner'),
]
P[('intraday','nrg','US')] = [
 ('HAL', "Halliburton +1.9%, +8.5% in five days (RSI 47).", "Follow-through", "Oil reverses", (-4,0.1,4), 'Speculative', 'Bounce'),
 ('DVN', "Devon +2%, +9.6% in five days.", "Follow-through", "Oil reverses", (-3,0.1,3), 'Medium', 'Momentum'),
 ('SLB', "+1.7%.", "Oil-service bid", "Small range", (-3,0.1,3), 'Medium', 'Momentum'),
 ('XOM', "+0.5%.", "Oil bid", "Oil eases", (-2,0.1,2), 'Medium', 'Range'),
 ('CVX', "+0.7%.", "Oil bid", "Oil eases", (-2,0.1,2), 'Medium', 'Range'),
]
P[('swing','nrg','SGX')] = [
 ('RE4.SI', "Geo Energy +2.2%; Next 50 inclusion Dec 28.", "Index buying", "Gives back after inclusion", (-15,3,18), 'Speculative', 'Index add'),
 ('5E2.SI', "Seatrium -1.4% (RSI 72) after four straight gains.", "Orders; buybacks", "No-news run fades", (-12,2,13), 'Speculative', 'Pullback after breakout'),
 ('BN4.SI', "Keppel +0.5% (RSI 58).", "Deal details", "Execution", (-7,3,10), 'Medium', 'Rebound'),
 ('5LY.SI', "Marco Polo Marine +1% (RSI 55).", "Results detail", "More selling", (-15,2,15), 'Speculative', 'Post-warning'),
 ('5WH.SI', "Rex International: penny stock in a downtrend.", "None", "Further losses", (-12,-2,8), 'Speculative', 'Avoid'),
]
P[('intraday','nrg','SGX')] = [
 ('RE4.SI', "+2.2% on 1.5x volume; index add Monday.", "Next session (Mon): index buying", "Sell-the-news", (-6,0,6), 'Speculative', 'Index add'),
 ('5E2.SI', "-1.4% after a four-day run.", "Next session", "Profit-taking", (-5,0,5), 'Speculative', 'Pullback'),
 ('BN4.SI', "+0.5%.", "Next session", "Small range", (-2,0.1,2), 'Medium', 'Range'),
 ('5LY.SI', "+1%.", "Next session", "Thin trading", (-5,0,5), 'Speculative', 'Range'),
 ('5WH.SI', "Flat; penny stock in a downtrend.", "None", "Further losses", (-5,-1,4), 'Speculative', 'Avoid'),
]

IPO_LIST = [
 # sym, name, ipo_date, ipo_price, sector, status
 ('ANT','Anthropic (Nasdaq: ANT; priced $83 vs $70-78 range; +10.9% Dec 23 to $152.91 after Jefferies top-pick call, per Motley Fool; next ~303M-share lock-up release Jan 5; not in our price feed)','2026-11-19',83.00,'ai','Listed'),
 ('LIS','LIS Technologies (Nasdaq; priced Dec 17 at $6, mid-range, ~$19M; +17.2% day one; +25% on Dec 24 after an NRC filing exemption, per StockTitan; not in our price feed)','2026-12-17',6.00,'pwr','Listed'),
 ('FFM','Fairmount Biotech Opportunities (stock-only SPAC; 7.5M shares at $10, ~$75M; Jefferies; trading from Dec 18 per IPOScoop)','2026-12-18',10.00,'hc','Listed'),
 ('LARSU','Laris Growth Acquisition (SPAC; 15M units at $10, ~$150M; BTIG; trading from Dec 18 per IPOScoop)','2026-12-18',10.00,'fin','Listed'),
 ('FFGG','FF Global Holdings (Nasdaq; $4-6; range set Dec 23 per StreetAlpha; no date)','2026-12-23',None,'fin','Filed'),
 ('YHTE','Primagrove ($4-6, 6.3M shares, ~$31.5M; MarketBeat dated Dec 21; Renaissance shows no IPOs for Christmas week; pricing not confirmed)','2026-12-21',None,'fin','Expected'),
 ('KACQ.U','Kartoon Studios Acquisition (SPAC; NYSE; 11.5M units at $10, ~$115M, dated Dec 16 on MarketBeat; pricing not confirmed)','2026-12-16',10.00,'fin','Expected'),
 ('RGNA','RegenLab USA (Nasdaq; 2.5M shares at $6-8; ~$18M; StoneX; dropped from MarketBeat and IPOScoop calendars)','2026-12-14',None,'hc','Expected'),
 ('JUDYU','Judys Acquisition (SPAC; ~$105M; tech, health and logistics; Arc Group Securities; filed week of Dec 7 per Renaissance)','2026-12-11',None,'fin','Filed'),
 ('MW','Tailored Brands (~$500M; refreshed filing with updated financials, per Renaissance Dec 11)','2026-12-11',None,'fin','Filed'),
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
 ('LYCA','Lycia Therapeutics (+9.7% Dec 24, near its high)','2026-10-23',18.00,'hc','Listed'),
 ('CTY','City Therapeutics (-26.5% in five days; +3% Dec 24)','2026-10-16',18.00,'hc','Listed'),
 ('AMRO','Amaero','2026-10-15',4.25,'ai','Listed'),
 ('IAM','Iambic Therapeutics (-10.8% in five days)','2026-10-15',16.00,'hc','Listed'),
 ('RTSN','Retension Pharmaceuticals','2026-10-09',12.00,'hc','Listed'),
 ('TRXB','TRex Bio','2026-10-09',14.00,'hc','Listed'),
 ('ACCV','Accelevation Holdings (+24% in five days)','2026-09-30',18.00,'ai','Listed'),
 ('ADRX','ADARx Pharmaceuticals','2026-09-25',17.00,'hc','Listed'),
 ('ETRA','Electra Therapeutics (+9.3% Dec 24 after -11.4% Dec 22)','2026-09-18',15.00,'hc','Listed'),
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

# Dec 25 run: x.com can't be fetched (robots). trackserenity.com shows "Updated Dec 23, 2026, 9:46 PM UTC" with posts to Dec 23 10:35; nothing dated Dec 24.
# Summaries are our own words; tickers are the tracker's tags. Dates are UTC.
X_POSTS = [
 ('2026-12-23','NVDA QCOM', "Via tracker (trackserenity): argues MediaTek was Nvidia's route into edge AI, which could pressure Qualcomm in robotics and edge markets; says he owns neither."),
 ('2026-12-23','AXTI COHR LITE', "Via tracker (trackserenity): restates the indium-phosphide substrate bottleneck behind AXT and says the congressional chip bill and possible Chinese countermeasures add supply risk for COHR and LITE."),
 ('2026-12-23','AGLT', "Via tracker (trackserenity): notes Agility Robotics is up 171% in a month and calls it his favourite US humanoid name; thinks humanoids only now became a 2027 theme."),
 ('2026-12-23','AXTI', "Via tracker (trackserenity): answers critics about drawdowns by pointing to large year-to-date gains in Sivers, IQE, AXT and Soitec."),
 ('2026-12-22','NVDA', "Via tracker (trackserenity): says Ibiden's substrate capacity is reportedly near sold out to about 2035, and argues upstream supply chains matter more than total AI capex."),
 ('2026-12-22','SIVE', "Via tracker (trackserenity): highlights a first $5.8M order for about 1M lasers from Sivers and sees laser demand growing to over 4B units a year by 2031."),
 ('2026-12-22','AMZN', "Via tracker (trackserenity): makes a case for Riber's chip-growth reactors, linked to STMicro's expansion tied to Amazon supply deals."),
 ('2026-12-19','HSAI', "Via tracker: points to Robosense's +309% robotics-lidar growth and Hesai's +51% as a read-through for robot demand; prefers Western lidar names."),
 ('2026-12-18','ANT GOOGL', "Via tracker (trackserenity): unsure on Anthropic's outlook against Google's resources; thinks Google ultimately wins."),
 ('2026-12-18','MU', "Via tracker (trackserenity): notes Avicena reportedly raised about $100M from Samsung and links optical memory to Micron and SK Hynix."),
 ('2026-12-18','AVGO LITE COHR AAOI', "Via tracker (trackserenity): lists a basket of continuous-wave laser makers, with a not-financial-advice note."),
 ('2026-12-16','MRVL LITE', "Via search snippet: says OmniVision buying Casela, plus a multi-billion Amazon supply deal, shows the most strategic AI companies sit upstream in lasers."),
]

EVENTS = [
 ('2026-12-23','Macro','S&P +0.8% to 7,378.44, Nasdaq +1.14% to 25,028.96, Dow +0.7% to 50,106.46', "Chips steadied after Tuesday's drop (AP). Oil eased after Trump said no immediate plan to attack Iran again. 10-yr ~5.03%; a hot PCE reading was cited."),
 ('2026-12-23','AI','Trump questions the chip-export bill', "Said it \"could spark a trade war\" (Motley Fool). He reversed course the next day."),
 ('2026-12-23','AI','Anthropic (ANT) +10.9% to $152.91', "Jefferies named it a top pick ($165 target); Wedbush's Ives raised his target to $200 (Motley Fool)."),
 ('2026-12-23','SGX','STI +0.46% to 4,806.12 (Longbridge via KuCoin)', "Banks +0.5-0.6%. Seatrium +7.4% to S$1.45 with no company news."),
 ('2026-12-24','Macro','Half-day: S&P +0.7% to 7,430.93, Nasdaq +0.6%, Dow +0.9% to 50,539.15, Russell +0.5%', "All 11 sectors up; VIX ~14.9. US-China trade truce extended to Jul 10, 2027 (Bessent, Greer; China confirmed). 10-yr ~5.03%. Sources: Company Chronicle, StockTitan."),
 ('2026-12-24','AI','Trump says he will sign the chip-export bill "soon"', "Told NBC it \"can cause lots of problems\" but ruled out a veto (StockTitan). Chip index -0.9%; AXT -4%, Aehr -3.7%, Tower -3.7%, AMD -1.3%; Nvidia +0.7%. China has threatened countermeasures, possibly rare-earth limits."),
 ('2026-12-24','Power','IREN +8.6%, NuScale +6.1%', "No company news found for either. LIS Technologies +25% after an NRC exemption (StockTitan)."),
 ('2026-12-24','SGX','Half-day: STI closed above 4,825 (Business Upturn headline)', "DBS +0.5% to S$61.13, IHH +2.2%, iFAST +1.4%; AEM -2.8% to S$4.60 on 4x volume (our feed)."),
 ('2026-12-25','Macro','Christmas: US, UK, European and SGX markets closed', ""),
 ('2026-12-28','SGX','iEdge Singapore Next 50 changes take effect', "Geo Energy, Bumitama Agri and Hutchison Port Holdings Trust in; CSE Global, UltraGreen.ai and Top Glove out."),
 ('2026-12-28','AI','Watch: chip-export bill signing and any Chinese response', "Trump said he would sign once it reaches him."),
 ('2027-01-01','Macro',"New Year's Day: US and SGX markets closed", ""),
 ('2027-01-05','IPO','Anthropic: next ~303M-share lock-up release', ""),
 ('2027-01-08','Macro','US December jobs report', ""),
 ('2027-01-10','Macro',"China's suspension of its Oct 2025 rare-earth export controls runs to this date", "The trade truce itself now runs to Jul 10, 2027 (StockTitan)."),
 ('2027-01-14','AI','TSMC Q4 results; JPMorgan, Citi, Wells Fargo, Morgan Stanley, BlackRock results', ""),
 ('2027-01-27','Macro','Fed meeting', "Markets priced ~80% odds of another 25bp hike (Newsquawk, mid-December)."),
]
