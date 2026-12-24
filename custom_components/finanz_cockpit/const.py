"""Constants for Finanz-Cockpit."""

DOMAIN = "finanz_cockpit"
BANK_DOMAIN = "enablebanking"
SIGNAL_UPDATED = f"{DOMAIN}_updated"

CONF_ACCOUNTS = "accounts"
CONF_AI_ENTITY = "ai_entity"
CONF_AI_TRANSACTIONS = "ai_transactions"
CONF_ALL_USERS = "all_users"
CONF_KEEP_IMAGES = "keep_images"

# Banks usually allow four transaction requests per account and day (PSD2).
MAX_SYNCS_PER_DAY = 3
FIRST_SYNC_DAYS = 89
OVERLAP_DAYS = 10
KEEP_TRANSACTION_DAYS = 400

MAX_UPLOAD_BYTES = 12 * 1024 * 1024
MAX_PAGES = 6

DEFAULT_BUDGETS = {
    "de": [
        ("Lebensmittel", "Supermarkt, Discounter, Bäcker, Getränke", "mdi:cart", "#34d399"),
        ("Drogerie", "dm, Rossmann, Hygiene, Putzmittel", "mdi:bottle-tonic-plus", "#f472b6"),
        ("Tanken & Laden", "Nur Kraftstoff und Ladestrom", "mdi:gas-station", "#fbbf24"),
        ("Restaurant & Lieferdienst", "Imbiss, Café, Lieferdienst", "mdi:food", "#fb923c"),
        ("Haushalt & Baumarkt", "Möbel, Werkzeug, Garten, Technik", "mdi:hammer-wrench", "#38bdf8"),
        ("Kleidung", "Kleidung und Schuhe", "mdi:tshirt-crew", "#a78bfa"),
        ("Gesundheit", "Apotheke, Arzt, Brille", "mdi:medical-bag", "#fb7185"),
        ("Freizeit", "Hobby, Kino, Spiele, Bücher, Ausflüge", "mdi:party-popper", "#22d3ee"),
        ("Sonstiges", "Alles, was sonst nirgends passt", "mdi:dots-horizontal-circle", "#94a3b8"),
    ],
    "en": [
        ("Groceries", "Supermarket, bakery, drinks", "mdi:cart", "#34d399"),
        ("Drugstore", "Hygiene, cleaning supplies", "mdi:bottle-tonic-plus", "#f472b6"),
        ("Fuel & charging", "Only fuel and electricity for the car", "mdi:gas-station", "#fbbf24"),
        ("Eating out", "Restaurants, cafés, delivery", "mdi:food", "#fb923c"),
        ("Household & DIY", "Furniture, tools, garden, tech", "mdi:hammer-wrench", "#38bdf8"),
        ("Clothing", "Clothes and shoes", "mdi:tshirt-crew", "#a78bfa"),
        ("Health", "Pharmacy, doctor, glasses", "mdi:medical-bag", "#fb7185"),
        ("Leisure", "Hobbies, cinema, games, books, trips", "mdi:party-popper", "#22d3ee"),
        ("Other", "Everything that fits nowhere else", "mdi:dots-horizontal-circle", "#94a3b8"),
    ],
}
