from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.models import admin, app_info, category, product, user


def get_or_create_admin(db: Session, admin_id: str, password: str, full_name: str) -> None:
    existing = db.get(admin.Admin, admin_id)
    if existing is None:
        db.add(admin.Admin(admin_id=admin_id, password=password, full_name=full_name))


def get_or_create_user(db: Session, user_name: str, user_age: int, user_phone: str, user_pass: str) -> None:
    existing = (
        db.query(user.User)
        .filter(user.User.user_name == user_name)
        .first()
    )
    if existing is None:
        db.add(
            user.User(
                user_name=user_name,
                user_age=user_age,
                user_phone=user_phone,
                user_pass=user_pass,
            )
        )


def get_or_create_category(db: Session, name: str, desc: str) -> category.Category:
    existing = (
        db.query(category.Category)
        .filter(category.Category.category_name == name)
        .first()
    )
    if existing:
        return existing
    new_category = category.Category(category_name=name, category_desc=desc)
    db.add(new_category)
    db.flush()
    return new_category


def create_product_if_missing(
    db: Session,
    name: str,
    cat: category.Category,
    price: float,
    qty: int,
    *,
    description: str | None = None,
    banner_url: str | None = None,
    platform: str | None = None,
    token_price: int | None = None,
    featured: bool = False,
) -> None:
    existing = (
        db.query(product.Product)
        .filter(
            product.Product.prod_name == name,
            product.Product.prod_cat_id == cat.cat_id,
        )
        .first()
    )
    if existing:
        return
    db.add(
        product.Product(
            prod_name=name,
            prod_cat_id=cat.cat_id,
            prod_price=price,
            prod_qty=qty,
            description=description,
            banner_url=banner_url,
            platform=platform,
            token_price=token_price,
            is_featured=featured,
            is_active=True,
        )
    )


def seed_data():
    db: Session = SessionLocal()

    try:
        get_or_create_admin(db, "admin", "admin123", "System Administrator")
        get_or_create_admin(db, "manager", "manager123", "Marketplace Manager")
        get_or_create_user(db, "testuser", 25, "1234567890", "user123")
        get_or_create_user(db, "gamer", 21, "03001234567", "gamer123")

        category_definitions = [
            ("Action", "High-energy action titles"),
            ("Sports", "Competitive sports and racing"),
            ("Strategy", "Strategic and tactical games"),
            ("RPG", "Role-playing adventures and expansive narratives"),
            ("Indie", "Creative independent experiences"),
            ("Simulation", "Builders, management, and life sims"),
            ("Adventure", "Exploration-driven journeys"),
            ("Shooter", "FPS and tactical shooters"),
            ("Digital Currency", "Top-ups and virtual currency bundles"),
        ]

        category_map = {
            name: get_or_create_category(db, name, desc)
            for name, desc in category_definitions
        }

        def banner_for(title: str) -> str:
            slug = "".join(ch.lower() for ch in title if ch.isalnum())
            return f"https://picsum.photos/seed/{slug or 'game'}/640/360"

        product_specs = [
            {
                "name": "CyberStrike 2077",
                "category": "Action",
                "price": 59.99,
                "qty": 25,
                "description": "Neon-drenched open-world shooter with branching cyberpunk story arcs.",
                "platform": "PC",
                "token_price": 6000,
                "featured": True,
            },
            {
                "name": "Neon Runner: Overdrive",
                "category": "Action",
                "price": 44.99,
                "qty": 20,
                "description": "Hyper-speed parkour combat across gravity-defying megacities.",
                "platform": "PC",
            },
            {
                "name": "Titanfall Reborn",
                "category": "Action",
                "price": 54.99,
                "qty": 22,
                "description": "Pilot agile mechs in cinematic arena battles and campaign set pieces.",
                "platform": "Xbox",
                "featured": True,
            },
            {
                "name": "Quantum Breakers",
                "category": "Action",
                "price": 49.99,
                "qty": 18,
                "description": "Manipulate time fractures to solve puzzles and outsmart enemies.",
                "platform": "PlayStation",
            },
            {
                "name": "Rogue Horizon",
                "category": "Action",
                "price": 34.99,
                "qty": 28,
                "description": "Procedural space raids with dynamic ship boarding combat.",
                "platform": "PC",
            },
            {
                "name": "Gravity Gauntlet",
                "category": "Action",
                "price": 29.99,
                "qty": 35,
                "description": "Arcade-action gauntlet with shifting gravity wells and boss arenas.",
                "platform": "Nintendo Switch",
            },
            {
                "name": "Mech Arena: Dominion",
                "category": "Action",
                "price": 42.99,
                "qty": 24,
                "description": "Team-based mech arenas with deep chassis customization trees.",
                "platform": "PC",
            },
            {
                "name": "Ultimate Street Racer",
                "category": "Sports",
                "price": 39.99,
                "qty": 30,
                "description": "Drift-heavy night racing with crew management and car tuning.",
                "platform": "PlayStation",
                "token_price": 4000,
            },
            {
                "name": "Apex Goal League",
                "category": "Sports",
                "price": 44.99,
                "qty": 26,
                "description": "Fast-paced 5v5 future football with adaptive AI rivals.",
                "platform": "Xbox",
            },
            {
                "name": "Slam Dunk Legends",
                "category": "Sports",
                "price": 34.99,
                "qty": 32,
                "description": "Arcade basketball featuring legendary courts and co-op trick modes.",
                "platform": "PC",
            },
            {
                "name": "Drift Kings Rally",
                "category": "Sports",
                "price": 29.99,
                "qty": 40,
                "description": "Rally racing across procedurally generated weather events.",
                "platform": "PlayStation",
            },
            {
                "name": "Pro Court Tennis 24",
                "category": "Sports",
                "price": 27.99,
                "qty": 38,
                "description": "Tour the globe with physics-accurate swings and player rivalries.",
                "platform": "Nintendo Switch",
            },
            {
                "name": "Solar Skaters Tour",
                "category": "Sports",
                "price": 24.99,
                "qty": 42,
                "description": "Hover-skate challenges across orbital parks and desert colonies.",
                "platform": "PC",
            },
            {
                "name": "Kingdom Tactics",
                "category": "Strategy",
                "price": 49.99,
                "qty": 18,
                "description": "Classic turn-based siege warfare with deep hero progression.",
                "platform": "Xbox",
                "token_price": 5000,
            },
            {
                "name": "Empire Architects",
                "category": "Strategy",
                "price": 44.99,
                "qty": 21,
                "description": "Design sprawling empires with modular city-building combat zones.",
                "platform": "PC",
            },
            {
                "name": "Stellar Command Nexus",
                "category": "Strategy",
                "price": 39.99,
                "qty": 27,
                "description": "4X galactic conquest emphasizing logistics and diplomacy.",
                "platform": "PC",
                "featured": True,
            },
            {
                "name": "Iron Frontier Battalions",
                "category": "Strategy",
                "price": 37.99,
                "qty": 29,
                "description": "Alt-history RTS with dieselpunk units and weather modifiers.",
                "platform": "PC",
            },
            {
                "name": "Warforge Diplomacy",
                "category": "Strategy",
                "price": 32.99,
                "qty": 33,
                "description": "Card-driven campaign blending negotiation with tactical skirmishes.",
                "platform": "PC",
            },
            {
                "name": "Chrono Siege",
                "category": "Strategy",
                "price": 36.5,
                "qty": 25,
                "description": "Defend timelines against paradox armies in dynamic tower battles.",
                "platform": "PC",
            },
            {
                "name": "Mystic Realms Awakening",
                "category": "RPG",
                "price": 59.99,
                "qty": 20,
                "description": "Story-rich RPG with elemental factions and cooperative raids.",
                "platform": "PC",
                "featured": True,
            },
            {
                "name": "Dragonspire Chronicles",
                "category": "RPG",
                "price": 64.99,
                "qty": 18,
                "description": "High-fantasy questing with living dragon companions and aerial combat.",
                "platform": "PlayStation",
            },
            {
                "name": "Emberfall Saga",
                "category": "RPG",
                "price": 52.99,
                "qty": 24,
                "description": "Branching narrative ARPG with cooperative forge-building.",
                "platform": "PC",
            },
            {
                "name": "Arcadian Storylines",
                "category": "RPG",
                "price": 47.99,
                "qty": 28,
                "description": "Character-driven JRPG homage with hand-painted vistas.",
                "platform": "Nintendo Switch",
            },
            {
                "name": "Legends of Aetheria",
                "category": "RPG",
                "price": 58.5,
                "qty": 22,
                "description": "Open-world adventure with rune crafting and guild diplomacy.",
                "platform": "PC",
            },
            {
                "name": "Shadowbound Odyssey",
                "category": "RPG",
                "price": 51.99,
                "qty": 26,
                "description": "Dark fantasy romp featuring stealth magic and moral choices.",
                "platform": "Xbox",
            },
            {
                "name": "Celestial Vanguard",
                "category": "RPG",
                "price": 55.99,
                "qty": 19,
                "description": "Space opera RPG with squad tactics and romanceable crew.",
                "platform": "PC",
            },
            {
                "name": "Pixel Harbor Dreams",
                "category": "Indie",
                "price": 19.99,
                "qty": 45,
                "description": "Relaxing harbor builder with cozy soundtrack and pixel art.",
                "platform": "PC",
            },
            {
                "name": "Lanternlight Journey",
                "category": "Indie",
                "price": 16.99,
                "qty": 50,
                "description": "Narrative-driven walking sim through a mythical autumn festival.",
                "platform": "PC",
            },
            {
                "name": "Echoes of Home",
                "category": "Indie",
                "price": 14.99,
                "qty": 55,
                "description": "Meditative puzzle game about memories and family keepsakes.",
                "platform": "Nintendo Switch",
            },
            {
                "name": "Midnight Fisheries",
                "category": "Indie",
                "price": 12.99,
                "qty": 60,
                "description": "Noir fishing tale where each catch reveals surreal mysteries.",
                "platform": "PC",
            },
            {
                "name": "StarGarden Bloom",
                "category": "Indie",
                "price": 15.99,
                "qty": 52,
                "description": "Grow cosmic flora in a rhythm-based relaxing adventure.",
                "platform": "PC",
            },
            {
                "name": "Paper Trails Expedition",
                "category": "Indie",
                "price": 13.99,
                "qty": 58,
                "description": "Fold origami worlds to solve tactile paper puzzles.",
                "platform": "PC",
            },
            {
                "name": "Synthwave Postal",
                "category": "Indie",
                "price": 11.99,
                "qty": 62,
                "description": "Deliver mixtapes across retro-future suburbs to unlock tracks.",
                "platform": "Nintendo Switch",
            },
            {
                "name": "Orbital Colony Builder",
                "category": "Simulation",
                "price": 32.99,
                "qty": 34,
                "description": "Construct modular orbital habitats with life-support balancing.",
                "platform": "PC",
            },
            {
                "name": "Skyport Architect",
                "category": "Simulation",
                "price": 29.99,
                "qty": 36,
                "description": "Manage futuristic airports with adaptive passenger AI.",
                "platform": "PC",
            },
            {
                "name": "TerraFarm Evolution",
                "category": "Simulation",
                "price": 27.99,
                "qty": 40,
                "description": "Bioengineered crops and weather control in a chill farm sim.",
                "platform": "PC",
            },
            {
                "name": "Galactic Freight Ops",
                "category": "Simulation",
                "price": 31.99,
                "qty": 38,
                "description": "Coordinate cargo fleets across wormholes with spreadsheet depth.",
                "platform": "PC",
            },
            {
                "name": "Cityworks Skyline",
                "category": "Simulation",
                "price": 28.99,
                "qty": 42,
                "description": "Urban planning sim with modular zoning and citizen stories.",
                "platform": "PC",
            },
            {
                "name": "Deep Sea Habitats",
                "category": "Simulation",
                "price": 33.99,
                "qty": 30,
                "description": "Design underwater colonies while managing pressure and ecology.",
                "platform": "PC",
            },
            {
                "name": "Vintage Workshop Stories",
                "category": "Simulation",
                "price": 24.99,
                "qty": 46,
                "description": "Restore antique gadgets and uncover their original owners.",
                "platform": "Nintendo Switch",
            },
            {
                "name": "Lost Compass Expedition",
                "category": "Adventure",
                "price": 41.99,
                "qty": 28,
                "description": "Co-op treasure hunts across procedurally shifting ruins.",
                "platform": "PC",
            },
            {
                "name": "Whispering Caverns",
                "category": "Adventure",
                "price": 36.99,
                "qty": 32,
                "description": "Narrative cave exploration with reactive sound puzzles.",
                "platform": "PC",
            },
            {
                "name": "Sunken Kingdom Voyage",
                "category": "Adventure",
                "price": 38.99,
                "qty": 30,
                "description": "Underwater ruins adventure with submersible upgrades.",
                "platform": "PlayStation",
            },
            {
                "name": "Aurora Trail Keepers",
                "category": "Adventure",
                "price": 29.99,
                "qty": 37,
                "description": "Guide spirits across polar night landscapes in co-op quests.",
                "platform": "Nintendo Switch",
            },
            {
                "name": "Island of Forgotten Stars",
                "category": "Adventure",
                "price": 34.99,
                "qty": 35,
                "description": "Open-sea exploration with ship upgrades and constellation puzzles.",
                "platform": "PC",
            },
            {
                "name": "Riftwalk Chronicles",
                "category": "Adventure",
                "price": 33.5,
                "qty": 33,
                "description": "Dimension-hopping episodic adventure with cooperative portals.",
                "platform": "PC",
            },
            {
                "name": "Vanguard Zero Protocol",
                "category": "Shooter",
                "price": 49.99,
                "qty": 27,
                "description": "Co-op tactical shooter with adaptive enemy command AI.",
                "platform": "PC",
            },
            {
                "name": "Nightfall Tactical",
                "category": "Shooter",
                "price": 47.99,
                "qty": 28,
                "description": "Stealth shooter with light-and-shadow infiltration mechanics.",
                "platform": "Xbox",
            },
            {
                "name": "Horizon Siege Assault",
                "category": "Shooter",
                "price": 46.99,
                "qty": 29,
                "description": "Large-scale battlefield shooter with dynamic weather fronts.",
                "platform": "PC",
            },
            {
                "name": "Voidfire Recon",
                "category": "Shooter",
                "price": 44.99,
                "qty": 30,
                "description": "Sci-fi extraction shooter with deep loot persistence systems.",
                "platform": "PC",
            },
            {
                "name": "Phantom Squad Echo",
                "category": "Shooter",
                "price": 42.99,
                "qty": 32,
                "description": "Ghost-ops shooter blending asymmetrical PvP and PvE raids.",
                "platform": "PlayStation",
            },
            {
                "name": "Eclipse Outriders",
                "category": "Shooter",
                "price": 41.99,
                "qty": 31,
                "description": "Fast-paced co-op shooter with eclipse-triggered power surges.",
                "platform": "PC",
            },
            {
                "name": "Mobile Legends Tokens (500)",
                "category": "Digital Currency",
                "price": 9.99,
                "qty": 100,
                "description": "Instant top-up voucher for 500 Mobile Legends tokens.",
                "platform": "Android/iOS",
                "banner_url": "https://cdn.cloudflare.steamstatic.com/steam/apps/1604030/header.jpg",
                "token_price": 1000,
                "featured": True,
            },
            {
                "name": "Galaxy Gems Pack (1200)",
                "category": "Digital Currency",
                "price": 19.99,
                "qty": 95,
                "description": "Bulk galaxy gems bundle redeemable across partnered space MMOs.",
                "platform": "Cross-platform",
                "token_price": 2000,
            },
            {
                "name": "Arcade Tokens Premium (2500)",
                "category": "Digital Currency",
                "price": 29.99,
                "qty": 80,
                "description": "Premium arcade tokens usable in supported retro cabinets.",
                "platform": "Arcade",
                "token_price": 2500,
            },
            {
                "name": "Mythic Crystals (800)",
                "category": "Digital Currency",
                "price": 15.99,
                "qty": 110,
                "description": "Crystals for gacha summons in popular mythic hero mobile RPGs.",
                "platform": "Mobile",
                "token_price": 1600,
            },
        ]

        for spec in product_specs:
            category_obj = category_map[spec["category"]]
            banner_url = spec.get("banner_url") or banner_for(spec["name"])
            create_product_if_missing(
                db,
                spec["name"],
                category_obj,
                price=spec["price"],
                qty=spec["qty"],
                description=spec.get("description"),
                banner_url=banner_url,
                platform=spec.get("platform"),
                token_price=spec.get("token_price"),
                featured=spec.get("featured", False),
            )

        if db.query(app_info.AppInfo).count() == 0:
            db.add(
                app_info.AppInfo(
                    product_name="Game Store Management System",
                    version="2.0.0",
                    company="Game Marketplace",
                    copyright="© 2025 Game Marketplace",
                    description="Modern storefront for digital games, tokens, and accessories.",
                )
            )

        db.commit()

        print("✅ Marketplace seed complete!")
        print("\n🔐 Login Credentials:")
        print("Admin:")
        print("  Username: admin")
        print("  Password: admin123")
        print("  Role: admin")
        print("  (Additional admin: manager / manager123)")
        print("\nUser:")
        print("  Username: testuser")
        print("  Password: user123")
        print("  Role: user")
        print("  (Additional user: gamer / gamer123)")

    except Exception as e:
        db.rollback()
        print(f"❌ Error seeding data: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    seed_data()