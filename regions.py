
REGIONS = {
    "Andhra Pradesh": [
        "Vijayawada",
        "Guntur",
        "Krishna",
        "East Godavari",
        "West Godavari",
        "Tirupati"
    ],

    "Telangana": [
        "Hyderabad",
        "Warangal",
        "Karimnagar",
        "Nizamabad",
        "Khammam"
    ],

    "Tamil Nadu": [
        "Chennai",
        "Madurai",
        "Thanjavur",
        "Coimbatore",
        "Tiruchirappalli"
    ],

    "Kerala": [
        "Kochi",
        "Palakkad",
        "Thrissur",
        "Wayanad"
    ],

    "Karnataka": [
        "Bengaluru",
        "Mysuru",
        "Mandya",
        "Belagavi",
        "Hubballi"
    ]
}

CATEGORIES = [
    "cultural",
    "business",
    "harvesting"
]


def get_regions():
    """Return all five states and their regions."""
    return REGIONS


def get_categories():
    """Return all sentiment categories."""
    return CATEGORIES
