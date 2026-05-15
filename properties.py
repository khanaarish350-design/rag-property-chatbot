"""Sample Dubai luxury property database."""

PROPERTIES = [
    {
        "id": "P001",
        "name": "Bugatti Residences",
        "location": "Business Bay",
        "price_aed": 19000000,
        "price_label": "19M AED",
        "bedrooms": "2-4 BHK",
        "type": "Apartment",
        "developer": "Binghatti",
        "completion": "Q4 2026",
        "amenities": ["Private pool", "Sky lobby", "Bugatti-branded interiors", "Concierge"],
        "description": (
            "Ultra-luxury hyper-tower in Business Bay co-designed with Bugatti. "
            "Features Riviera-inspired apartments, sky pool, car-lift to penthouse "
            "and bespoke Bugatti interiors. Rare collector-grade real estate."
        ),
    },
    {
        "id": "P002",
        "name": "Marina Vista",
        "location": "Dubai Marina",
        "price_aed": 1850000,
        "price_label": "1.85M AED",
        "bedrooms": "1-2 BHK",
        "type": "Apartment",
        "developer": "Emaar",
        "completion": "Ready",
        "amenities": ["Beach access", "Infinity pool", "Gym", "Kids play area"],
        "description": (
            "Beachfront apartment in Dubai Marina with full sea and Bluewaters views. "
            "Walking distance to JBR, metro and tram. Strong rental yields (~7%)."
        ),
    },
    {
        "id": "P003",
        "name": "Palm Beach Towers",
        "location": "Palm Jumeirah",
        "price_aed": 7500000,
        "price_label": "7.5M AED",
        "bedrooms": "2-4 BHK",
        "type": "Apartment",
        "developer": "Nakheel",
        "completion": "Q2 2026",
        "amenities": ["Private beach", "5-star spa", "Sky deck", "Marina"],
        "description": (
            "Iconic trio of towers at the trunk of Palm Jumeirah with panoramic sea, "
            "Atlantis and Dubai skyline views. Direct beach access and resort-style amenities."
        ),
    },
    {
        "id": "P004",
        "name": "Dubai Hills Estate Villas",
        "location": "Dubai Hills",
        "price_aed": 9200000,
        "price_label": "9.2M AED",
        "bedrooms": "4-6 BHK",
        "type": "Villa",
        "developer": "Emaar",
        "completion": "Ready",
        "amenities": ["Golf course", "Park", "School", "Mall"],
        "description": (
            "Family villa community around an 18-hole championship golf course. Quiet, "
            "green and one of Dubai's most reputed master-planned communities."
        ),
    },
    {
        "id": "P005",
        "name": "Burj Binghatti Jacob & Co Residences",
        "location": "Business Bay",
        "price_aed": 25000000,
        "price_label": "25M AED",
        "bedrooms": "2-5 BHK",
        "type": "Apartment",
        "developer": "Binghatti",
        "completion": "Q1 2027",
        "amenities": ["Private pool", "Concierge", "Cigar lounge", "Helipad"],
        "description": (
            "World's tallest residential tower co-designed with Jacob & Co. Watch-inspired "
            "interiors, ultra-premium services and unmatched skyline trophy address."
        ),
    },
    {
        "id": "P006",
        "name": "Creek Harbour Apartments",
        "location": "Dubai Creek Harbour",
        "price_aed": 2400000,
        "price_label": "2.4M AED",
        "bedrooms": "1-3 BHK",
        "type": "Apartment",
        "developer": "Emaar",
        "completion": "Q3 2026",
        "amenities": ["Marina", "Promenade", "Pool", "Retail"],
        "description": (
            "Waterfront living facing Burj Khalifa and the new Dubai Creek Tower. "
            "Family-friendly master plan with retail, dining and yacht marina."
        ),
    },
    {
        "id": "P007",
        "name": "Damac Lagoons",
        "location": "Dubailand",
        "price_aed": 2900000,
        "price_label": "2.9M AED",
        "bedrooms": "3-5 BHK",
        "type": "Townhouse",
        "developer": "Damac",
        "completion": "Q2 2026",
        "amenities": ["Crystal lagoons", "Sandy beaches", "Water sports"],
        "description": (
            "Mediterranean-themed townhouses with man-made crystal lagoons and white-sand "
            "beaches. Great value for families wanting a holiday-style lifestyle."
        ),
    },
    {
        "id": "P008",
        "name": "Sobha Hartland Greens",
        "location": "MBR City",
        "price_aed": 3200000,
        "price_label": "3.2M AED",
        "bedrooms": "1-3 BHK",
        "type": "Apartment",
        "developer": "Sobha",
        "completion": "Ready",
        "amenities": ["Forest park", "Schools", "Pool", "Gym"],
        "description": (
            "Premium apartments in 8M sqft Sobha Hartland community with international "
            "schools, lush greenery and easy access to Downtown."
        ),
    },
    {
        "id": "P009",
        "name": "Address Residences Downtown",
        "location": "Downtown Dubai",
        "price_aed": 5800000,
        "price_label": "5.8M AED",
        "bedrooms": "1-3 BHK",
        "type": "Apartment",
        "developer": "Emaar",
        "completion": "Ready",
        "amenities": ["Burj Khalifa view", "5-star hotel services", "Pool", "Spa"],
        "description": (
            "Branded residence with Address Hotels & Resorts services right by Burj Khalifa "
            "and Dubai Mall. Gold-standard for Downtown trophy assets."
        ),
    },
    {
        "id": "P010",
        "name": "Arabian Ranches III",
        "location": "Arabian Ranches",
        "price_aed": 4500000,
        "price_label": "4.5M AED",
        "bedrooms": "3-5 BHK",
        "type": "Villa",
        "developer": "Emaar",
        "completion": "Q1 2026",
        "amenities": ["Cricket pitch", "Lazy river", "School", "Clubhouse"],
        "description": (
            "Suburban villa community 25 min from Downtown with the famous central park, "
            "lazy river and family-first amenities."
        ),
    },
    {
        "id": "P011",
        "name": "JVC Sky Tower",
        "location": "JVC",
        "price_aed": 950000,
        "price_label": "950K AED",
        "bedrooms": "Studio-2 BHK",
        "type": "Apartment",
        "developer": "Tiger Group",
        "completion": "Ready",
        "amenities": ["Pool", "Gym", "Retail"],
        "description": (
            "Affordable entry-point investor apartments in JVC with strong rental yields "
            "(~8.5%) and quick metro access via Al Khail Road."
        ),
    },
    {
        "id": "P012",
        "name": "One Za'abeel The Residences",
        "location": "Za'abeel",
        "price_aed": 11500000,
        "price_label": "11.5M AED",
        "bedrooms": "1-4 BHK",
        "type": "Apartment",
        "developer": "Ithra Dubai",
        "completion": "Ready",
        "amenities": ["The Link sky bridge", "Michelin-star dining", "Spa", "Pool"],
        "description": (
            "Twin towers connected by The Link, the world's longest cantilevered building. "
            "Includes Michelin-star restaurants and a One&Only luxury hotel."
        ),
    },
    {
        "id": "P013",
        "name": "Tilal Al Ghaf Lanai Islands",
        "location": "Tilal Al Ghaf",
        "price_aed": 21000000,
        "price_label": "21M AED",
        "bedrooms": "5-7 BHK",
        "type": "Villa",
        "developer": "Majid Al Futtaim",
        "completion": "Q4 2026",
        "amenities": ["Private beach", "Lagoon", "Boardwalk", "Schools"],
        "description": (
            "Ultra-luxury beachfront villas around Lanai lagoon. Limited inventory, "
            "fast-appreciating asset class popular with end-users."
        ),
    },
    {
        "id": "P014",
        "name": "Six Senses Residences The Palm",
        "location": "Palm Jumeirah",
        "price_aed": 35000000,
        "price_label": "35M AED",
        "bedrooms": "3-5 BHK",
        "type": "Penthouse",
        "developer": "Select Group",
        "completion": "Q3 2027",
        "amenities": ["Wellness club", "Private beach", "Longevity clinic", "Spa"],
        "description": (
            "Wellness-led ultra-luxury penthouses with Six Senses-branded longevity and "
            "spa programs. Tip of the Palm with 360-degree sea views."
        ),
    },
    {
        "id": "P015",
        "name": "Mira Townhouses",
        "location": "Reem",
        "price_aed": 2200000,
        "price_label": "2.2M AED",
        "bedrooms": "3-4 BHK",
        "type": "Townhouse",
        "developer": "Emaar",
        "completion": "Ready",
        "amenities": ["Park", "Pool", "Cycling track", "School"],
        "description": (
            "Affordable Emaar townhouses in Reem with strong family community feel. "
            "Excellent rental demand from young families."
        ),
    },
]

AGENT = {
    "name": "Aarish Khan",
    "phone": "+971-50-XXX-XXXX",
    "email": "aarish@example.com",
    "whatsapp": "https://wa.me/9715XXXXXXXX",
}


def format_property_doc(p: dict) -> str:
    """Compact text representation used for embedding."""
    return (
        f"{p['name']} | {p['type']} in {p['location']} | {p['bedrooms']} | "
        f"Price: {p['price_label']} | Developer: {p['developer']} | "
        f"Completion: {p['completion']} | Amenities: {', '.join(p['amenities'])}. "
        f"{p['description']}"
    )
