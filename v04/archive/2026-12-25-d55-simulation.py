"""D55 simulation: where the domain model stands relative to the story map and UX.

One arrangement per run, on the canon's own executable text: the harness runs the pseudo-code of
`vibeloom-implementation.md`, this script patches that text for the arrangement, builds one test project of 116
items on it, reviews every item and then measures ten changes and three handoffs.

    python3 v04/archive/2026-12-25-d55-simulation.py D55          # the canon as written
    python3 v04/archive/2026-12-25-d55-simulation.py P1           # an arrangement by the start of its name
    python3 v04/archive/2026-12-25-d55-simulation.py list

Results are written to $OUT (default ./d55-out) as JSON. The measured results of 2026-12-25 are in
`2026-12-25-d55-simulation-results.json`, and the reading of them in `2026-12-25-d55-order-and-dependencies.md`.

The comparison arrangements are patches of the working text as it stood before the decision (D54 with the whole
model read by story-map work, never committed). `before` rebuilds that text from the canon as written by the
inverse of the D55 edits and checks its hash, so these arrangements reproduce only while I5 to I9 are as D55 left
them. The test project and the list of what each story-map and UX item truly relies on (`RELY`) were written
before any run. The arrangement "B0" is the canon before D54 on its own harness: its text is read from the
repository's history (commit BASE), so it needs a clone that holds that commit. Limits: one synthetic project, one author, sizes counted as items and bytes of item text.
"""
import functools, hashlib, importlib.util, json, os, statistics, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
H = os.environ.get("HARNESS", os.path.join(HERE, "2026-12-25-d54-fixtures.py"))
I = os.environ.get("TEXT", os.path.join(HERE, os.pardir, "vibeloom-implementation.md"))
OUT = os.environ.get("OUT", "d55-out")

# ====================================================================================== 1. the test project
# The test project: a small shop. 114 items. Written before any run, with the model items that each
T = "term"; CAP = "capability"; FR = "functional_requirement"; NFR = "non_functional_requirement"
BC = "bounded_context"; AGG = "aggregate"; ENT = "entity"; VO = "value_object"; INV = "invariant"
EPIC = "epic"; STORY = "story"; AC = "acceptance_criterion"; SCR = "screen"; ACT = "interaction"; UXC = "ux_constraint"
CON = "container"; COMP = "component"; IFC = "interface"

# (id, kind, parents, text, title, extra)
ITEMS = [
 ("INT-001", CAP, [], "Buyers order products.", None, {}),
 ("INT-002", CAP, [], "Staff manage the catalog.", None, {}),
 ("INT-003", CAP, [], "Buyers pay for their orders.", None, {}),
 ("INT-004", "constraint", [], "Keep buyer data in one region.", None, {"constraint_type": "limit"}),
 ("INT-010", T, [], "A buyer's request to purchase products, made of lines.", "Order", {"words": ["order", "orders"]}),
 ("INT-011", T, [], "One product and its quantity within an order.", "Line", {"words": ["line", "lines"]}),
 ("INT-012", T, [], "Something the shop sells.", "Product", {"words": ["product", "products"]}),
 ("INT-013", T, [], "A person who orders.", "Buyer", {"words": ["buyer", "buyers"]}),
 ("INT-014", T, [], "What one unit of a product costs.", "Price", {"words": ["price", "prices"]}),
 ("INT-015", T, [], "Money a buyer hands over for an order.", "Payment", {"words": ["payment", "payments"]}),
 ("INT-016", T, [], "Money handed back out of a payment.", "Refund", {"words": ["refund", "refunds"]}),
 ("INT-017", T, [], "Where an order is delivered.", "Address", {"words": ["address", "addresses"]}),
 ("INT-018", T, [], "Everything the shop sells.", "Catalog", {"words": ["catalog"]}),
 ("INT-019", T, [], "What an order costs.", "Total", {"words": ["total", "totals"]}),

 ("PRD-001", FR, ["INT-001"], "The system shall let a buyer place an order for products.", None, {}),
 ("PRD-002", FR, ["INT-001"], "The system shall let a buyer change an order until it is paid.", None, {}),
 ("PRD-003", FR, ["INT-001"], "The system shall show a buyer their past orders.", None, {}),
 ("PRD-004", FR, ["INT-002"], "The system shall let staff add, price and discontinue products in the catalog.", None, {}),
 ("PRD-005", FR, ["INT-003"], "The system shall take a payment for the total of an order.", None, {}),
 ("PRD-006", FR, ["INT-003"], "The system shall refund a payment in full or in part.", None, {}),
 ("PRD-007", FR, ["INT-001"], "The system shall deliver each order to one address.", None, {}),
 ("PRD-008", NFR, ["INT-004"], "The system shall store buyer data in one region.", None, {}),

 ("DOM-001", BC, ["PRD-001", "PRD-002", "PRD-003", "PRD-007"], "Orders, their lines and where they go.", "Ordering", {}),
 ("DOM-002", AGG, ["DOM-001"], "An order with its lines, changed as one unit. It belongs to one buyer.", "Order", {}),
 ("DOM-003", ENT, ["DOM-002"], "A line holds a product, a quantity and the price agreed when it was added.", "Line", {}),
 ("DOM-004", VO, ["DOM-002"], "Street, city, postal code and country.", "Address", {}),
 ("DOM-005", VO, ["DOM-002"], "An amount and a currency.", "Money", {}),
 ("DOM-006", INV, ["DOM-002"], "The order shall hold at most 10 lines.", "Line limit", {}),
 ("DOM-007", INV, ["DOM-002", "PRD-007"], "The order shall have exactly one address.", "One address", {}),
 ("DOM-008", INV, ["DOM-002"], "The total of the order shall equal the sum of its lines.", "Total", {}),
 ("DOM-009", INV, ["DOM-002", "PRD-002"], "While the order is paid, the order shall keep its lines unchanged.", "Paid orders", {}),
 ("DOM-010", AGG, ["DOM-001"], "A buyer with a name, an email and saved addresses.", "Buyer", {}),
 ("DOM-011", ENT, ["DOM-010"], "An address a buyer keeps for later orders.", "Saved address", {}),
 ("DOM-012", INV, ["DOM-010"], "The buyer shall have a unique email.", "Unique email", {}),
 ("DOM-020", BC, ["PRD-004"], "Products and their prices.", "Catalog", {}),
 ("DOM-021", AGG, ["DOM-020"], "A product with a name, a description and a price.", "Product", {}),
 ("DOM-022", VO, ["DOM-021"], "A positive amount in one currency.", "Price", {}),
 ("DOM-023", INV, ["DOM-021"], "The product shall have a price greater than zero.", "Positive price", {}),
 ("DOM-024", INV, ["DOM-021"], "While the product is discontinued, the product shall stay out of new orders.", "Discontinued", {}),
 ("DOM-030", BC, ["PRD-005", "PRD-006"], "Payments and refunds.", "Billing", {}),
 ("DOM-031", AGG, ["DOM-030"], "A payment for one order, with its refunds.", "Payment", {}),
 ("DOM-032", ENT, ["DOM-031"], "A refund returns part or all of a payment.", "Refund", {}),
 ("DOM-033", INV, ["DOM-031", "PRD-005"], "The payment shall equal the total of its order.", "Exact payment", {}),
 ("DOM-034", INV, ["DOM-031", "PRD-006"], "The refunds of the payment shall sum to at most the payment.", "Refund limit", {}),

 ("USM-001", EPIC, ["PRD-001", "PRD-002", "PRD-007"], "Placing and changing an order.", None, {}),
 ("USM-002", STORY, ["USM-001"], "A buyer adds a product to an order as a line.", None, {}),
 ("USM-003", AC, ["USM-002"], "When a buyer adds a product, the system shall add a line with quantity 1 at the price of the product.", None, {}),
 ("USM-004", AC, ["USM-002"], "If the order already holds 10 lines, then the system shall refuse the new line.", None, {}),
 ("USM-005", AC, ["USM-002"], "If the product is discontinued, then the system shall refuse the new line.", None, {}),
 ("USM-006", STORY, ["USM-001"], "A buyer changes the quantity of a line or removes it.", None, {}),
 ("USM-007", AC, ["USM-006"], "When a buyer changes a quantity, the system shall show the new total of the order.", None, {}),
 ("USM-008", AC, ["USM-006"], "If the order is paid, then the system shall refuse the change.", None, {}),
 ("USM-009", STORY, ["USM-001"], "A buyer gives the address for an order.", None, {}),
 ("USM-010", AC, ["USM-009"], "When a buyer confirms an address, the system shall set it as the address of the order.", None, {}),
 ("USM-011", AC, ["USM-009"], "If the address lacks a postal code, then the system shall ask for it.", None, {}),
 ("USM-012", STORY, ["USM-001"], "A buyer picks a saved address for an order.", None, {}),
 ("USM-013", AC, ["USM-012"], "When a buyer picks a saved address, the system shall copy it to the order.", None, {}),
 ("USM-014", STORY, ["USM-001"], "A buyer places the order.", None, {}),
 ("USM-015", AC, ["USM-014"], "When a buyer places an order, the system shall confirm it with its total.", None, {}),
 ("USM-016", AC, ["USM-014"], "If the order has no lines, then the system shall refuse to place it.", None, {}),
 ("USM-017", STORY, ["USM-001"], "A buyer corrects the address of a placed order before it ships.", None, {}),
 ("USM-018", AC, ["USM-017"], "When a buyer corrects the address of a placed order, the system shall deliver to the new address.", None, {}),
 ("USM-020", EPIC, ["PRD-003"], "Looking at past orders.", None, {}),
 ("USM-021", STORY, ["USM-020"], "A buyer lists their past orders.", None, {}),
 ("USM-022", AC, ["USM-021"], "When a buyer opens their orders, the system shall list each order with its date and total.", None, {}),
 ("USM-023", STORY, ["USM-020"], "A buyer opens a past order to see its lines.", None, {}),
 ("USM-024", AC, ["USM-023"], "When a buyer opens a past order, the system shall show each line with its product and quantity and price.", None, {}),
 ("USM-030", EPIC, ["PRD-004"], "Keeping the catalog.", None, {}),
 ("USM-031", STORY, ["USM-030"], "Staff add a product with a price.", None, {}),
 ("USM-032", AC, ["USM-031"], "If the price is zero or less, then the system shall refuse the product.", None, {}),
 ("USM-033", STORY, ["USM-030"], "Staff change the price of a product.", None, {}),
 ("USM-034", AC, ["USM-033"], "When staff change a price, the system shall keep the price of every existing line.", None, {}),
 ("USM-035", STORY, ["USM-030"], "Staff discontinue a product.", None, {}),
 ("USM-036", AC, ["USM-035"], "When staff discontinue a product, the system shall hide it from buyers.", None, {}),
 ("USM-040", EPIC, ["PRD-005", "PRD-006"], "Paying and refunds.", None, {}),
 ("USM-041", STORY, ["USM-040"], "A buyer pays for an order.", None, {}),
 ("USM-042", AC, ["USM-041"], "When a buyer pays, the system shall take a payment equal to the total of the order.", None, {}),
 ("USM-043", AC, ["USM-041"], "If the payment fails, then the system shall keep the order unpaid and tell the buyer.", None, {}),
 ("USM-044", STORY, ["USM-040"], "Staff refund a payment in full or in part.", None, {}),
 ("USM-045", AC, ["USM-044"], "If a refund would exceed the payment, then the system shall refuse it.", None, {}),
 ("USM-046", AC, ["USM-044"], "When staff refund a payment, the system shall record the refund and tell the buyer.", None, {}),

 ("UX-001", SCR, ["USM-002"], "Shows a product with its price and an Add button.", "Product page", {}),
 ("UX-002", ACT, ["UX-001", "USM-003"], "When the buyer presses Add, the product page shall show the order with the new line.", None, {}),
 ("UX-003", ACT, ["UX-001", "USM-004"], "While the order holds 10 lines, the product page shall disable Add.", None, {}),
 ("UX-004", SCR, ["USM-006", "USM-014"], "Shows the lines of the order, its total and a Place button.", "Order page", {}),
 ("UX-005", ACT, ["UX-004", "USM-007"], "When the buyer changes a quantity, the order page shall update the total.", None, {}),
 ("UX-006", ACT, ["UX-004", "USM-008"], "While the order is paid, the order page shall hide the quantity controls.", None, {}),
 ("UX-007", SCR, ["USM-009", "USM-012", "USM-017"], "Fields for street, city, postal code and country, and a list of saved addresses.", "Address form", {}),
 ("UX-008", ACT, ["UX-007", "USM-011"], "If the postal code is empty, then the address form shall mark the field.", None, {}),
 ("UX-009", ACT, ["UX-007", "USM-013"], "When the buyer picks a saved address, the address form shall fill the fields.", None, {}),
 ("UX-010", SCR, ["USM-021"], "A table of past orders with date and total.", "Orders list", {}),
 ("UX-011", SCR, ["USM-023"], "Shows the lines of a past order.", "Past order", {}),
 ("UX-012", SCR, ["USM-031", "USM-033", "USM-035"], "Fields for name, description and price, and a Discontinue button.", "Product editor", {}),
 ("UX-013", ACT, ["UX-012", "USM-032"], "If the price is zero or less, then the product editor shall show an error.", None, {}),
 ("UX-014", SCR, ["USM-041"], "Shows the total and takes the payment.", "Payment page", {}),
 ("UX-015", ACT, ["UX-014", "USM-043"], "If the payment fails, then the payment page shall show why.", None, {}),
 ("UX-016", SCR, ["USM-044"], "Shows a payment with its refunds and a field for the amount.", "Refund form", {}),
 ("UX-017", ACT, ["UX-016", "USM-045"], "If the amount exceeds what is left of the payment, then the refund form shall refuse it.", None, {}),
 ("UX-018", UXC, ["PRD-008"], "The user interface shall show every price with its currency.", None, {}),

 ("SYS-001", CON, ["PRD-001"], "The web client.", "Web", {"container_layer": "presentation"}),
 ("SYS-002", CON, ["PRD-001"], "The public API.", "API", {"container_layer": "application"}),
 ("SYS-003", CON, ["PRD-001"], "The services.", "Services", {"container_layer": "domain"}),
 ("SYS-010", COMP, ["SYS-003", "DOM-001"], "Holds the ordering rules.", "Ordering service", {"owns": ["src/ordering"], "depends_on": []}),
 ("SYS-011", IFC, ["SYS-010"], "Commands and queries on orders.", None, {}),
 ("SYS-012", COMP, ["SYS-003", "DOM-020"], "Holds the catalog rules.", "Catalog service", {"owns": ["src/catalog"], "depends_on": []}),
 ("SYS-013", IFC, ["SYS-012"], "Commands and queries on products.", None, {}),
 ("SYS-014", COMP, ["SYS-003", "DOM-030"], "Holds the billing rules.", "Billing service", {"owns": ["src/billing"], "depends_on": ["SYS-010"]}),
 ("SYS-015", IFC, ["SYS-014"], "Commands and queries on payments.", None, {}),
 ("SYS-020", COMP, ["SYS-002", "PRD-001"], "Routes requests to the services.", "Shop API", {"owns": ["src/api"], "depends_on": ["SYS-010", "SYS-012", "SYS-014"]}),
 ("SYS-021", IFC, ["SYS-020"], "The HTTP surface.", None, {}),
 ("SYS-030", COMP, ["SYS-001", "UX-001"], "The product page.", None, {"owns": ["src/ui/product"], "depends_on": ["SYS-020"]}),
 ("SYS-031", COMP, ["SYS-001", "UX-004"], "The order page.", None, {"owns": ["src/ui/order"], "depends_on": ["SYS-020"]}),
 ("SYS-032", COMP, ["SYS-001", "UX-007"], "The address form.", None, {"owns": ["src/ui/address"], "depends_on": ["SYS-020"]}),
 ("SYS-033", COMP, ["SYS-001", "UX-010", "UX-011"], "The history pages.", None, {"owns": ["src/ui/history"], "depends_on": ["SYS-020"]}),
 ("SYS-034", COMP, ["SYS-001", "UX-012"], "The product editor.", None, {"owns": ["src/ui/editor"], "depends_on": ["SYS-020"]}),
 ("SYS-035", COMP, ["SYS-001", "UX-014", "UX-016"], "The payment and refund pages.", None, {"owns": ["src/ui/billing"], "depends_on": ["SYS-020"]}),
]

# The model items each story-map or UX item truly relies on: what it would have to be read against.
RELY = {
 "USM-001": ["DOM-001"], "USM-020": ["DOM-001"], "USM-030": ["DOM-020"], "USM-040": ["DOM-030"],
 "USM-002": ["DOM-002", "DOM-003", "DOM-021"], "USM-003": ["DOM-003", "DOM-022"], "USM-004": ["DOM-006"], "USM-005": ["DOM-024"],
 "USM-006": ["DOM-002", "DOM-003"], "USM-007": ["DOM-008"], "USM-008": ["DOM-009"],
 "USM-009": ["DOM-002", "DOM-004"], "USM-010": ["DOM-007", "DOM-004"], "USM-011": ["DOM-004"],
 "USM-012": ["DOM-002", "DOM-011"], "USM-013": ["DOM-011", "DOM-004"],
 "USM-014": ["DOM-002"], "USM-015": ["DOM-008"], "USM-016": ["DOM-002", "DOM-003"],
 "USM-017": ["DOM-002", "DOM-004"], "USM-018": ["DOM-007", "DOM-004"],
 "USM-021": ["DOM-002"], "USM-022": ["DOM-002", "DOM-008"], "USM-023": ["DOM-002", "DOM-003"], "USM-024": ["DOM-003"],
 "USM-031": ["DOM-021", "DOM-022"], "USM-032": ["DOM-023"], "USM-033": ["DOM-021", "DOM-022"], "USM-034": ["DOM-003"],
 "USM-035": ["DOM-021", "DOM-024"], "USM-036": ["DOM-021"],
 "USM-041": ["DOM-031", "DOM-002"], "USM-042": ["DOM-033"], "USM-043": ["DOM-031", "DOM-002"],
 "USM-044": ["DOM-031", "DOM-032"], "USM-045": ["DOM-034"], "USM-046": ["DOM-032"],
 "UX-001": ["DOM-021", "DOM-022"], "UX-002": ["DOM-003"], "UX-003": ["DOM-006"],
 "UX-004": ["DOM-002", "DOM-003", "DOM-008"], "UX-005": ["DOM-008"], "UX-006": ["DOM-009"],
 "UX-007": ["DOM-004", "DOM-011"], "UX-008": ["DOM-004"], "UX-009": ["DOM-011", "DOM-004"],
 "UX-010": ["DOM-002", "DOM-008"], "UX-011": ["DOM-003"], "UX-012": ["DOM-021", "DOM-022"], "UX-013": ["DOM-023"],
 "UX-014": ["DOM-031", "DOM-033"], "UX-015": ["DOM-031"], "UX-016": ["DOM-031", "DOM-032"], "UX-017": ["DOM-034"],
 "UX-018": ["DOM-005", "DOM-022"],
}

def tier(k):
    return {"INT": "intent", "PRD": "prd", "USM": "usm", "DOM": "domain", "UX": "ux", "SYS": "system"}[k.split("-")[0]]

KIND = {i[0]: i[1] for i in ITEMS}
assert all(k in KIND and all(m in KIND and tier(m) == "domain" for m in ms) for k, ms in RELY.items())

# ====================================================================================== 2. the text before D55
# (line of the canon as written, counted from 0, its lines there, the lines before the decision), applied from the end
EDITS = [(35, [], ['| `USM` | Story-map items | `usm` |']),
 (36, ['| `USM` | Story-map items | `usm` |'], []),
 (45,
  ['TIERS = {"INT": "intent", "PRD": "prd", "DOM": "domain", "USM": "usm", "UX": "ux", "SYS": "system"}'],
  ['TIERS = {"INT": "intent", "PRD": "prd", "USM": "usm", "DOM": "domain", "UX": "ux", "SYS": "system"}']),
 (51,
  ['         "pm":     ["intent", "prd", "domain", "usm", "ux"],'],
  ['         "pm":     ["intent", "prd", "usm", "domain", "ux"],']),
 (54,
  ['         "expert": ["intent", "prd", "domain", "usm", "ux", "system"]}'],
  ['         "expert": ["intent", "prd", "usm", "domain", "ux", "system"]}']),
 (91,
  ['| Kind fields | A term requires nonempty `words`, each holding a letter or digit and distinct under I5 `fold`, '
   'and only a term carries them. Intent constraints require `constraint_type` of `limit`, `default` or `mandate`. '
   '`container_layer` is an M3 container layer, required on containers and optional on product constraints. A '
   'component requires `owns` and `depends_on`, possibly empty. Infrastructure containers may have `depends_on`, and '
   'so may story-map and UX items. Trust boundaries require nonempty `separates` |'],
  ['| Kind fields | A term requires nonempty `words`, each holding a letter or digit and distinct under I5 `fold`, '
   'and only a term carries them. Intent constraints require `constraint_type` of `limit`, `default` or `mandate`. '
   '`container_layer` is an M3 container layer, required on containers and optional on product constraints. A '
   'component requires `owns` and `depends_on`, possibly empty. Infrastructure containers may have `depends_on`. '
   'Trust boundaries require nonempty `separates` |']),
 (318,
  ['Item slices descend by system edges. Delegation crosses intervening tiers. Opening scope covers potential '
   'binders, committed outputs select actual ones. A dependency exposes its interfaces and, where it is a domain '
   'item, its children in the domain tier: near items hold them and a review covers them.'],
  ['Item slices descend by system edges. Delegation crosses intervening tiers. Opening scope covers potential '
   'binders, committed outputs select actual ones.']),
 (357,
  ['def exposed(i,g):',
   '    return {j.id for j in g.values() if (j.kind == "interface" or tier(j.id) == "domain")',
   '            and set(j.derives_from).intersection(i.depends_on) & g.keys()}',
   ''],
  []),
 (386,
  ['    below = {i.id for i in g.values() if x.id in i.derives_from + i.separates}',
   '    return capture({x.id} | below | exposed(g[x.id],g),g,accepted(),x)'],
  ['    return capture({x.id} | {i.id for i in g.values() if x.id in i.derives_from + i.separates},',
   '                   g,accepted(),x)']),
 (450, ['        out.update(inputs(i,g) | exposed(i,g))'], ['        out.update(inputs(i,g))']),
 (453,
  ['            if k in ps or (tier(j.id) == t and ps.intersection(i.derives_from) & g.keys()):'],
  ['            if (k in ps or (tier(j.id) == t and ps.intersection(i.derives_from) & g.keys())',
   '                    or (j.kind == "interface" and ps.intersection(i.depends_on) & g.keys())):']),
 (466,
  ['              or (t in ("usm","ux","system") and i.kind == "bounded_context")'],
  ['              or (t == "usm" and tier(i.id) == "domain")']),
 (468,
  ['                  ("non_functional_requirement","product_constraint")))}'],
  ['                  ("bounded_context","non_functional_requirement","product_constraint")))}']),
 (476,
  ['    linked = targets if task == "review" else targets | {',
   '        k for k in around if task == "handoff" or t == "system" or tier(k) == t}'],
  ['    linked = targets if task == "review" else targets | around']),
 (524,
  ['            if not (tier(k) == "domain" if tier(i.id) in ("usm","ux")',
   '                    else g[k].kind == "external_system" or i.kind == g[k].kind == "component"):'],
  ['            if g[k].kind != "external_system" and not i.kind == g[k].kind == "component":']),
 (1130,
  ['    rank = dict(intent=0,prd=1,domain=2,usm=3,ux=4,system=5)'],
  ['    rank = dict(intent=0,prd=1,usm=2,domain=2,ux=3,system=4)']),
 (1406, ['        hit = {i.id for i in g.values() if basis({i.id},g) & ids}'], []),
 (1408, ['            if i.id in hit:'], ['            if basis({i.id},g) & ids:']),
 (1410, ['            elif exposed(i,g) & hit:', '                out.add(i.id)'], [])]
BEFORE_SHA = "9b30dc097675e47c2fc2ac2fe4be4510450b911a73a6c8f95eee52bf63a541c3"

def before(s):
    lines = s.split("\n")
    for at, new, old in reversed(EDITS):
        assert lines[at:at + len(new)] == new, ("the canon moved on since D55, near line", at + 1)
        lines[at:at + len(new)] = old
    s = "\n".join(lines)
    assert hashlib.sha256(s.encode()).hexdigest() == BEFORE_SHA, "the canon moved on since D55"
    return s

# ====================================================================================== 3. the arrangements
def load():
    spec = importlib.util.spec_from_file_location("h", H); h = importlib.util.module_from_spec(spec)
    argv, sys.argv = sys.argv, [H, I]; spec.loader.exec_module(h); sys.argv = argv
    return h, open(I, encoding="utf-8").read()

def once(s, old, new):
    assert s.count(old) == 1, (s.count(old), old[:70]); return s.replace(old, new)

COMMON = '              or (t == "usm" and tier(i.id) == "domain")\n'
AROUND = "    around = near(targets,t,g)\n"
DEP = '            if g[k].kind != "external_system" and not i.kind == g[k].kind == "component":\n'
INP = '        j.id for j in children(i,g) if j.kind in ("interface","system_requirement")}\n'
BIND = '        if p.kind == "constraint" and t != "intent" and (not i or p.id not in i.departs_from):\n'

def no_read(s): return once(s, COMMON, "")
def read_terms(s):
    return once(no_read(s), AROUND, AROUND + '''    if t in ("usm","ux"):
        around |= {j.id for j in g.values() if tier(j.id) == "domain" and any(
            p.kind == "term" and uses(j,p) and uses(g[k],p) for k in targets & g.keys() for p in g.values())}
''')
def read_prd(s):
    return once(no_read(s), AROUND, AROUND + '''    if t in ("usm","ux"):
        up = closure(targets & g.keys(),lambda k: set(g[k].derives_from) & g.keys())
        ctx = {j.id for j in g.values() if j.kind == "bounded_context" and {k for k in up if tier(k) == "prd"}.intersection(j.derives_from)}
        around |= closure(ctx,lambda k: [j.id for j in children(g[k],g) if tier(j.id) == "domain"])
''')
def dep_rule(s):
    return once(no_read(s), DEP, DEP.replace(':\n', ' and not (\n                    tier(i.id) in ("usm","ux") and tier(k) == "domain"):\n'))
def dep_unit(s):
    return once(dep_rule(s), INP, INP.replace('if j.kind in ("interface","system_requirement")}',
        'if j.kind in ("interface","system_requirement")\n            or (i.kind == "aggregate" and j.kind == "invariant")}'))
def bind_terms(s):
    return once(no_read(s), BIND, '''        if tier(p.id) == "domain" and (t in ("usm","ux") if not i else (tier(i.id) in ("usm","ux") and any(
                q.kind == "term" and uses(i,q) and uses(p,q) for q in g.values()))):
            out.add(p.id)
''' + BIND)

NEAR = '                    or (j.kind == "interface" and ps.intersection(i.depends_on) & g.keys())):\n'
SYSC = '              or (t == "system" and (tier(i.id) == "system" or i.kind in\n'
def dep_read(s):
    s = once(dep_rule(s), NEAR, NEAR.replace('j.kind == "interface"', '(j.kind == "interface" or tier(j.id) == "domain")'))
    return once(s, SYSC, '              or (t in ("usm","ux") and i.kind == "bounded_context")\n' + SYSC)

CTX = "    return capture({x.id} | {i.id for i in g.values() if x.id in i.derives_from + i.separates},\n"
def dep_cover(s):
    "S2c, and a review also covers the model children of what its item depends on (one hop, the dependent alone)."
    return once(dep_read(s), CTX, """    return capture({x.id} | {i.id for i in g.values() if x.id in i.derives_from + i.separates
                             or (tier(i.id) == "domain" and set(i.derives_from).intersection(g[x.id].depends_on))},\n""")

USE = [k for k in RELY]
def edges_none(k): return [], []
def edges_parent(k): return list(RELY.get(k, [])), []
def edges_dep(k): return [], list(RELY.get(k, []))
def edges_dep_story_only(k): return ([], list(RELY.get(k, []))) if tier(k) == "usm" else ([], [])

def edges_below(k):
    """B0: a model item takes as parents the stories that rely on it, and the story of each criterion that does, where
    the kinds table of that canon lets it (M3: bounded context, aggregate, entity and invariant, no value object)."""
    if tier(k) != "domain" or KIND[k] == VO: return [], []
    story = lambda j: j if KIND[j] == STORY else next(p for i, _, ps, *_ in ITEMS if i == j for p in ps)
    return sorted({story(j) for j, ms in RELY.items() if k in ms and KIND.get(j) in (STORY, AC)}), []

# name: (text patch, extra parents and dependencies of an item, patch of the harness)
def allow_parents(h):
    dom = set(h._DOMAIN)
    for kind in ("epic", "story", "acceptance_criterion", "screen", "interaction", "ux_constraint"):
        parts, more = h.PARENTS[kind]; h.PARENTS[kind] = (parts, set(more) | dom)
class _NoDeps:
    "An item as the shape check sees it when story-map and UX items may depend on model items."
    def __init__(self, i): self._i = i
    def __getattr__(self, name): return [] if name == "depends_on" else getattr(self._i, name)

def allow_deps(h):
    inner = h.shape_fault
    def shape_fault(i, g, tiers, ears):
        if isinstance(i.id, str) and i.id.split("-")[0] in ("USM", "UX") and i.depends_on:
            i = _NoDeps(i)
        return inner(i, g, tiers, ears)
    h.shape_fault = shape_fault

VARIANTS = {
    "P0 peers, nothing read":            (no_read, edges_none, None),
    "P1 peers, whole model read":        (lambda s: s, edges_none, None),
    "P2 peers, read by shared term":     (read_terms, edges_none, None),
    "P3 peers, read by shared requirement": (read_prd, edges_none, None),
    "S1 model above, as added parents":  (no_read, edges_parent, allow_parents),
    "S2 model above, as dependencies":   (dep_rule, edges_dep, allow_deps),
    "S2u the same, aggregate with its invariants": (dep_unit, edges_dep, allow_deps),
    "S2s the same, stories declare and UX inherits": (dep_rule, edges_dep_story_only, allow_deps),
    "S3 model above, bound by shared term": (bind_terms, edges_none, None),
    "S2c dependencies, read with their children, contexts common": (dep_read, edges_dep, allow_deps),
    "S2m the same, and a review covers those children": (dep_cover, edges_dep, allow_deps),
    "D55 the canon as written": (lambda s: s, edges_dep, None),
    "B0 the canon before D54, the model below the story map": (None, edges_below, None),
}

# The canon before D54 had its terms in the domain tier, where a term binds nothing, so B0 leaves the terms out.
BASE = "6b2104c"
BASE_HARNESS = os.path.join(HERE, "2026-12-20-d53-fixtures.py")
def base_text():
    return subprocess.run(["git", "-C", HERE, "show", BASE + ":v04/vibeloom-implementation.md"],
                          capture_output=True, text=True, check=True).stdout

class Sim:
    def __init__(self, name):
        self.name = name
        self.patch, self.edges, fix = VARIANTS[name]
        if name.startswith("B0"):
            global H, ITEMS
            H = BASE_HARNESS
            ITEMS = [i for i in ITEMS if i[1] != T]
            for i in [k for k in KIND if KIND[k] == T]: del KIND[i]
            self.h, _ = load()
            inner = self.h.Engine.item      # that canon gave an item no title
            self.h.Engine.item = lambda e, id, kind, parents=(), text="", title=None, **kw: inner(e, id, kind, parents, text, **kw)
            self.src = base_text()
            return
        self.h, src = load()
        if fix: fix(self.h)
        self.src = src if name.startswith("D55") else self.patch(before(src))

    def item(self, e, row, extra_parents=None, extra_deps=None):
        k, kind, parents, text, title, kw = row
        ps, ds = self.edges(k) if extra_parents is None else (extra_parents, extra_deps)
        kw = dict(kw)
        if ds: kw["depends_on"] = list(kw.get("depends_on", [])) + ds
        return e.item(k, kind, list(parents) + ps, text, title=title, **kw)

    def fresh(self):
        h = self.h
        e = h.Engine(self.src); ns = e.ns
        for f in ("fold", "whole"):
            if f in ns: ns[f] = functools.lru_cache(maxsize=None)(ns[f])
        e.start()
        return e

    def build(self):
        e = self.fresh(); ns = e.ns
        e.write(*[self.item(e, row) for row in ITEMS])
        g = ns["live_graph"]()
        assert len(g) == len(ITEMS)
        faults = [(f.check, f.detail if isinstance(f.detail, str) else f.detail[0]) for f in self.graph_findings(e)]
        assert not faults, faults[:5]
        for x in list(ns["active"]()):
            if x.lifecycle == "current" and not ns["latest_review"](x):
                e.review(ns["ref"](x))
        assert not self.unreviewed(e)
        return e

    def graph_findings(self, e):
        ns = e.ns
        return [f for x in ns["active"]() if x.lifecycle == "current" for f in ns["findings_about"](x)
                if f.disposition == "block"]

    def unreviewed(self, e):
        ns = e.ns
        return {x.id for x in ns["active"]() if x.lifecycle == "current" and not ns["latest_review"](x)}

def size(e, p):
    "Items in a pack apart from the common ones, the model items among them, and the bytes of all its item texts."
    ns = e.ns; g = ns["live_graph"]()
    refs = {r.id for r in list(p.targets) + list(p.near)}
    common = {r.id for r in p.common}
    text = lambda k: len(getattr(g[k], "title", None) or "") + len(g[k].text) + 60 if k in g else 60
    return dict(items=len(refs - common), model=len({k for k in refs | common if k.startswith("DOM")}),
                common=len(common), bytes=sum(text(k) for k in refs | common), ids=sorted(refs | common))

# ====================================================================================== 4. the measurements
if len(sys.argv) < 2 or sys.argv[1] == "list":
    print("\n".join(VARIANTS)); sys.exit(0)
name = [n for n in VARIANTS if n.startswith(sys.argv[1])][0]
sim = Sim(name)
out = {"variant": name, "scenarios": {}}
T0 = time.time()

def by_tier(ids):
    d = {}
    for k in ids: d[tier(k)] = d.get(tier(k), 0) + 1
    return d

def review_pack(e, k):
    ns = e.ns
    return size(e, ns["review_pack"](ns["current"](k)))

# ---------------------------------------------------------------- the standing project
e = sim.build(); ns = e.ns
packs = {k: review_pack(e, k) for k in KIND}
def stat(t, field):
    v = [packs[k][field] for k in KIND if tier(k) == t]
    return dict(median=statistics.median(v), max=max(v))
out["review_pack"] = {t: dict(items=stat(t, "items"), model=stat(t, "model"), bytes=stat(t, "bytes")) for t in ("domain", "usm", "ux", "system")}
pairs = [(k, m) for k, ms in RELY.items() for m in ms]
out["readable"] = sum(m in packs[k]["ids"] for k, m in pairs) / len(pairs)
g = ns["live_graph"]()
out["in_basis"] = sum(m in ns["basis"]({k}, g) for k, m in pairs) / len(pairs)
hub = packs["DOM-002"]
out["hub_review_pack"] = dict(items=hub["items"], bytes=hub["bytes"])

def scenario(label, act, must=(), detect=None, before=None):
    e = sim.build(); ns = e.ns
    extra = before(e) if before else {}
    changed = act(e)
    ended = sim.unreviewed(e) - set(changed)
    r = dict(ended=len(ended), by_tier=by_tier(ended), must=list(must), caught=sorted(set(must) & ended),
             missed=sorted(set(must) - ended), **extra)
    if detect:
        k, m = detect
        r["sees"] = m in review_pack(e, k)["ids"]
    out["scenarios"][label] = r
    return e

def change(k, text, **kw):
    return lambda e: [e.change(k, text, **kw).id]

scenario("C1 an invariant changes its number (10 to 20 lines)",
         change("DOM-006", "The order shall hold at most 20 lines."), must=["USM-004", "UX-003"])
def new_invariant(e):
    return [e.add("DOM-041", "invariant", ["DOM-002"], "While the order is placed, the order shall keep its address unchanged.", title="Fixed address").id]
scenario("C2 a new invariant arrives on the hub aggregate", new_invariant, must=["USM-017", "USM-018"])
scenario("C3 a value object gains a field (address gets a region)",
         change("DOM-004", "Street, city, region, postal code and country."), must=["UX-007"])
scenario("C4 the hub aggregate changes its meaning",
         change("DOM-002", "An order with its lines, changed as one unit. It may be shared by several buyers."))
scenario("C5 a bounded context is reworded, meaning unchanged",
         change("DOM-001", "Orders, their lines and where they are sent.", editorial=True))
scenario("C6 a human changes a story against a rule of the model",
         change("USM-006", "A buyer changes the quantity of a line or removes it, even after paying."),
         must=["USM-008", "UX-006"], detect=("USM-006", "DOM-009"))

NEED = ["DOM-002", "DOM-003", "DOM-021", "DOM-024", "DOM-006"]
def derive_pack(e):
    ns = e.ns
    p = ns["pack_for"]("derive", "usm", [ns["ref"](ns["current"]("USM-001"))], None, ns["live_graph"](), ns["accepted"]())
    s = size(e, p)
    return dict(derive_items=s["items"], derive_model=s["model"], derive_bytes=s["bytes"],
                derive_sees=[m for m in NEED if m in s["ids"]], derive_needs=NEED)
def new_story(e):
    RELY["USM-050"] = ["DOM-002", "DOM-003", "DOM-021"]
    story = sim.item(e, ("USM-050", "story", ["USM-001"], "A buyer repeats a past order.", None, {}))
    if not name.startswith("B0"):
        return [e.write(story).id]
    KIND["USM-050"] = STORY      # B0: each model item the story relies on takes it as one more parent
    e.write(story, *[sim.item(e, row) for row in ITEMS if row[0] in RELY["USM-050"]])
    del KIND["USM-050"]
    return ["USM-050"]
scenario("C7 a new story arrives for the existing model", new_story, before=derive_pack)
scenario("C8 a designer adds a field the model lacks",
         change("UX-010", "A table of past orders with date, total and the name of the gift recipient."),
         detect=("UX-010", "DOM-002"))
scenario("C9 a rule changes in the product tier",
         change("PRD-007", "The system shall deliver each order to one or more addresses."), must=["DOM-007", "USM-010"])
scenario("C10 a hub entity changes its meaning (a line follows the current price)",
         change("DOM-003", "A line holds a product, a quantity and the current price of the product."), must=["USM-034"])

# ---------------------------------------------------------------- a handoff that delivers one story
def handoff(roots):
    e = sim.build(); ns = e.ns
    e.drafts.append(ns["draft_result"](True, "astra", "gpt", [], {}, None, None, "goal", ["why"], ["inv"]))
    u = ns["generate"]("handoff", "system", [ns["ref"](ns["current"](k)) for k in roots])
    assert u.outcome == "ok", u.outcome
    s = size(e, e.packs[-1])
    need = ["DOM-003", "DOM-006", "DOM-024", "DOM-022"]
    return dict(scope=list(e.work[-1].write_scope), items=s["items"], model=s["model"], bytes=s["bytes"],
                sees=[m for m in need if m in s["ids"]], needs=need)
out["handoff_story"] = handoff(["USM-002"])
out["handoff_story_criteria"] = handoff(["USM-002", "USM-003", "USM-004", "USM-005"])
out["handoff_story_criteria_context"] = handoff(["USM-002", "USM-003", "USM-004", "USM-005", "DOM-001", "DOM-020"])
out["seconds"] = round(time.time() - T0)
os.makedirs(OUT, exist_ok=True)
json.dump(out, open(os.path.join(OUT, name.split()[0] + ".json"), "w"), indent=1)
print(name, out["seconds"], "s")
