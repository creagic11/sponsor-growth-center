"""Build data/delhi2027.json: a SIMULATED live-plan workspace for RANGREZ 2027, the Delhi
college festival in the Task 1 strategy deck (Challenge B: sponsorship cash).

Everything here is synthetic and labelled so in the app. The plan numbers come from the deck:
commitment (₹24L signed → ₹20.4L cash at 85%, stretch ₹27L), funnel and channel split, the
₹24L allocation by sponsor type, the five initiatives plus the title anchor (cash, budget,
hours), the property execution matrix (metric, success signal, trigger, action), the 8-week
roadmap, the scenario bridge, idea ranking, risks and the double-down / deprioritise / reject
calls. The week-4 pipeline is an invented but deliberately mixed picture so the dashboard and
the AI analyst have real decisions to make. Deterministic: same output every run.
"""
import json, random
from datetime import date, datetime, timedelta

random.seed(2027)
EVENT_START = "2027-04-09T10:00:00"
WEEK1 = date(2027, 2, 13)          # 8-week roadmap; week k ends on WEEK1 + 7k - 1; week 8 ends 9 Apr (festival day 1)
SIM_TODAY = "2027-03-12"           # end of week 4 (Propose), T-28

def d(week, dow=0, hour=11, minute=0):
    x = WEEK1 + timedelta(days=(week - 1) * 7 + dow)
    return datetime(x.year, x.month, x.day, hour, minute).strftime("%Y-%m-%dT%H:%M:%S")

def day(week, dow=0):
    return (WEEK1 + timedelta(days=(week - 1) * 7 + dow)).isoformat()

team = {
    "T11": ("Aanya Mehra", "Commercial lead"), "T12": ("Kabir Sethi", "Spotlight lead"), "T13": ("Ishita Rao", "Pronite lead"),
    "T14": ("Rohan Bajaj", "Connect lead"), "T15": ("Meher Gill", "Arena lead"), "T16": ("Dev Malhotra", "Samvedna and measurement lead"), "T17": ("Sara Khan", "Finance liaison"),
}
# Channel split (deck slide 1): accounts, wins and signed value per channel
campaigns = [
    dict(campaign_name="Warm referrals", channel="introduction", objective="Alumni, founder and faculty referrals to named budget owners",
         audience="Brands introduced by the alumni and founder network", owner_id="T11", sponsor_campaign_id="R1", budget_inr=35000, spend_inr=14000,
         plan=dict(accounts=30, conversations=20, proposals=14, wins=7, signed_inr=1250000)),
    dict(campaign_name="Inbound", channel="web_inbound", objective="Capture and qualify inbound sponsor enquiries",
         audience="Brands submitting the RANGREZ sponsor-interest page", owner_id="T12", sponsor_campaign_id="R2", budget_inr=30000, spend_inr=12000,
         plan=dict(accounts=20, conversations=12, proposals=8, wins=5, signed_inr=700000)),
    dict(campaign_name="Repeat sponsors", channel="email", objective="Tailored proposals to brands that sponsored Delhi fests before",
         audience="Brands seen on IFFD, Mecca, Tryst and Confluence sponsor lists", owner_id="T14", sponsor_campaign_id="R3", budget_inr=30000, spend_inr=10000,
         plan=dict(accounts=60, conversations=14, proposals=6, wins=2, signed_inr=250000)),
    dict(campaign_name="Local/regional", channel="in_person", objective="Visits to cafés, retail and regional brands near the campus",
         audience="Local and regional businesses in the North Campus and South Delhi catchment", owner_id="T15", sponsor_campaign_id="R4", budget_inr=25000, spend_inr=7000,
         plan=dict(accounts=40, conversations=16, proposals=8, wins=4, signed_inr=200000)),
]
for c in campaigns:
    c.update(owner_name=team[c["owner_id"]][0], planned_start_at=d(1, 0, 9), planned_end_at=d(6, 6, 18), created_at=d(1, 0, 8), status="active")

# Sponsor universe (deck slide 4): 12 key domains; allocation by sponsor type (slide 3)
segments = [
    dict(segment_id="S1", name="Banks & financial services", route="Banks & fintech", plan_signed_inr=600000, share_pct=25),
    dict(segment_id="S2", name="PSU, energy & oil companies", route="PSUs (oil)", plan_signed_inr=600000, share_pct=25),
    dict(segment_id="S3", name="Corporate, tech & mobility", route="Sponsor agencies", plan_signed_inr=500000, share_pct=21),
    dict(segment_id="S4", name="Alumni & founder network", route="Alumni network", plan_signed_inr=400000, share_pct=17),
    dict(segment_id="S5", name="Category partners", route="Category partners", plan_signed_inr=300000, share_pct=12),
]
domains = [("Food & Beverage", 20), ("Beauty & Care", 16), ("Fashion & Apparels", 12), ("Technology", 14), ("Gaming & Esports", 10),
           ("Finance & Banking", 14), ("Education", 12), ("Services", 12), ("Mobility", 12), ("Media", 10), ("Healthcare", 8), ("Retail", 10)]
def segment_for(domain, route):
    if domain == "Finance & Banking": return "S1"
    if route == "R3" and domain in ("Mobility", "Services") and random.random() < 0.6: return "S2"
    if route == "R1" and random.random() < 0.4: return "S4"
    if domain in ("Technology", "Mobility", "Services", "Education"): return "S3"
    return "S5"
stems = ["Saffron", "Indus", "Monsoon", "Peepal", "Lotus", "Yamuna", "Banyan", "Kesar", "Neem", "Chinar", "Amber", "Tulsi", "Coral", "Jasmine", "Teal", "Vetiver", "Garnet", "Mango", "Cobalt", "Juniper", "Marigold", "Pista"]
suffix = {"Food & Beverage": ["Foods", "Beverages", "Snacks"], "Beauty & Care": ["Beauty", "Care", "Botanics"], "Fashion & Apparels": ["Threads", "Label"],
          "Technology": ["Devices", "Labs"], "Gaming & Esports": ["Gaming", "Esports"], "Finance & Banking": ["Pay", "Finance"],
          "Education": ["Learning", "Academy"], "Services": ["Advisory", "Energy"], "Mobility": ["Motors", "Fuels"],
          "Media": ["Media", "Music"], "Healthcare": ["Wellness", "Health"], "Retail": ["Café", "Store"]}

# Named accounts that carry the week-4 story
named = [
    # brand, domain, segment, route, owner, initiative, property, value, stage path [(stage, week, dow)], negotiated value
    ("Brightline Capital", "Finance & Banking", "S1", "R1", "T11", "TITLE", "P01", 500000, [("prospecting", 1, 1), ("contacted", 1, 4), ("proposal_sent", 3, 2), ("negotiating", 4, 3)], 400000),
    ("Northstar Careers", "Education", "S3", "R1", "T12", "SPOTLIGHT", "P07", 100000, [("prospecting", 1, 3), ("contacted", 2, 0), ("proposal_sent", 2, 5), ("partner_confirmed", 3, 1)], None),
    ("Lumiere Beauty", "Beauty & Care", "S5", "R1", "T15", "ARENA", "P11", 100000, [("prospecting", 2, 0), ("contacted", 2, 3), ("proposal_sent", 3, 3), ("partner_confirmed", 4, 0)], None),
    ("Keystone Advisory", "Services", "S3", "R1", "T14", "CONNECT", "P18", 300000, [("prospecting", 2, 2), ("contacted", 3, 1), ("proposal_sent", 4, 1)], None),
    ("Ascend Talent Partners", "Services", "S4", "R1", "T12", "SPOTLIGHT", "P06", 100000, [("prospecting", 3, 0), ("contacted", 3, 3), ("proposal_sent", 4, 2)], None),
    ("Pixelcraft Devices", "Technology", "S3", "R1", "T13", "PRONITE", "P03", 150000, [("prospecting", 2, 4), ("contacted", 3, 2), ("proposal_sent", 4, 0), ("negotiating", 4, 4)], None),
    ("Kulhad & Co", "Food & Beverage", "S4", "R1", "T15", "ARENA", "P12", 75000, [("prospecting", 3, 1), ("contacted", 3, 5), ("proposal_sent", 4, 3)], None),
    ("Meridian Motors", "Mobility", "S3", "R1", "T13", "PRONITE", "P02", 300000, [("prospecting", 3, 2), ("contacted", 4, 1)], None),
    ("Frostbite Beverages", "Food & Beverage", "S5", "R1", "T13", "PRONITE", "P04", 100000, [("prospecting", 2, 3), ("contacted", 3, 0)], None),
    ("CoolBreeze Wellness", "Healthcare", "S5", "R1", "T15", "ARENA", "P14", 50000, [("prospecting", 4, 0)], None),
    ("Indus Petroleum", "Mobility", "S2", "R1", "T16", "SAMVEDNA", "P16", 300000, [("prospecting", 2, 1), ("contacted", 2, 4), ("proposal_sent", 4, 0)], None),
    ("Campus Bites", "Retail", "S5", "R2", "T15", "ARENA", "P15", 50000, [("prospecting", 1, 4), ("contacted", 2, 1), ("proposal_sent", 2, 4), ("partner_confirmed", 3, 0)], None),
    ("Respawn Esports", "Gaming & Esports", "S5", "R2", "T12", "SPOTLIGHT", "P08", 75000, [("prospecting", 3, 4), ("contacted", 4, 2)], None),
    ("VitalSip Nutrition", "Healthcare", "S5", "R2", "T12", "SPOTLIGHT", "P09", 50000, [("prospecting", 4, 1), ("contacted", 4, 4)], None),
    ("Ledgerly Pay", "Finance & Banking", "S1", "R3", "T13", "PRONITE", "P05", 75000, [("prospecting", 2, 1), ("contacted", 3, 0), ("proposal_sent", 4, 2)], None),
    ("Glide Rides", "Mobility", "S3", "R3", "T15", "ARENA", None, 150000, [("prospecting", 2, 0), ("contacted", 2, 4), ("lost", 3, 3)], None),
    ("Yamuna Power", "Services", "S2", "R3", "T16", "SAMVEDNA", "P17", 50000, [("prospecting", 3, 2), ("contacted", 4, 0)], None),
    ("Brew Lane Café", "Retail", "S5", "R4", "T12", "SPOTLIGHT", "P10", 50000, [("prospecting", 2, 2), ("contacted", 3, 1), ("proposal_sent", 3, 4), ("partner_confirmed", 4, 5)], None),
    ("PedalWorks Saket", "Retail", "S5", "R4", "T15", "ARENA", "P13", 75000, [("prospecting", 3, 0), ("contacted", 3, 4), ("proposal_sent", 4, 3)], None),
]
named_domain_count = {}
for n in named: named_domain_count[n[1]] = named_domain_count.get(n[1], 0) + 1

brands, contacts, interactions, qual, opps, opp_hist = [], [], [], [], [], []
bid = 0; iid = 0; aid = 0; hid = 0; qid = 0
first = ["Aarav", "Diya", "Ishaan", "Kavya", "Neel", "Riya", "Sana", "Vihaan", "Zoya", "Arjun", "Meera", "Tara", "Yash", "Anika", "Kabir", "Nisha"]
last = ["Sharma", "Kapoor", "Mehta", "Bhatia", "Malhotra", "Arora", "Chawla", "Khanna", "Suri", "Gill", "Bedi", "Sethi"]
titles = ["Brand Marketing Lead", "Partnerships Manager", "Campus Marketing Manager", "HR and Campus Recruiting Lead", "Founder", "CSR Manager"]

def new_brand(name, domain, segment, route, owner, created):
    global bid
    bid += 1
    b = dict(brand_name=name, industry=domain, domain=domain, segment_id=segment, segment=next(s["name"] for s in segments if s["segment_id"] == segment),
             owner_name=team[owner][0], created_at=created, brand_id=f"D{bid:03d}", owner_id=owner, route_id=route)
    brands.append(b)
    c = dict(contact_name=f"{random.choice(first)} {random.choice(last)}", job_title=("CSR Manager" if segment == "S2" else random.choice(titles[:5])), brand_name=name, created_at=created, contact_id=f"DC{bid:03d}", brand_id=b["brand_id"])
    contacts.append(c)
    return b, c

def ev(b, c, route, et, outcome, ts, attempt, origin=None, summary=None):
    global iid
    iid += 1
    camp = next(x for x in campaigns if x["sponsor_campaign_id"] == route)
    rid = f"DI{iid:04d}"
    interactions.append(dict(brand_name=b["brand_name"], contact_name=c["contact_name"], campaign_name=camp["campaign_name"], channel=camp["channel"], event_type=et, outcome=outcome,
                             summary=summary or "Simulated event.", occurred_at=ts, interaction_id=rid, attempt_id=attempt, origin_interaction_id=origin, brand_id=b["brand_id"],
                             contact_id=c["contact_id"], sponsor_campaign_id=route, owner_id=camp["owner_id"]))
    return rid

def qv(b, status, ts, route, reason):
    global qid
    qid += 1
    camp = next(x for x in campaigns if x["sponsor_campaign_id"] == route)
    qual.append(dict(brand_name=b["brand_name"], qualification_status=status, reason=reason, source_campaign_name=camp["campaign_name"], effective_at=ts, history_id=f"DQ{qid:04d}", brand_id=b["brand_id"], sponsor_campaign_id=route))

def touch(b, c, route, week, conversation, meeting):
    """Root event, then a response and meeting when this brand is a conversation."""
    global aid
    aid += 1
    att = f"DA{aid:04d}"
    root_type = {"R1": ("introduction_received", "introduced"), "R2": ("web_inbound", "interest_submitted"), "R3": ("outreach_sent", "sent"), "R4": ("outreach_sent", "sent")}[route]
    dow = random.randint(0, 4)
    t0 = d(week, dow, 10)
    root = ev(b, c, route, root_type[0], root_type[1], t0, att, None, "Simulated first touch.")
    if route == "R3": ev(b, c, route, "delivered", "delivered", d(week, dow, 10, 5), att, root, "Delivery confirmed; not a response.")
    qv(b, "unreviewed", d(week, dow, 9), route, "Added to the account database.")
    if conversation:
        rt = d(week, min(dow + 1, 6), 12)
        ev(b, c, route, "replied", "positive" if conversation != "neutral" else "neutral", rt, att, root, "Contact replied.")
        qv(b, "engaged", d(week, min(dow + 1, 6), 12, 20), route, "Contact responded; fit not yet confirmed.")
        if meeting:
            ev(b, c, route, "meeting_booked", "scheduled", d(week, min(dow + 2, 6), 15), att, root, "Discovery call booked.")
            ev(b, c, route, "meeting_held", "attended", d(min(week + 1, 4), min(dow, 4), 15), att, root, "Discovery call held.")
    return t0

def stage_ts(week, dow): return d(week, dow, 12)

# 1) named accounts with deals
oid = 0
for (name, dom, seg, route, owner, bet, prop, value, path, nego_value) in named:
    first_week = path[0][1]
    b, c = new_brand(name, dom, seg, route, owner, d(max(first_week - 1, 1), 0, 8))
    touch(b, c, route, first_week, True, True)
    oid += 1
    o = dict(opportunity_name=f"{name} RANGREZ partnership", brand_name=name, primary_contact_name=c["contact_name"], originating_campaign_name=next(x for x in campaigns if x["sponsor_campaign_id"] == route)["campaign_name"],
             support_type="cash", created_at=stage_ts(*path[0][1:]), opportunity_id=f"DO{oid:03d}", brand_id=b["brand_id"], primary_contact_id=c["contact_id"], sponsor_campaign_id=route, bet_id=bet, property_id=prop)
    opps.append(o)
    for st, wk, dow in path:
        hid += 1
        val = nego_value if (st in ("negotiating", "partner_confirmed") and nego_value) else value
        opp_hist.append(dict(opportunity_name=o["opportunity_name"], brand_name=name, stage=st, proposed_value_inr=val, confirmed_value_inr=val if st == "partner_confirmed" else 0,
                             owner_name=team[owner][0], effective_at=stage_ts(wk, dow), history_id=f"DH{hid:04d}", opportunity_id=o["opportunity_id"], brand_id=b["brand_id"], owner_id=owner))
    last_stage = path[-1][0]
    if last_stage in ("proposal_sent", "negotiating", "partner_confirmed"): qv(b, "qualified", stage_ts(path[1][1], path[1][2]) if len(path) > 1 else stage_ts(*path[0][1:]), route, "Budget owner, objective and payment date confirmed.")
    if last_stage == "lost": qv(b, "unqualified", stage_ts(path[-1][1], path[-1][2]), route, "No budget before the festival.")

# 2) remaining accounts per route: W1 builds the full account database; conversations by end of week 4
targets_now = {"R1": dict(accounts=30, conv=18, meet=15), "R2": dict(accounts=14, conv=9, meet=6), "R3": dict(accounts=60, conv=9, meet=6), "R4": dict(accounts=40, conv=12, meet=8)}
have = {r: dict(accounts=0, conv=0, meet=0) for r in targets_now}
for n in named:
    have[n[3]]["accounts"] += 1; have[n[3]]["conv"] += 1; have[n[3]]["meet"] += 1
domain_pool = []
for dom, cnt in domains:
    domain_pool += [dom] * max(cnt - named_domain_count.get(dom, 0), 0)
random.shuffle(domain_pool)
used_names = {n[0] for n in named}
for route, tgt in targets_now.items():
    need = tgt["accounts"] - have[route]["accounts"]
    conv_left = max(tgt["conv"] - have[route]["conv"], 0); meet_left = max(tgt["meet"] - have[route]["meet"], 0)
    for k in range(need):
        dom = domain_pool.pop() if domain_pool else "Retail"
        if route == "R4": dom = random.choice(["Retail", "Food & Beverage", "Healthcare", "Fashion & Apparels", "Mobility"])
        while True:
            nm = f"{random.choice(stems)} {random.choice(suffix[dom])}"
            if nm not in used_names: used_names.add(nm); break
        week = {"R1": random.choice([1, 1, 1, 2, 2, 3]), "R2": random.choice([2, 3, 3, 4]), "R3": random.choice([1, 1, 2, 2, 3]), "R4": random.choice([1, 2, 2, 3, 3, 4])}[route]
        owner = next(x for x in campaigns if x["sponsor_campaign_id"] == route)["owner_id"]
        b, c = new_brand(nm, dom, segment_for(dom, route), route, owner, d(max(week - 1, 1), 0, 8))
        conv = None; meet = False
        if conv_left > 0: conv = "positive" if random.random() < 0.7 else "neutral"; conv_left -= 1
        if conv and meet_left > 0: meet = True; meet_left -= 1
        touch(b, c, route, week, conv, meet)
        if route == "R3" and not conv and random.random() < 0.35:  # follow-up attempt, no reply
            aid_ = f"DA{9000 + bid:04d}"
            r = ev(b, c, route, "outreach_sent", "sent", d(min(week + 1, 4), 2, 10), aid_, None, "Follow-up in the same conversation.")
            ev(b, c, route, "delivered", "delivered", d(min(week + 1, 4), 2, 10, 5), aid_, r, "Delivery confirmed.")

# 3) Properties: the 18 base deals (₹24L signed) plus 4 stretch slots (22 deals, ₹30L signed → ₹27L cash at 90%)
AV = {"title": ["Entry Gates & Arches", "Stage & LED", "ID Cards & Lanyards", "T-Shirts and Merchandise", "Digital Reach"]}
spec = [
    ("P01", "title", "TITLE", "Title association: RANGREZ presented by", 500000, 400000, AV["title"]),
    ("P02", "premium", "PRONITE", "Pronite presenting partner", 300000, 300000, ["Stage & LED", "Concert Collaboration", "Digital Reach"]),
    ("P03", "partner", "PRONITE", "Pronite stage and LED partner", 150000, 150000, ["Stage & LED", "Banners & Standees"]),
    ("P04", "partner", "PRONITE", "Pronite beverage partner", 100000, 100000, ["Stalls & Activations", "Balloons & Essentials"]),
    ("P05", "associate", "PRONITE", "Pronite payments partner", 75000, 75000, ["Signage & Route Maps", "Digital Reach"]),
    ("P06", "partner", "SPOTLIGHT", "Spotlight competitions partner", 100000, 100000, ["Stage & LED", "Banners & Standees", "Digital Reach"]),
    ("P07", "partner", "SPOTLIGHT", "Spotlight challenge partner", 100000, 100000, ["Banners & Standees", "Guest Talks & Meetups"]),
    ("P08", "associate", "SPOTLIGHT", "Spotlight gaming challenge", 75000, 75000, ["Stalls & Activations", "Digital Reach"]),
    ("P09", "associate", "SPOTLIGHT", "Spotlight energy partner", 50000, 50000, ["Welcome Kits & Bags"]),
    ("P10", "associate", "SPOTLIGHT", "Spotlight hospitality partner", 50000, 50000, ["Balloons & Essentials"]),
    ("P11", "partner", "ARENA", "Arena zone partner", 100000, 100000, ["Stalls & Activations", "Signage & Route Maps"]),
    ("P12", "associate", "ARENA", "Arena food court partner", 75000, 75000, ["Stalls & Activations"]),
    ("P13", "associate", "ARENA", "Arena games partner", 75000, 75000, ["Stalls & Activations", "Balloons & Essentials"]),
    ("P14", "associate", "ARENA", "Arena product demo stall", 50000, 50000, ["Stalls & Activations"]),
    ("P15", "associate", "ARENA", "Arena retail stall", 50000, 50000, ["Stalls & Activations"]),
    ("P16", "premium", "SAMVEDNA", "Samvedna CSR lead partner", 300000, 300000, ["Banners & Standees", "Guest Talks & Meetups", "Digital Reach"]),
    ("P17", "associate", "SAMVEDNA", "Samvedna drive associate", 50000, 50000, ["T-Shirts and Merchandise"]),
    ("P18", "premium", "CONNECT", "Connect internship drive lead recruiter", 300000, 300000, ["Guest Talks & Meetups", "ID Cards & Lanyards", "Digital Reach"]),
    ("P19", "stretch", "PRONITE", "Pronite second-night partner (stretch)", 150000, 150000, ["Concert Collaboration", "Stage & LED"]),
    ("P20", "stretch", "SPOTLIGHT", "Spotlight finale partner (stretch)", 150000, 150000, ["Stage & LED", "Digital Reach"]),
    ("P21", "stretch", "ARENA", "Arena second zone (stretch)", 150000, 150000, ["Stalls & Activations", "Signage & Route Maps"]),
    ("P22", "stretch", "CONNECT", "Connect startup fair partner (stretch)", 150000, 150000, ["Guest Talks & Meetups", "Welcome Kits & Bags"]),
]
properties = [dict(property_id=pid, tier=tier, bet_id=bet, name=label, list_price_inr=lp, base_realised_inr=br, avenues=av, stretch=tier == "stretch", untested=tier == "premium")
              for pid, tier, bet, label, lp, br, av in spec]
plan_deals = [dict(property_id=p["property_id"], tier=p["tier"], bet_id=p["bet_id"], value_inr=p["base_realised_inr"]) for p in properties if not p["stretch"]]
assert sum(x["value_inr"] for x in plan_deals) == 2400000 and len(plan_deals) == 18
assert sum(p["base_realised_inr"] for p in properties) == 3000000 and len(properties) == 22

# 4) Initiatives (deck slide 3 cash table; budgets split into acquisition and delivery is a planning ASSUMPTION)
def ini(bid_, rank, name, tagline, desc, benefits, owner, signed, acq, fulfil, hours, logged, spend, gate, signals, gate_type="metric"):
    return dict(bet_id=bid_, rank=rank, name=name, tagline=tagline, description=desc, benefits=benefits, owner_name=owner, gate_type=gate_type, plan_signed_inr=signed,
                acq_budget_inr=acq, fulfil_budget_inr=fulfil, hours_planned=hours, hours_logged=logged, spend_inr=spend, status="active", signals=signals, gate=gate)

bets = [
    ini("TITLE", 0, "Title anchor", "RANGREZ presented by", "One title partner across every RANGREZ surface: entry arches, stage, lanyards and merchandise.",
        ["Festival-wide naming", "Every branding avenue", "Single anchor for the plan"], "Aanya Mehra", 400000, 15000, 35000, 80, 34, 6000,
        dict(proposal_week=3, change_week=4, sign_week=5, stop_week=6, metric_label="Title signature",
             text="Success: qualified buyer at proposal by wk 3 and signed by wk 5. Trigger: no proposal by end wk 4; no signature by end wk 6.",
             action="Split into two premium packages if it slips (reject title-only dependence)."),
        dict(qualified_buyers=2, proposal_week=3), gate_type="title"),
    ini("PRONITE", 1, "RANGREZ Pronite", "Experience | Enjoy | Dance", "Ultra high footfall event with national artists performing on stage for the viewers.",
        ["Highest memorable recall", "Highest footfall event possible", "Improves brand positioning"], "Ishita Rao", 625000, 15000, 90000, 150, 64, 11000,
        dict(metric="artist_deals", metric_label="Major acts confirmed", unit="count", success_min=3, success_week=4, trigger_below=2, trigger_week=4,
             text="Success: ≥ 3 major acts confirmed. Trigger: < 2 by wk 4.", action="Boost artist budget, leverage alumni network."),
        dict(artist_deals=1)),
    ini("SPOTLIGHT", 2, "RANGREZ Spotlight", "Compete | Perform | Inspire", "An engaging high footfall area with various competitions and filled with sponsor branding.",
        ["Large youth audience", "Highest visibility time to viewers", "Visible to different interests"], "Kabir Sethi", 375000, 15000, 50000, 240, 102, 8000,
        dict(metric="revenue_pct", metric_label="Spotlight revenue vs ₹3.75L target", unit="pct", auto=True, success_min=90, success_week=5, trigger_below=70, trigger_week=5,
             text="Success: ≥ 90% of target by wk 5. Trigger: < 70% by wk 5.", action="Increase outreach & offer premium slots."),
        dict()),
    ini("ARENA", 3, "RANGREZ Arena", "Explore | Engage | Experience", "A high footfall activation zone with food, games, stalls, product demonstrations and more.",
        ["Product demonstration opportunity", "Experiential branding", "High memorable recall"], "Meher Gill", 350000, 20000, 105000, 270, 118, 9000,
        dict(metric="stall_bookings_pct", metric_label="Stall bookings", unit="pct", success_min=80, success_week=5, trigger_below=60, trigger_week=5,
             text="Success: ≥ 80% by wk 5. Trigger: < 60% by wk 5.", action="Reprice zones, bundle with events."),
        dict(stall_bookings_pct=55)),
    ini("SAMVEDNA", 4, "RANGREZ Samvedna", "Discover | Contribute | Grow", "A series of CSR initiatives to bring immense impact in making the world better.",
        ["Attracts govt-linked sponsors", "Improves event positioning", "Positive and impactful brand recall"], "Dev Malhotra", 350000, 10000, 20000, 150, 41, 2000,
        dict(metric="csr_commitments_inr", metric_label="CSR commitments", unit="inr", success_min=1000000, success_week=5, trigger_below=500000, trigger_week=5,
             text="Success: ≥ ₹10L by wk 5. Trigger: < ₹5L by wk 5.", action="Engage new CSR partners."),
        dict(csr_commitments_inr=350000)),
    ini("CONNECT", 5, "RANGREZ Connect", "Connect | Collaborate | Grow", "A career linked recruitment and internship drive to facilitate company collaboration.",
        ["Large educated audience", "Benefits company directly", "Increases company exposure"], "Rohan Bajaj", 300000, 10000, 35000, 140, 52, 3000,
        dict(metric="iit_partners", metric_label="IITs onboard", unit="count", success_min=3, success_week=5, trigger_below=2, trigger_week=5,
             text="Success: ≥ 3 IITs onboard. Trigger: < 2 by wk 5.", action="Activate alumni & industry outreach."),
        dict(iit_partners=3)),
]
assert sum(b["plan_signed_inr"] for b in bets) == 2400000
assert sum(b["acq_budget_inr"] + b["fulfil_budget_inr"] for b in bets) == 420000
assert sum(b["hours_planned"] for b in bets) == 1030
for b in bets:
    assert sum(x["value_inr"] for x in plan_deals if x["bet_id"] == b["bet_id"]) == b["plan_signed_inr"], b["bet_id"]

# 5) Cash path on the 8-week roadmap
cash_path = [
    dict(week=4, label="End wk 4 (Propose)", signed_floor_inr=350000, conversations_floor=50, proposals_floor=18, derivation="First signings; half of the 36 proposals out"),
    dict(week=5, label="End wk 5 (Negotiate)", signed_floor_inr=1200000, proposals_floor=36, derivation="All 36 proposals out; half the base signed before the wk 5 gate review"),
    dict(week=6, label="End wk 6 (Close)", signed_floor_inr=2400000, derivation="Signing closes at T−14 so the 60% instalment lands before the festival"),
    dict(week=7, label="End wk 7 (Collect)", signed_floor_inr=2400000, due_inr=1440000, received_green_inr=1300000, received_red_below_inr=1080000, derivation="60% of ₹24L due 7–10 days after signing; green = 90% of due, red below 75%"),
    dict(week=8, label="Festival start (Upside)", signed_floor_inr=2400000, due_inr=2160000, received_green_inr=2040000, received_red_below_inr=1800000, derivation="Green = ₹20.4L base (85%); red below ₹18L (75%); last 10% is post-event"),
]

roadmap = [
    dict(week=1, phase="Segment", task="Build universal account database"), dict(week=2, phase="Activate", task="Engage prospects"),
    dict(week=3, phase="Qualify", task="Shortlist the prospects"), dict(week=4, phase="Propose", task="Send personalised proposals"),
    dict(week=5, phase="Negotiate", task="Negotiate the final signing amount"), dict(week=6, phase="Close", task="Close the sponsor deals"),
    dict(week=7, phase="Collect", task="Retrieve the amount"), dict(week=8, phase="Upside", task="Deliver the promises"),
]
scenarios = [
    dict(name="Downside", deals=12, cash_inr=900000, signed_inr=1200000, collection_rate=0.75, exclude_properties=["P02", "P16", "P18", "P04", "P06", "P11"],
         derivation="The 3 untested premium deals (~₹3L each, ₹9L at risk) and three ₹1L partners do not sign; 75% collection"),
    dict(name="Base case", deals=18, cash_inr=2040000, signed_inr=2400000, collection_rate=0.85, exclude_properties=[], derivation="18 deals, ₹24L signed, 85% collection"),
    dict(name="Stretch", deals=22, cash_inr=2700000, signed_inr=3000000, collection_rate=0.90, exclude_properties=[], add_stretch=True,
         derivation="Base plus the 4 stretch slots (₹6L), 90% collection"),
]
idea_ranking = [
    dict(rank=1, idea="Pronite", plan_cash_l=5.31, impact=100, ease=2, score=7.3, chosen=True),
    dict(rank=2, idea="Spotlight", plan_cash_l=3.19, impact=64, ease=3, score=6.8, chosen=True),
    dict(rank=3, idea="Arena", plan_cash_l=2.98, impact=60, ease=2, score=6.0, chosen=True),
    dict(rank=4, idea="CSR (Samvedna)", plan_cash_l=2.98, impact=78, ease=1, score=5.3, chosen=True),
    dict(rank=5, idea="Intern Drive (Connect)", plan_cash_l=2.55, impact=53, ease=3, score=5.1, chosen=True),
    dict(rank=6, idea="Alumni Night", plan_cash_l=1.6, score=3.9, chosen=False),
    dict(rank=7, idea="Startup Alley", plan_cash_l=2.4, score=3.7, chosen=False),
    dict(rank=8, idea="Esports Arena", plan_cash_l=0.7, score=3.4, chosen=False),
    dict(rank=9, idea="Mobility Partner", plan_cash_l=1.7, score=3.3, chosen=False),
    dict(rank=10, idea="Wellness Lounge", plan_cash_l=0.5, score=3.3, chosen=False),
]
decisions = dict(double_down=["Warm introductions", "Talent-to-Stage (Spotlight competitions)", "Confirm if ₹0.7L quote"],
                 deprioritise=["Extra campuses (beyond 3)", "RANGREZ Samvedna (until measurement)"],
                 reject=["Mass cold outreach", "Title-only dependence", "Barter over cash"])
risks = [
    dict(risk="Concert cancellation", impact="High", mitigation="Advance backup artist & diversify genres"),
    dict(risk="Weather disruption", impact="Medium", mitigation="Indoor alternatives & flexible stages"),
    dict(risk="Low digital adoption", impact="Medium", mitigation="Enhance festival app & on-ground engagement"),
    dict(risk="Delayed payments", impact="Low", mitigation="Milestone-linked follow-ups"),
]
cadence = [dict(weeks="Wk 1–2", step="Track performance"), dict(weeks="Wk 3–4", step="Diagnose & plan"), dict(weeks="Wk 5–6", step="Execute changes"), dict(weeks="Wk 7+", step="Verify & scale")]
why_delhi = [
    dict(title="Sponsorship hub", text="Direct access to major corporate and PSU headquarters simplifies outreach."),
    dict(title="Huge student ecosystem", text="Proximity to DU, IIT Delhi, DTU, NSUT, JNU, Jamia and IP University ensures strong participation."),
    dict(title="Entertainment network", text="Local access to artist managers, production agencies streamlines concerts and headliners."),
    dict(title="Recruitment potential", text="The local corporate presence easily supports competitions, showcases and internship drives."),
    dict(title="Seamless connectivity", text="Extensive metro, rail and air links simplify travel for students and viewers."),
    dict(title="Cultural identity", text="Delhi's mix of music, street culture, food and fashion naturally positions RANGREZ as a youth culture festival."),
]
insights = [
    dict(value="41%", label="Accounts → conversations (62 of 150); 12% of accounts become wins"),
    dict(value="₹128", label="Cash per entry (vs ₹78–84 average in Delhi)", tag="assumption"),
    dict(value="₹9L at risk", label="Premium deals (3 untested, ~₹3L each) drive the upside"),
]
key_domains = [x[0] for x in domains]
branding_avenues = ["Entry Gates & Arches", "Stage & LED", "Banners & Standees", "Signage & Route Maps", "ID Cards & Lanyards", "T-Shirts and Merchandise",
                    "Welcome Kits & Bags", "Balloons & Essentials", "Stalls & Activations", "Guest Talks & Meetups", "Concert Collaboration", "Digital Reach"]

payments = [
    dict(payment_id="PY001", opportunity_id="DO002", brand_name="Northstar Careers", instalment="60% on signing", amount_inr=60000, issued_at=d(3, 1, 16), due_date=day(4, 2), paid_at=d(4, 2, 15), status="paid"),
    dict(payment_id="PY002", opportunity_id="DO012", brand_name="Campus Bites", instalment="60% on signing", amount_inr=30000, issued_at=d(3, 0, 16), due_date=day(4, 1), paid_at=None, status="issued"),
    dict(payment_id="PY003", opportunity_id="DO003", brand_name="Lumiere Beauty", instalment="60% on signing", amount_inr=60000, issued_at=d(4, 0, 16), due_date=day(5, 1), paid_at=None, status="issued"),
    dict(payment_id="PY004", opportunity_id="DO018", brand_name="Brew Lane Café", instalment="60% on signing", amount_inr=30000, issued_at=d(4, 5, 16), due_date=day(5, 4), paid_at=None, status="issued"),
]
for p in payments:
    o = next(x for x in opps if x["opportunity_id"] == p["opportunity_id"]); assert o["brand_name"] == p["brand_name"]

tasks = [
    ("Chase Campus Bites first invoice (₹0.30L, due " + datetime.fromisoformat(day(4, 1)).strftime("%-d %b") + ")", "Sara Khan", day(4, 6), "todo", "high", "payment", "PY002", "Campus Bites invoice"),
    ("Brightline Capital: send revised title terms at ₹4.0L", "Aanya Mehra", day(5, 1), "in_progress", "high", "opportunity", "DO001", "Brightline Capital"),
    ("Prepare the two-premium fallback in case the title slips", "Aanya Mehra", day(5, 3), "todo", "medium", "bet", "TITLE", "Title anchor"),
    ("Pronite: lock a second major act through the alumni network", "Ishita Rao", day(5, 2), "in_progress", "high", "bet", "PRONITE", "RANGREZ Pronite"),
    ("Arena: reprice the corner zones and bundle stalls with Spotlight events", "Meher Gill", day(5, 1), "todo", "high", "bet", "ARENA", "RANGREZ Arena"),
    ("Spotlight: offer premium competition slots to the open proposals", "Kabir Sethi", day(5, 0), "in_progress", "high", "bet", "SPOTLIGHT", "RANGREZ Spotlight"),
    ("Samvedna: pitch two new PSU CSR partners", "Dev Malhotra", day(5, 3), "todo", "medium", "bet", "SAMVEDNA", "RANGREZ Samvedna"),
    ("Connect: confirm the IIT partner list with Keystone Advisory", "Rohan Bajaj", day(5, 1), "blocked", "medium", "bet", "CONNECT", "RANGREZ Connect"),
    ("Push the sponsor-interest page through 30 society handles", "Kabir Sethi", day(4, 4), "todo", "high", "campaign", "R2", "Inbound"),
    ("Follow up Keystone Advisory proposal", "Rohan Bajaj", day(5, 0), "todo", "medium", "opportunity", "DO004", "Keystone Advisory"),
    ("Weekly review: gates, cash path and the closed loop", "Aanya Mehra", day(5, 2), "todo", "medium", None, None, None),
    ("Build the universal account database (150 accounts)", "Aanya Mehra", day(1, 6), "done", "high", None, None, None),
    ("Commercial charter approved by the festival head", "Aanya Mehra", day(1, 5), "done", "high", None, None, None),
    ("Rights register: log all 22 properties and 12 branding avenues", "Dev Malhotra", day(2, 3), "done", "medium", None, None, None),
]
task_rows = []
for i, (title, owner, due, status, prio, ltype, lid, llabel) in enumerate(tasks, 1):
    task_rows.append(dict(task_id=f"TK{i:03d}", title=title, owner=owner, due_date=due, status=status, priority=prio, linked_type=ltype, linked_id=lid, linked_label=llabel,
                          created_at=d(1, 0, 9) if status == "done" else d(4, 3, 9), source="seed"))

out = dict(
    workspace=dict(id="dl27", name="RANGREZ 2027 · live plan (simulated)", kind="simulated",
                   description="SIMULATED week-4 snapshot of the RANGREZ 2027 plan (Delhi, festival 9–10 April 2027, Challenge B). Plan figures (channels, allocation, initiatives, budgets, hours, execution matrix, roadmap, cash path, scenarios) come from the strategy deck; deals, people and brands are invented.",
                   default_as_of=SIM_TODAY),
    event=dict(event_name="RANGREZ 2027 (Delhi)", history_start=d(1, 0, 0), history_end=SIM_TODAY + "T23:59:59", event_starts_at=EVENT_START, event_ends_at="2027-04-10T22:00:00",
               timezone="Asia/Kolkata", currency="INR", fictional=True),
    targets=[dict(effective_at=d(1, 0, 9), qualified_brands_goal=36, confirmed_partnerships_goal=18, signed_value_goal_inr=2400000, cash_goal_inr=2040000,
                  stretch_signed_value_goal_inr=3000000, stretch_cash_goal_inr=2700000, target_version="Committed base (RANGREZ deck)")],
    brands=brands, contacts=contacts, campaigns=campaigns, interactions=interactions, qualification=qual, opportunities=opps, opp_history=opp_hist, activations=[],
    payments=payments, tasks=task_rows,
    team=[dict(owner_id=k, name=v[0], role=v[1]) for k, v in team.items()],
    plan=dict(fest_name="RANGREZ", headline="Commit to ₹20.4L in pre-festival cash, with a stretch of ₹27L through diversified sponsorship",
              week1_start=WEEK1.isoformat(), weeks_total=8, base_signed_inr=2400000, stretch_signed_inr=3000000, stretch_cash_inr=2700000, downside_cash_inr=900000,
              last_year_confirmed_cash_inr=2000000, hours_total=1030, contingency_inr=0,
              ramp=dict(conversations=[0.15, 0.4, 0.65, 50/62, 1, 1, 1, 1], proposals=[0, 0.05, 0.2, 0.5, 1, 1, 1, 1], signed=[0, 0, 0.04, 3.5/24, 0.5, 1, 1, 1]),
              ramp_basis="ASSUMPTION: 8-week roadmap ramp (50 of 62 conversations, 18 of 36 proposals and ₹3.5L of ₹24L signed by end of week 4; all proposals by wk 5; signing closes wk 6)",
              funnel=dict(accounts=150, conversations=62, proposals=36, wins=18, signed_inr=2400000),
              segments=segments, key_domains=key_domains, branding_avenues=branding_avenues,
              bets=bets, properties=properties, plan_deals=plan_deals, cash_path=cash_path, roadmap=roadmap, scenarios=scenarios,
              idea_ranking=idea_ranking, decisions=decisions, risks=risks, cadence=cadence, why_delhi=why_delhi, insights=insights,
              closed_loop=["Monitor performance", "Diagnose bottlenecks", "Assign owners", "Execute actions", "Verify impact"],
              payment_terms="60% on signing (due 7–10 days after), 30% before the festival, 10% after the event (ASSUMPTION)"),
    settings=dict(collection_rate=0.85),
)
json.dump(out, open("data/delhi2027.json", "w"), ensure_ascii=False, separators=(",", ":"))
print("brands", len(brands), "interactions", len(interactions), "opps", len(opps))
