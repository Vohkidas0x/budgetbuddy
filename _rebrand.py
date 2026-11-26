# -*- coding: utf-8 -*-
from pathlib import Path

root = Path(r"c:\Users\ysadi\Downloads\my-site")

setting = root / "setting.html"
settings = root / "settings.html"
transation = root / "transation-detail.html"
transaction = root / "transaction-detail.html"

if setting.exists():
    setting.replace(settings)
if transation.exists():
    transation.replace(transaction)

RECENT = """                                <h5 class="mb-4">Recent transactions</h5>

                                <div class="d-flex flex-wrap align-items-center mb-4">
                                    <div class="d-flex align-items-center">
                                        <img src="images/profile/senior-man-white-sweater-eyeglasses.jpg" class="profile-image img-fluid" alt="">

                                        <div>
                                            <p>
                                                <a href="transaction-detail.html">Kaspar Rebane</a>
                                            </p>

                                            <small class="text-muted">Shared rent</small>
                                        </div>
                                    </div>

                                    <div class="ms-auto">
                                        <small>01/11/2026</small>
                                        <strong class="d-block text-danger"><span class="me-1">-</span> €180</strong>
                                    </div>
                                </div>

                                <div class="d-flex flex-wrap align-items-center mb-4">
                                    <div class="d-flex align-items-center">
                                        <img src="images/profile/young-beautiful-woman-pink-warm-sweater.jpg" class="profile-image img-fluid" alt="">

                                        <div>
                                            <p>
                                                <a href="transaction-detail.html">Elisa</a>
                                            </p>

                                            <small class="text-muted">Mobile plan</small>
                                        </div>
                                    </div>

                                    <div class="ms-auto">
                                        <small>08/11/2026</small>
                                        <strong class="d-block text-danger"><span class="me-1">-</span> €12.99</strong>
                                    </div>
                                </div>

                                <div class="d-flex flex-wrap align-items-center">
                                    <div class="d-flex align-items-center">
                                        <img src="images/profile/young-woman-with-round-glasses-yellow-sweater.jpg" class="profile-image img-fluid" alt="">

                                        <div>
                                            <p><a href="transaction-detail.html">Rimi</a></p>

                                            <small class="text-muted">Groceries</small>
                                        </div>
                                    </div>

                                    <div class="ms-auto">
                                        <small>12/11/2026</small>
                                        <strong class="d-block text-danger"><span class="me-1">-</span> €28.40</strong>
                                    </div>
                                </div>
"""

TBODY = """                                        <tbody>
                                            <tr>
                                                <td scope="row">Nov 12, 2026</td>

                                                <td scope="row">6:40 PM</td>

                                                <td scope="row">Rimi</td>

                                                <td scope="row">Card</td>

                                                <td class="text-danger" scope="row">
                                                    <span class="me-1">-</span>
                                                    €28.40
                                                </td>

                                                <td scope="row">€842.50</td>

                                                <td scope="row">
                                                    <span class="badge text-bg-success">
                                                        Success
                                                    </span>
                                                </td>
                                            </tr>

                                            <tr>
                                                <td scope="row">Nov 8, 2026</td>

                                                <td scope="row">1:15 PM</td>

                                                <td scope="row">Bolt</td>

                                                <td scope="row">Card</td>

                                                <td class="text-danger" scope="row">
                                                    <span class="me-1">-</span>
                                                    €9.40
                                                </td>

                                                <td scope="row">€870.90</td>

                                                <td scope="row">
                                                    <span class="badge text-bg-success">
                                                        Success
                                                    </span>
                                                </td>
                                            </tr>

                                            <tr>
                                                <td scope="row">Nov 1, 2026</td>

                                                <td scope="row">9:00 AM</td>

                                                <td scope="row">Dorm rent</td>

                                                <td scope="row">Bank transfer</td>

                                                <td class="text-danger" scope="row">
                                                    <span class="me-1">-</span>
                                                    €180.00
                                                </td>

                                                <td scope="row">€880.30</td>

                                                <td scope="row">
                                                    <span class="badge text-bg-success">
                                                        Success
                                                    </span>
                                                </td>
                                            </tr>

                                            <tr>
                                                <td scope="row">Oct 28, 2026</td>

                                                <td scope="row">8:20 PM</td>

                                                <td scope="row">Apollo</td>

                                                <td scope="row">Card</td>

                                                <td class="text-danger" scope="row">
                                                    <span class="me-1">-</span>
                                                    €16.90
                                                </td>

                                                <td scope="row">€1,060.30</td>

                                                <td scope="row">
                                                    <span class="badge text-bg-success">
                                                        Success
                                                    </span>
                                                </td>
                                            </tr>

                                            <tr>
                                                <td scope="row">Oct 20, 2026</td>

                                                <td scope="row">12:10 PM</td>

                                                <td scope="row">Family transfer</td>

                                                <td scope="row">Incoming</td>

                                                <td class="text-success" scope="row">
                                                    <span class="me-1">+</span>
                                                    €200.00
                                                </td>

                                                <td scope="row">€1,077.20</td>

                                                <td scope="row">
                                                    <span class="badge text-bg-success">
                                                        Success
                                                    </span>
                                                </td>
                                            </tr>

                                            <tr>
                                                <td scope="row">Oct 15, 2026</td>

                                                <td scope="row">7:45 AM</td>

                                                <td scope="row">Ühiskaart</td>

                                                <td scope="row">Card</td>

                                                <td class="text-danger" scope="row">
                                                    <span class="me-1">-</span>
                                                    €30.00
                                                </td>

                                                <td scope="row">€877.20</td>

                                                <td scope="row">
                                                    <span class="badge text-bg-success">
                                                        Success
                                                    </span>
                                                </td>
                                            </tr>

                                            <tr>
                                                <td scope="row">Oct 4, 2026</td>

                                                <td scope="row">6:30 PM</td>

                                                <td scope="row">Wolt</td>

                                                <td scope="row">Card</td>

                                                <td class="text-danger" scope="row">
                                                    <span class="me-1">-</span>
                                                    €14.20
                                                </td>

                                                <td scope="row">€907.20</td>

                                                <td scope="row">
                                                    <span class="badge text-bg-success">
                                                        Success
                                                    </span>
                                                </td>
                                            </tr>

                                            <tr>
                                                <td scope="row">Sep 28, 2026</td>

                                                <td scope="row">10:00 AM</td>

                                                <td scope="row">Scholarship</td>

                                                <td scope="row">Incoming</td>

                                                <td class="text-success" scope="row">
                                                    <span class="me-1">+</span>
                                                    €150.00
                                                </td>

                                                <td scope="row">€921.40</td>

                                                <td scope="row">
                                                    <span class="badge text-bg-success">
                                                        Success
                                                    </span>
                                                </td>
                                            </tr>

                                            <tr>
                                                <td scope="row">Sep 12, 2026</td>

                                                <td scope="row">4:15 PM</td>

                                                <td scope="row">Rahva Raamat</td>

                                                <td scope="row">Card</td>

                                                <td class="text-danger" scope="row">
                                                    <span class="me-1">-</span>
                                                    €22.00
                                                </td>

                                                <td scope="row">€771.40</td>

                                                <td scope="row">
                                                    <span class="badge text-bg-success">
                                                        Success
                                                    </span>
                                                </td>
                                            </tr>

                                            <tr>
                                                <td scope="row">Sep 1, 2026</td>

                                                <td scope="row">9:00 AM</td>

                                                <td scope="row">Dorm rent</td>

                                                <td scope="row">Bank transfer</td>

                                                <td class="text-danger" scope="row">
                                                    <span class="me-1">-</span>
                                                    €180.00
                                                </td>

                                                <td scope="row">€793.40</td>

                                                <td scope="row">
                                                    <span class="badge text-bg-danger">
                                                        Pending
                                                    </span>
                                                </td>
                                            </tr>
                                        </tbody>"""

FAQ = """                                <strong class="d-block mb-2">What is BudgetBuddy?</strong>

                                <p>BudgetBuddy is a personal budgeting app for students in Estonia. It keeps rent, food, transport, and savings in one place, in euros.</p>
                                
                                <strong class="d-block mt-3 mb-2">How do I set a monthly budget?</strong>

                                <p>Open Wallet and compare this month’s spending with the money you have left. A useful split for Tartu or Tallinn is rent, groceries, transport, and everything else.</p>

                                <strong class="d-block mt-3 mb-2">Can I track a shared dorm expense?</strong>

                                <p>Yes. Add the payment under your name, then note who owes a share. The sample rent payment to Kaspar Rebane is a shared dorm bill.</p>

                                 <strong class="d-block mt-3 mb-2">What if a payment is still pending?</strong>

                                 <p>Pending payments stay in your wallet until the bank confirms them. They still count toward this month’s budget, so the balance does not look higher than it is.</p>"""


def replace_once(text, old, new, label):
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"{label}: expected 1 occurrence, found {count}")
    return text.replace(old, new, 1)


def replace_recent(text, label):
    start = text.find('<h5 class="mb-4">Recent Transations</h5>')
    if start < 0:
        raise SystemExit(f"{label}: recent heading missing")
    end = text.find('<div class="border-top pt-4 mt-4 text-center">', start)
    if end < 0:
        # wallet has no "view all" button; stop at the closing of the block
        end = text.find("\n                            </div>\n\n                        </div>\n                    </div>", start)
        if end < 0:
            raise SystemExit(f"{label}: recent block end missing")
    return text[:start] + RECENT + text[end:]


def fix_aria(text, page):
    if page == "index.html":
        if 'href="index.html"' not in text or text.count('aria-current="page"') < 1:
            raise SystemExit("index aria-current missing")
        return text
    old = '<a class="nav-link" aria-current="page" href="index.html">'
    new = '<a class="nav-link" href="index.html">'
    if text.count(old) != 1:
        raise SystemExit(f"{page}: overview aria marker count {text.count(old)}")
    text = text.replace(old, new, 1)
    targets = {
        "wallet.html": "wallet.html",
        "profile.html": "profile.html",
        "settings.html": "settings.html",
        "help-center.html": "help-center.html",
    }
    href = targets.get(page)
    if href:
        old_active = f'<a class="nav-link active" href="{href}">'
        new_active = f'<a class="nav-link active" aria-current="page" href="{href}">'
        if text.count(old_active) != 1:
            raise SystemExit(f"{page}: active link count {text.count(old_active)}")
        text = text.replace(old_active, new_active, 1)
    return text


def shared(text):
    text = text.replace("setting.html", "settings.html")
    text = text.replace("transation-detail.html", "transaction-detail.html")
    text = text.replace("custom-block-transations", "custom-block-transactions")
    text = text.replace("custom-block-transation-detail", "custom-block-transaction-detail")
    text = text.replace("Mini Finance", "BudgetBuddy")
    text = text.replace("BudgetBuddy Dashboard Template", "BudgetBuddy - Overview")
    text = text.replace("BudgetBuddy - Wallet Page", "BudgetBuddy - Wallet")
    text = text.replace("BudgetBuddy - Profile Page", "BudgetBuddy - Profile")
    text = text.replace("BudgetBuddy - Settings", "BudgetBuddy - Settings")
    text = text.replace("BudgetBuddy - Transaction Detail", "BudgetBuddy - Transaction detail")
    text = text.replace("Copyright © BudgetBuddy 2048", "Copyright © BudgetBuddy 2026")
    text = text.replace('<meta name="description" content="">', '<meta name="description" content="BudgetBuddy is a personal budgeting app for students in Estonia.">')
    text = text.replace("Thomas Edison", "Liis Tamm")
    text = text.replace("Thomas", "Liis")
    text = text.replace("thomas@site.com", "liis.tamm@ut.ee")
    text = text.replace("(60) 12 345 6789", "+372 5555 0142")
    text = text.replace("Your account has been created successfuly.", "Your BudgetBuddy account is ready.")
    text = text.replace("Please check. We have sent a Daily report.", "Your weekly spending summary is ready.")
    text = text.replace("Please check. We have sent Daily report.", "Your weekly spending summary is ready.")
    text = text.replace("Account verification failed.", "Your grocery budget is almost used up.")
    text = text.replace("Still can’t find what you looking for?", "Still can’t find what you’re looking for?")
    text = text.replace('href="tel: 305-240-9671" class="ms-2">\n                                        (60) \n                                        305-240-9671',
                        'href="tel:+37255512048" class="ms-2">\n                                        +372 5551 2048')
    wallet_label = text.count("My Wallet")
    if wallet_label != 1:
        raise SystemExit(f"My Wallet count {wallet_label}")
    text = text.replace("My Wallet", "Wallet")
    upgrade = text.count(">Upgrade</a>")
    if upgrade != 1:
        raise SystemExit(f"Upgrade count {upgrade}")
    text = text.replace(">Upgrade</a>", ">Student Plus</a>")
    text = text.replace("<small>Top up</small>", "<small>Add money</small>")
    text = text.replace("<small>Scan & Pay</small>", "<small>Scan receipt</small>")
    text = text.replace("<h5 class=\"text-white mb-4\">Send Money</h5>", "<h5 class=\"text-white mb-4\">Split a bill</h5>")
    text = text.replace("<span class=\"d-block\">Tiktok</span>", "<span class=\"d-block\">TikTok</span>")
    text = text.replace("<span class=\"d-block\">Youtube</span>", "<span class=\"d-block\">YouTube</span>")
    text = text.replace("placeholder=\"John Doe\"", "placeholder=\"Liis Tamm\"")
    text = text.replace("placeholder=\"Johndoe@gmail.com\"", "placeholder=\"liis.tamm@ut.ee\"")
    return text


pages = {
    "index.html": root / "index.html",
    "wallet.html": root / "wallet.html",
    "profile.html": root / "profile.html",
    "settings.html": settings,
    "help-center.html": root / "help-center.html",
    "transaction-detail.html": transaction,
}

for name, path in pages.items():
    text = path.read_text(encoding="utf-8")
    if name in ("index.html", "wallet.html"):
        text = replace_recent(text, name)
    if name == "wallet.html":
        start = text.find("                                        <tbody>")
        end = text.find("                                        </tbody>", start)
        if start < 0 or end < 0:
            raise SystemExit("wallet tbody missing")
        text = text[:start] + TBODY + text[end + len("                                        </tbody>"):]
        text = text.replace("<h5 class=\"mb-4\">Account Activities</h5>", "<h5 class=\"mb-4\">Spending</h5>")
        text = text.replace("<h2 class=\"mt-2 mb-3\">$254,800</h2>", "<h2 class=\"mt-2 mb-3\">€842.50</h2>")
    if name == "index.html":
        text = text.replace("<h2 class=\"mt-2 mb-3\">$254,800</h2>", "<h2 class=\"mt-2 mb-3\">€842.50</h2>")
        text = text.replace("<small class=\"text-muted\">Hello Thomas, welcome back!</small>",
                            "<small class=\"text-muted\">Hello Liis, here is your November budget.</small>")
        text = text.replace("<h5 class=\"mb-4\">History</h5>", "<h5 class=\"mb-4\">This month</h5>")
        text = text.replace("<h5 class=\"mb-4\">Exchange Rate</h5>", "<h5 class=\"mb-4\">Rates in euros</h5>")
        text = text.replace("<p>GPD</p>", "<p>GBP</p>")
        text = text.replace("<h6>1 US Dollar</h6>", "<h6>1 US dollar</h6>")
        text = text.replace("<h6>1 Singapore Dollar</h6>", "<h6>1 Singapore dollar</h6>")
        text = text.replace("<h6>1 British Pound</h6>", "<h6>1 British pound</h6>")
        text = text.replace("<h6>1 Australian Dollar</h6>", "<h6>1 Australian dollar</h6>")
        text = text.replace("<h6>1 Euro</h6>", "<h6>1 euro</h6>")
        text = text.replace("<h6>1.0931</h6>", "<h6>0.9210</h6>")
        text = text.replace("<h6>1.0821</h6>", "<h6>0.9140</h6>")
        text = text.replace("<h6>0.6901</h6>", "<h6>0.6980</h6>")
        text = text.replace("<h6>0.6201</h6>", "<h6>0.6910</h6>")
        text = text.replace("<h6>1.1520</h6>", "<h6>1.1740</h6>")
        text = text.replace("<h6>1.1412</h6>", "<h6>1.1660</h6>")
        text = text.replace("<h6>0.6110</h6>", "<h6>0.6020</h6>")
        text = text.replace("<h6>0.5110</h6>", "<h6>0.5960</h6>")
        text = text.replace("<h6>1.1020</h6>", "<h6>1.0000</h6>")
        text = text.replace("<h6>1.1010</h6>", "<h6>1.0000</h6>")
        text = text.replace("labels: ['Balance', 'Expense', 'Credit Loan',],",
                            "labels: ['Left to spend', 'Spent', 'Saved'],")
        text = text.replace("text: '$ (thousands)'", "text: 'EUR'")
        text = text.replace('return "$ " + val + " thousands"', 'return "€" + val')
        text = text.replace("View all transations", "View all transactions")
    if name == "profile.html":
        text = text.replace("<span>March 5, 1992</span>", "<span>March 5, 2004</span>")
        text = text.replace("<span>551 Swanston Street, Melbourne</span>", "<span>Narva mnt 25, 51009 Tartu</span>")
        text = text.replace("<span>Personal</span>", "<span>Student</span>")
        text = text.replace("<span>July 19, 2020</span>", "<span>September 2, 2024</span>")
        text = text.replace("<span>July 18, 2032</span>", "<span>September 2, 2028</span>")
    if name == "settings.html":
        old_btn = """                                                <button type="submit" class="form-control ms-2">
                                                    Update Password
                                                </button>
                                            </div>
                                        </form>
                                    </div>
                                </div>"""
        new_btn = """                                                <button type="submit" class="form-control ms-2">
                                                    Save preferences
                                                </button>
                                            </div>
                                        </form>
                                    </div>
                                </div>"""
        text = replace_once(text, old_btn, new_btn, "settings notification button")
    if name == "help-center.html":
        start = text.find('<strong class="d-block mb-2">What is Mini Finance Template?</strong>')
        end = text.find("</div>\n                        </div>\n\n                        <div class=\"col-lg-5 col-12\">", start)
        if start < 0 or end < 0:
            raise SystemExit(f"faq markers {start} {end}")
        text = text[:start] + FAQ + "\n                            " + text[end:]
    if name == "transaction-detail.html":
        text = text.replace("<h1 class=\"h2 mb-0\">Transations Detail</h1>", "<h1 class=\"h2 mb-0\">Transaction detail</h1>")
        text = text.replace("<p>Store</p>", "<p>Rimi</p>")
        text = text.replace("<small class=\"text-muted\">Payment Received</small>", "<small class=\"text-muted\">Groceries</small>")
        text = text.replace("<small>22/8/2023</small>", "<small>12/11/2026</small>")
        text = text.replace("<strong class=\"d-block text-success\"><span class=\"me-1\">+</span> $280</strong>",
                            "<strong class=\"d-block text-danger\"><span class=\"me-1\">-</span> €28.40</strong>")
        text = text.replace("<h6>Transation ID</h6>", "<h6>Transaction ID</h6>")
        text = text.replace("<p>283J3S0EL023</p>", "<p>BB-2026-1142</p>")
        text = text.replace("<p>Shopee</p>", "<p>Weekly shop in Tartu</p>")
        text = text.replace("<p>C2C Transfer</p>", "<p>Card</p>")
        text = text.replace("<h6>Amounts</h6>", "<h6>Amount</h6>")
        text = text.replace("<p>$280</p>", "<p>€28.40</p>")

    text = shared(text)
    text = fix_aria(text, name)
    path.write_text(text, encoding="utf-8", newline="\n")
    print("updated", name)

css_path = root / "css" / "tooplate-mini-finance.css"
css = css_path.read_text(encoding="utf-8")
css2 = css.replace("custom-block-transations", "custom-block-transactions")
css2 = css2.replace("custom-block-transation-detail", "custom-block-transaction-detail")
if css2 == css:
    raise SystemExit("css unchanged")
css_path.write_text(css2, encoding="utf-8", newline="\n")
print("updated css")
