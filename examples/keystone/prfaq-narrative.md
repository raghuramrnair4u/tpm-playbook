# PR/FAQ: Project Keystone

*Written 2026-06-22 to secure charter approval. The press release is dated on the planned GA date. Quotes are illustrative.*

## Press release

### Meridian's delivery network now re-plans itself in minutes, not overnight
#### Planners, carriers and customers all work from one live plan, cutting cancelled truckloads by 40% and making delivery dates more trustworthy

**SEATTLE — 2027-09-15** — Meridian Commerce today completed the move of its entire middle-mile network to Keystone, a planning platform that updates the plan for 38 fulfillment centers, 12 sort centers and 140 carriers within 15 minutes of anything changing. Until now, the network was planned once a night.

Before Keystone, a plan built at 01:00 was out of date by mid-morning. When a carrier freed up a truck at 11:00, nobody could use it. Planners spent hours patching the plan in spreadsheets (about 3,400 changes a day), and nearly 1 in 13 accepted truckloads was cancelled late. Customers felt it as delivery dates that slipped: only 91% of promises were met.

Keystone listens to the network as it changes: packages ready to ship, a carrier releasing capacity, a late trailer. It re-plans only the affected region in seconds, then updates carrier tenders and customer delivery dates together.

"Our network finally moves at the speed our customers do," said the SVP of Fulfillment & Transportation Operations. "We go into peak with one plan everyone trusts."

Planners now work in a console that shows why the plan changed and lets them override it with a reason. Carriers receive tenders through an API or our EDI bridge within minutes instead of 4-hour batches.

"I used to start every shift rebuilding the plan in a spreadsheet. Now I spend that time on the exceptions that matter," said a West region network planner. *(Illustrative)*

All Meridian carriers keep working with no change required. Carriers that want faster tenders can join the carrier API program at any time.

## External FAQ (carriers)

**Q: Do I have to rebuild my integration?**
A: No. Carriers on EDI 204/990/214 keep working through the EDI bridge. Carriers that move to the API get tenders within 5 minutes and can release capacity in real time.

**Q: Will I get more cancellations while you switch over?**
A: Each region switches on a set date, announced at least 6 weeks ahead. Atlas stays available as a fallback. Our target is fewer cancellations from the first week of each wave.

**Q: How is my data protected?**
A: API partners authenticate with mutual TLS and OAuth 2.0. Driver data is encrypted at rest and in transit and covered by our SOC 2 controls.

## Internal FAQ

**Q: Why now?**
A: The Atlas Oracle license and hardware support end on 2028-01-31 ($3.1M a year to renew), and Atlas can't use intraday capacity. Peak 2027 is the last one we can safely run on it.

**Q: What does it cost, and what's the return?**
A: $46.0M through 2027 for about $83M a year in middle-mile savings, plus $3.1M a year in avoided Oracle cost. Payback is in the first year after GA. Finance owns the benefits methodology.

**Q: How will we know it worked?**
A: Six metrics, measured at GA + 90 days against a 13-week baseline: cost per package, carrier cancellations, promise accuracy, re-plan latency, planner overrides and Atlas retirement (see the charter).

**Q: What alternatives did we consider?**
A: (1) **Do nothing:** renew Oracle at $3.1M a year; problems persist and peak risk grows. (2) **Buy a commercial TMS planning module:** quoted at 26 months to integrate and can't plan cross-FC consolidation, our biggest savings lever. (3) **Lift-and-shift Atlas to the cloud:** solves the hardware problem, not the nightly batch. (4) **Build Keystone:** chosen.

**Q: What are the biggest risks, and what's the fallback?**
A: Solver speed at network scale (fallback: hybrid MILP plus heuristic); carrier onboarding pace (fallback: permanent EDI bridge); planner trust (fallback: shadow mode and objective parity before any cutover); peak timing (fallback: Atlas read-only and warm through peak).

**Q: Who else has to do work for this to succeed?**
A: 12 VP organizations. The biggest asks are Data Platform (streaming and lakehouse), Carrier Relations (onboarding), Transportation Technology (tender engine) and Network Operations (training 1,900 people).

**Q: What gets worse?**
A: For about 6 months, planners run two systems in shadow mode, and pilot sites carry extra hypercare load. Data Platform defers part of its warehouse migration by a quarter.

**Q: What happens if we're late?**
A: If GA slips past 2027-10-15, the remaining regions stay on Atlas through peak, and we pay $0.9M for a 6-month Oracle extension. That's survivable but expensive, which is why the work back plan protects an 8-day buffer before GA.
