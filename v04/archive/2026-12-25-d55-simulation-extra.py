"""D55 simulation, two further questions on the test project of `2026-12-25-d55-simulation.py`.

    python3 -B v04/archive/2026-12-25-d55-simulation-extra.py omit S2c 0.25 1     # arrangement, share, seed
    python3 -B v04/archive/2026-12-25-d55-simulation-extra.py signatures

omit: authors forget links. A share of the true links from criteria and interactions to invariants, entities and
value objects is left out, drawn with the seed. The links to aggregates stay, and so do those of epics, stories,
screens and UX constraints. The same draw serves every arrangement. Four changes follow, C1, C2, C3 and C10 of
the first script. For each: the reviews that no longer stand apart from the changed item's own (`ended`), the
items that must change and lost their review (`caught`), and two counts over all items that truly rely on the
changed item, linked or not: those that lost their review (`own`) and those that some review that has to run
again reads together with the changed item (`read`, and `must_read` over the items that must change).

signatures: every aggregate, entity and value object of the test project has declared Rust signatures, written
for this run and accepted with one submission. The bytes of the signature part of three packs follow, on the
canon as written and with the signature limit of D55 taken out of I6 `pack_for`.

Results go to $OUT (default ./d55-out) as JSON. The results of 2026-12-25 are in
`2026-12-25-d55-simulation-extra-results.json`.
"""
import copy, os, random, sys

FIRST = os.path.join(os.path.dirname(os.path.abspath(__file__)), "2026-12-25-d55-simulation.py")
exec(compile(open(FIRST, encoding="utf-8").read().partition("# " + "=" * 86 + " 4. the measurements")[0], FIRST, "exec"))


def built(sim):
    "The project of the arrangement, every item reviewed in one pass."
    e = sim.fresh(); ns = e.ns
    e.write(*[sim.item(e, row) for row in ITEMS])
    assert not sim.graph_findings(e)
    e.reconcile(reviews=[e.reply(ns["ref"](x)) for x in ns["active"]() if x.lifecycle == "current"])
    assert not sim.unreviewed(e)
    return e


def again(sim, e):
    "A copy of the project."
    o = sim.fresh()
    o.__dict__.update(copy.deepcopy(e.dump()))
    return o


CHANGES = {
    "C1": ("DOM-006", lambda e: e.change("DOM-006", "The order shall hold at most 20 lines."), ["USM-004", "UX-003"]),
    "C2": ("DOM-041", lambda e: e.add("DOM-041", "invariant", ["DOM-002"], "While the order is placed, the order shall "
                                      "keep its address unchanged.", title="Fixed address"), ["USM-017", "USM-018"]),
    "C3": ("DOM-004", lambda e: e.change("DOM-004", "Street, city, region, postal code and country."), ["UX-007"]),
    "C10": ("DOM-003", lambda e: e.change("DOM-003", "A line holds a product, a quantity and the current price of the "
                                          "product."), ["USM-034"]),
}


def omit(name, share, seed):
    links = [(k, m) for k, ms in RELY.items() if KIND[k] in (AC, ACT) for m in ms if KIND[m] in (INV, ENT, VO)]
    gone = set(random.Random(seed).sample(links, round(share * len(links))))
    sim = Sim([n for n in VARIANTS if n.startswith(name)][0])
    sim.edges = lambda k: ([], [m for m in RELY.get(k, []) if (k, m) not in gone])
    base, out = built(sim), {}
    for label, (at, act, must) in CHANGES.items():
        e = again(sim, base); ns = e.ns
        act(e)
        ended = sim.unreviewed(e) - {at}
        rely = {k for k, ms in RELY.items() if at in ms} | (set(must) if label == "C2" else set())
        shown = [set(size(e, ns["review_pack"](ns["current"](k)))["ids"]) for k in ended]
        out[label] = dict(ended=len(ended), must=len(must), caught=len(set(must) & ended), rely=len(rely),
                          own=len(rely & ended), read=len({k for k in rely if any({k, at} <= ids for ids in shown)}),
                          must_read=len({k for k in must if any({k, at} <= ids for ids in shown)}))
    return dict(arrangement=sim.name, share=share, seed=seed, links=len(links), left_out=len(gone), changes=out)


# Item -> its declarations. The prefix of the path is the file's module.
SIGNATURES = {
    "DOM-002": ("ordering", ["pub struct Order", "pub fn place(buyer: BuyerId, lines: Vec<Line>, address: Address) -> Result<Order, OrderError>",
                             "pub fn add_line(&mut self, product: &Product, quantity: Quantity) -> Result<LineId, OrderError>",
                             "pub fn total(&self) -> Money"]),
    "DOM-003": ("ordering", ["pub struct Line", "pub fn new(product: ProductId, quantity: Quantity, agreed: Price) -> Line",
                             "pub fn subtotal(&self) -> Money"]),
    "DOM-004": ("ordering", ["pub struct Address", "pub fn new(street: String, city: String, postal_code: PostalCode, country: Country) -> Result<Address, AddressError>"]),
    "DOM-005": ("ordering", ["pub struct Money", "pub fn new(amount: Decimal, currency: Currency) -> Money",
                             "pub fn checked_add(self, other: Money) -> Result<Money, CurrencyMismatch>"]),
    "DOM-010": ("ordering", ["pub struct Buyer", "pub fn register(name: String, email: Email) -> Result<Buyer, BuyerError>",
                             "pub fn save_address(&mut self, address: Address) -> SavedAddressId"]),
    "DOM-011": ("ordering", ["pub struct SavedAddress", "pub fn to_address(&self) -> Address"]),
    "DOM-021": ("catalog", ["pub struct Product", "pub fn new(name: String, description: String, price: Price) -> Product",
                            "pub fn change_price(&mut self, price: Price)", "pub fn discontinue(&mut self)"]),
    "DOM-022": ("catalog", ["pub struct Price", "pub fn new(amount: Decimal, currency: Currency) -> Result<Price, PriceError>"]),
    "DOM-031": ("billing", ["pub struct Payment", "pub fn take(order: OrderId, total: Money) -> Result<Payment, PaymentError>",
                            "pub fn refund(&mut self, amount: Money) -> Result<RefundId, RefundError>"]),
    "DOM-032": ("billing", ["pub struct Refund", "pub fn amount(&self) -> Money"]),
}
LIMIT = '''targets if task == "review" else targets | {
        k for k in around if task == "handoff" or t == "system" or tier(k) == t}'''
OPEN = 'targets if task == "review" else targets | around'


def signatures():
    assert {k for k in KIND if KIND[k] in (AGG, ENT, VO)} == set(SIGNATURES)
    out = {}
    for label, text in (("D55", None), ("without the limit", OPEN)):
        sim = Sim([n for n in VARIANTS if n.startswith("D55")][0])
        if text: sim.src = once(sim.src, LIMIT, text)
        e = built(sim); ns = e.ns; g = ns["live_graph"]()
        declared = [ns["sig"](f"{m}::{KIND[k]}::{k[4:]}::{n}", f"src/{m}/lib.rs", s, [k])
                    for k, (m, sigs) in SIGNATURES.items() for n, s in enumerate(sigs)]
        code = {f"src/{m}/lib.rs": "h1" for m in ("ordering", "catalog", "billing")}
        ears = [k for k, i in g.items() if ns["is_ears"](i)]
        tests = [(k, sorted(code), [f"ears:{k}"] + [f"negative:{k}"] * bool(ns["ears"](g[k])[1])) for k in ears]
        e.submit(code, tests={"src/ordering/tests/all.rs": tests}, declared=declared)
        a, now = ns["accepted"](), lambda k: ns["ref"](ns["current"](k))
        def row(p):
            return dict(signatures=len(p.signatures), signature_bytes=sum(len(d.sig.encode()) + 1 for d in p.signatures),
                        item_bytes=size(e, p)["bytes"])
        basis = lambda task, t, ks: ns["generation_basis"](task, t, [now(k) for k in ks], g, a)
        made = lambda task, t, *ks: row(ns["pack_for"](task, t, [now(k) for k in ks], basis(task, t, ks), g, a))
        out[label] = {"derive the stories of the epic USM-001": made("derive", "usm", "USM-001"),
                      "derive the criteria of the story USM-002": made("derive", "usm", "USM-002"),
                      "handoff of the story USM-002": made("handoff", "system", "USM-002")}
        out["declared"] = dict(signatures=len(declared), signature_bytes=sum(len(d.sig.encode()) + 1 for d in declared))
    return out


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    if sys.argv[1] == "omit":
        r, to = omit(sys.argv[2], float(sys.argv[3]), int(sys.argv[4])), "omit-" + "-".join(sys.argv[2:5])
    else:
        r, to = signatures(), "signatures"
    json.dump(r, open(os.path.join(OUT, to + ".json"), "w"), indent=1)
    print(json.dumps(r))
