"""State-specific demo data for all US states."""
from __future__ import annotations

from typing import Dict, List, Tuple

# State abbreviations to approximate coordinates (state capital or major city)
STATE_COORDINATES: Dict[str, Tuple[float, float]] = {
    "AL": (32.3617, -86.2792),  # Montgomery
    "AK": (58.3019, -134.4197),  # Juneau
    "AZ": (33.7298, -111.4312),  # Phoenix
    "AR": (34.7465, -92.2896),  # Little Rock
    "CA": (38.5556, -121.4689),  # Sacramento
    "CO": (39.7392, -104.9903),  # Denver
    "CT": (41.7658, -72.6734),  # Hartford
    "DE": (39.1619, -75.5267),  # Dover
    "FL": (30.4518, -84.2807),  # Tallahassee
    "GA": (33.7490, -84.3880),  # Atlanta
    "HI": (21.3089, -157.8262),  # Honolulu
    "ID": (43.6178, -116.1996),  # Boise
    "IL": (39.7833, -89.6500),  # Springfield
    "IN": (39.7684, -86.1581),  # Indianapolis
    "IA": (41.5908, -93.6208),  # Des Moines
    "KS": (39.0473, -95.6752),  # Topeka
    "KY": (38.1868, -84.8753),  # Frankfort
    "LA": (30.4515, -91.1871),  # Baton Rouge
    "ME": (44.3235, -69.7653),  # Augusta
    "MD": (38.9784, -76.4922),  # Annapolis
    "MA": (42.2352, -71.0275),  # Boston
    "MI": (42.7335, -84.5467),  # Lansing
    "MN": (44.9551, -93.1022),  # St. Paul
    "MS": (32.3200, -90.2070),  # Jackson
    "MO": (38.5729, -92.1893),  # Jefferson City
    "MT": (46.5958, -112.0270),  # Helena
    "NE": (40.8081, -96.6997),  # Lincoln
    "NV": (39.1638, -119.7674),  # Carson City
    "NH": (43.2201, -71.5491),  # Concord
    "NJ": (40.2206, -74.7597),  # Trenton
    "NM": (35.6672, -105.9644),  # Santa Fe
    "NY": (42.6526, -73.7562),  # Albany
    "NC": (35.7710, -78.6389),  # Raleigh
    "ND": (46.8208, -100.7826),  # Bismarck
    "OH": (39.9612, -82.9988),  # Columbus
    "OK": (35.4823, -97.5349),  # Oklahoma City
    "OR": (44.9380, -123.0301),  # Salem
    "PA": (40.2698, -76.8756),  # Harrisburg
    "RI": (41.8236, -71.4222),  # Providence
    "SC": (34.0007, -81.0348),  # Columbia
    "SD": (44.3670, -100.3364),  # Pierre
    "TN": (36.1659, -86.7844),  # Nashville
    "TX": (30.2747, -97.7403),  # Austin
    "UT": (40.7774, -111.8882),  # Salt Lake City
    "VT": (44.2664, -72.5759),  # Montpelier
    "VA": (37.5407, -77.4360),  # Richmond
    "WA": (47.0379, -120.9007),  # Olympia
    "WV": (38.3365, -81.6123),  # Charleston
    "WI": (43.0748, -89.3844),  # Madison
    "WY": (41.1403, -104.8197),  # Cheyenne
    "DC": (38.9072, -77.0369),  # Washington DC
}

# State-specific hazard profiles (earthquake risk, wildfire risk, typical magnitudes)
STATE_HAZARDS: Dict[str, Dict[str, float]] = {
    "CA": {"eq_base": 4.2, "wf_base": 3.8, "eq_freq": 0.8, "wf_freq": 0.9},
    "AK": {"eq_base": 5.1, "wf_base": 2.1, "eq_freq": 0.9, "wf_freq": 0.3},
    "HI": {"eq_base": 4.5, "wf_base": 2.5, "eq_freq": 0.7, "wf_freq": 0.4},
    "NV": {"eq_base": 3.8, "wf_base": 3.2, "eq_freq": 0.6, "wf_freq": 0.7},
    "UT": {"eq_base": 3.5, "wf_base": 2.8, "eq_freq": 0.5, "wf_freq": 0.6},
    "OR": {"eq_base": 3.9, "wf_base": 4.1, "eq_freq": 0.6, "wf_freq": 0.8},
    "WA": {"eq_base": 4.0, "wf_base": 3.5, "eq_freq": 0.6, "wf_freq": 0.7},
    "ID": {"eq_base": 3.2, "wf_base": 3.0, "eq_freq": 0.4, "wf_freq": 0.6},
    "MT": {"eq_base": 3.4, "wf_base": 3.3, "eq_freq": 0.4, "wf_freq": 0.7},
    "WY": {"eq_base": 3.1, "wf_base": 2.9, "eq_freq": 0.3, "wf_freq": 0.5},
    "CO": {"eq_base": 3.3, "wf_base": 3.6, "eq_freq": 0.4, "wf_freq": 0.8},
    "NM": {"eq_base": 3.6, "wf_base": 3.4, "eq_freq": 0.5, "wf_freq": 0.7},
    "AZ": {"eq_base": 3.4, "wf_base": 3.7, "eq_freq": 0.4, "wf_freq": 0.8},
    "TX": {"eq_base": 3.2, "wf_base": 3.5, "eq_freq": 0.3, "wf_freq": 0.7},
    "OK": {"eq_base": 3.5, "wf_base": 2.8, "eq_freq": 0.4, "wf_freq": 0.5},
    "AR": {"eq_base": 3.3, "wf_base": 2.5, "eq_freq": 0.3, "wf_freq": 0.4},
    "MO": {"eq_base": 3.6, "wf_base": 2.2, "eq_freq": 0.4, "wf_freq": 0.3},
    "TN": {"eq_base": 3.4, "wf_base": 2.3, "eq_freq": 0.3, "wf_freq": 0.4},
    "KY": {"eq_base": 3.2, "wf_base": 2.1, "eq_freq": 0.3, "wf_freq": 0.3},
    "SC": {"eq_base": 2.8, "wf_base": 2.4, "eq_freq": 0.2, "wf_freq": 0.4},
    "NC": {"eq_base": 2.9, "wf_base": 2.6, "eq_freq": 0.2, "wf_freq": 0.5},
    "VA": {"eq_base": 3.0, "wf_base": 2.2, "eq_freq": 0.2, "wf_freq": 0.3},
    "WV": {"eq_base": 2.7, "wf_base": 2.0, "eq_freq": 0.2, "wf_freq": 0.2},
    "PA": {"eq_base": 2.8, "wf_base": 2.1, "eq_freq": 0.2, "wf_freq": 0.3},
    "NY": {"eq_base": 2.9, "wf_base": 2.0, "eq_freq": 0.2, "wf_freq": 0.2},
    "VT": {"eq_base": 2.6, "wf_base": 1.8, "eq_freq": 0.1, "wf_freq": 0.2},
    "NH": {"eq_base": 2.5, "wf_base": 1.9, "eq_freq": 0.1, "wf_freq": 0.2},
    "ME": {"eq_base": 2.4, "wf_base": 1.7, "eq_freq": 0.1, "wf_freq": 0.2},
    "MA": {"eq_base": 2.7, "wf_base": 1.9, "eq_freq": 0.2, "wf_freq": 0.2},
    "CT": {"eq_base": 2.6, "wf_base": 1.8, "eq_freq": 0.2, "wf_freq": 0.2},
    "RI": {"eq_base": 2.5, "wf_base": 1.7, "eq_freq": 0.1, "wf_freq": 0.1},
    "NJ": {"eq_base": 2.7, "wf_base": 1.9, "eq_freq": 0.2, "wf_freq": 0.2},
    "DE": {"eq_base": 2.5, "wf_base": 1.8, "eq_freq": 0.1, "wf_freq": 0.2},
    "MD": {"eq_base": 2.6, "wf_base": 1.9, "eq_freq": 0.2, "wf_freq": 0.2},
    "DC": {"eq_base": 2.6, "wf_base": 1.8, "eq_freq": 0.2, "wf_freq": 0.2},
    "FL": {"eq_base": 2.2, "wf_base": 2.8, "eq_freq": 0.1, "wf_freq": 0.6},
    "GA": {"eq_base": 2.8, "wf_base": 2.5, "eq_freq": 0.2, "wf_freq": 0.5},
    "AL": {"eq_base": 2.9, "wf_base": 2.3, "eq_freq": 0.2, "wf_freq": 0.4},
    "MS": {"eq_base": 2.7, "wf_base": 2.4, "eq_freq": 0.2, "wf_freq": 0.4},
    "LA": {"eq_base": 2.5, "wf_base": 2.6, "eq_freq": 0.1, "wf_freq": 0.5},
    "IL": {"eq_base": 3.1, "wf_base": 2.0, "eq_freq": 0.3, "wf_freq": 0.2},
    "IN": {"eq_base": 2.9, "wf_base": 2.1, "eq_freq": 0.2, "wf_freq": 0.3},
    "OH": {"eq_base": 2.8, "wf_base": 2.0, "eq_freq": 0.2, "wf_freq": 0.2},
    "MI": {"eq_base": 2.7, "wf_base": 1.9, "eq_freq": 0.2, "wf_freq": 0.2},
    "WI": {"eq_base": 2.6, "wf_base": 2.0, "eq_freq": 0.2, "wf_freq": 0.3},
    "MN": {"eq_base": 2.5, "wf_base": 2.1, "eq_freq": 0.2, "wf_freq": 0.3},
    "IA": {"eq_base": 2.8, "wf_base": 2.0, "eq_freq": 0.2, "wf_freq": 0.2},
    "NE": {"eq_base": 2.9, "wf_base": 2.4, "eq_freq": 0.2, "wf_freq": 0.4},
    "KS": {"eq_base": 3.0, "wf_base": 2.6, "eq_freq": 0.3, "wf_freq": 0.5},
    "ND": {"eq_base": 2.4, "wf_base": 2.2, "eq_freq": 0.2, "wf_freq": 0.3},
    "SD": {"eq_base": 2.5, "wf_base": 2.3, "eq_freq": 0.2, "wf_freq": 0.4},
}


def detect_state_from_address(address: str) -> str | None:
    """Extract state abbreviation from address string."""
    if not address:
        return None
    address_upper = address.upper().strip()
    # Look for two-letter state code at the end
    parts = address_upper.split(",")
    if len(parts) >= 2:
        state_candidate = parts[-1].strip()
        if len(state_candidate) == 2 and state_candidate in STATE_COORDINATES:
            return state_candidate
    # Also check for full state names (simplified)
    state_names = {
        "CALIFORNIA": "CA", "TEXAS": "TX", "FLORIDA": "FL", "NEW YORK": "NY",
        "PENNSYLVANIA": "PA", "ILLINOIS": "IL", "OHIO": "OH", "GEORGIA": "GA",
        "NORTH CAROLINA": "NC", "MICHIGAN": "MI", "NEW JERSEY": "NJ", "VIRGINIA": "VA",
        "WASHINGTON": "WA", "ARIZONA": "AZ", "MASSACHUSETTS": "MA", "TENNESSEE": "TN",
        "INDIANA": "IN", "MISSOURI": "MO", "MARYLAND": "MD", "WISCONSIN": "WI",
        "COLORADO": "CO", "MINNESOTA": "MN", "SOUTH CAROLINA": "SC", "ALABAMA": "AL",
        "LOUISIANA": "LA", "KENTUCKY": "KY", "OREGON": "OR", "OKLAHOMA": "OK",
        "CONNECTICUT": "CT", "UTAH": "UT", "IOWA": "IA", "NEVADA": "NV",
        "ARKANSAS": "AR", "MISSISSIPPI": "MS", "KANSAS": "KS", "NEW MEXICO": "NM",
        "NEBRASKA": "NE", "WEST VIRGINIA": "WV", "IDAHO": "ID", "HAWAII": "HI",
        "NEW HAMPSHIRE": "NH", "MAINE": "ME", "MONTANA": "MT", "RHODE ISLAND": "RI",
        "DELAWARE": "DE", "SOUTH DAKOTA": "SD", "NORTH DAKOTA": "ND", "ALASKA": "AK",
        "VERMONT": "VT", "WYOMING": "WY", "DISTRICT OF COLUMBIA": "DC",
    }
    for name, abbr in state_names.items():
        if name in address_upper:
            return abbr
    return None


def get_state_coordinates(state_abbr: str) -> Tuple[float, float] | None:
    """Get approximate coordinates for a state."""
    return STATE_COORDINATES.get(state_abbr.upper())


def get_state_hazards(state_abbr: str) -> Dict[str, float]:
    """Get hazard profile for a state."""
    return STATE_HAZARDS.get(state_abbr.upper(), {
        "eq_base": 2.8,
        "wf_base": 2.2,
        "eq_freq": 0.2,
        "wf_freq": 0.3,
    })


# Real earthquake locations near each state capital (4 per state)
STATE_EARTHQUAKE_LOCATIONS: Dict[str, List[Tuple[str, float, float]]] = {
    "AL": [("Birmingham", 33.5207, -86.8025), ("Montgomery", 32.3617, -86.2792), ("Tuscaloosa", 33.2098, -87.5692), ("Auburn", 32.6099, -85.4808)],
    "AK": [("Anchorage", 61.2181, -149.9003), ("Fairbanks", 64.8378, -147.7164), ("Valdez", 61.1308, -146.3483), ("Seward", 60.1042, -149.4422)],
    "AZ": [("Phoenix", 33.4484, -112.0740), ("Tucson", 32.2226, -110.9747), ("Flagstaff", 35.1983, -111.6513), ("Yuma", 32.6927, -114.6277)],
    "AR": [("Little Rock", 34.7465, -92.2896), ("Fayetteville", 36.0626, -94.1574), ("Fort Smith", 35.3859, -94.3986), ("Hot Springs", 34.5037, -93.0550)],
    "CA": [("Sacramento", 38.5816, -121.4944), ("San Francisco", 37.7749, -122.4194), ("Los Angeles", 34.0522, -118.2437), ("San Diego", 32.7157, -117.1611)],
    "CO": [("Denver", 39.7392, -104.9903), ("Colorado Springs", 38.8339, -104.8214), ("Boulder", 40.0150, -105.2705), ("Pueblo", 38.2544, -104.6091)],
    "CT": [("Hartford", 41.7658, -72.6734), ("New Haven", 41.3083, -72.9279), ("Bridgeport", 41.1865, -73.1952), ("Stamford", 41.0534, -73.5387)],
    "DE": [("Dover", 39.1619, -75.5267), ("Wilmington", 39.7391, -75.5398), ("Newark", 39.6837, -75.7497), ("Middletown", 39.4496, -75.7163)],
    "FL": [("Tallahassee", 30.4518, -84.2807), ("Jacksonville", 30.3322, -81.6557), ("Tampa", 27.9506, -82.4572), ("Miami", 25.7617, -80.1918)],
    "GA": [("Atlanta", 33.7490, -84.3880), ("Savannah", 32.0809, -81.0912), ("Augusta", 33.4735, -82.0105), ("Columbus", 32.4610, -84.9877)],
    "HI": [("Honolulu", 21.3099, -157.8581), ("Hilo", 19.7297, -155.0900), ("Kailua-Kona", 19.6400, -155.9969), ("Kahului", 20.8895, -156.4743)],
    "ID": [("Boise", 43.6150, -116.2023), ("Idaho Falls", 43.4917, -112.0339), ("Pocatello", 42.8713, -112.4455), ("Twin Falls", 42.5629, -114.4607)],
    "IL": [("Springfield", 39.7817, -89.6501), ("Chicago", 41.8781, -87.6298), ("Peoria", 40.6936, -89.5890), ("Rockford", 42.2711, -89.0940)],
    "IN": [("Indianapolis", 39.7684, -86.1581), ("Fort Wayne", 41.0793, -85.1394), ("Evansville", 37.9748, -87.5558), ("South Bend", 41.6764, -86.2520)],
    "IA": [("Des Moines", 41.5868, -93.6250), ("Cedar Rapids", 41.9778, -91.6656), ("Davenport", 41.5236, -90.5776), ("Sioux City", 42.4999, -96.4003)],
    "KS": [("Topeka", 39.0473, -95.6752), ("Wichita", 37.6872, -97.3301), ("Kansas City", 39.1142, -94.6275), ("Overland Park", 38.9822, -94.6708)],
    "KY": [("Frankfort", 38.2009, -84.8733), ("Louisville", 38.2527, -85.7585), ("Lexington", 38.0406, -84.5037), ("Bowling Green", 36.9685, -86.4808)],
    "LA": [("Baton Rouge", 30.4515, -91.1871), ("New Orleans", 29.9511, -90.0715), ("Shreveport", 32.5252, -93.7502), ("Lafayette", 30.2241, -92.0198)],
    "ME": [("Augusta", 44.3235, -69.7653), ("Portland", 43.6591, -70.2568), ("Bangor", 44.8016, -68.7712), ("Lewiston", 44.1004, -70.2148)],
    "MD": [("Annapolis", 38.9784, -76.4922), ("Baltimore", 39.2904, -76.6122), ("Frederick", 39.4143, -77.4105), ("Rockville", 39.0840, -77.1528)],
    "MA": [("Boston", 42.3601, -71.0589), ("Worcester", 42.2626, -71.8023), ("Springfield", 42.1015, -72.5898), ("Cambridge", 42.3736, -71.1097)],
    "MI": [("Lansing", 42.7325, -84.5555), ("Detroit", 42.3314, -83.0458), ("Grand Rapids", 42.9634, -85.6681), ("Ann Arbor", 42.2808, -83.7430)],
    "MN": [("St. Paul", 44.9537, -93.0900), ("Minneapolis", 44.9778, -93.2650), ("Duluth", 46.7867, -92.1005), ("Rochester", 44.0225, -92.4699)],
    "MS": [("Jackson", 32.2988, -90.1848), ("Gulfport", 30.3674, -89.0928), ("Hattiesburg", 31.3271, -89.2903), ("Biloxi", 30.3960, -88.8853)],
    "MO": [("Jefferson City", 38.5767, -92.1735), ("Kansas City", 39.0997, -94.5786), ("St. Louis", 38.6270, -90.1994), ("Springfield", 37.2089, -93.2923)],
    "MT": [("Helena", 46.5891, -112.0391), ("Billings", 45.7833, -108.5007), ("Missoula", 46.8721, -113.9940), ("Great Falls", 47.4944, -111.2835)],
    "NE": [("Lincoln", 40.8136, -96.7026), ("Omaha", 41.2565, -95.9345), ("Grand Island", 40.9264, -98.3420), ("Kearney", 40.6995, -99.0815)],
    "NV": [("Carson City", 39.1638, -119.7674), ("Las Vegas", 36.1699, -115.1398), ("Reno", 39.5296, -119.8138), ("Henderson", 36.0395, -114.9817)],
    "NH": [("Concord", 43.2081, -71.5376), ("Manchester", 42.9956, -71.4548), ("Nashua", 42.7654, -71.4676), ("Portsmouth", 43.0718, -70.7626)],
    "NJ": [("Trenton", 40.2206, -74.7597), ("Newark", 40.7357, -74.1724), ("Jersey City", 40.7178, -74.0431), ("Paterson", 40.9168, -74.1718)],
    "NM": [("Santa Fe", 35.6870, -105.9378), ("Albuquerque", 35.0844, -106.6504), ("Las Cruces", 32.3199, -106.7637), ("Roswell", 33.3943, -104.5230)],
    "NY": [("Albany", 42.6526, -73.7562), ("New York", 40.7128, -74.0060), ("Buffalo", 42.8864, -78.8784), ("Rochester", 43.1566, -77.6088)],
    "NC": [("Raleigh", 35.7796, -78.6382), ("Charlotte", 35.2271, -80.8431), ("Greensboro", 36.0726, -79.7920), ("Durham", 35.9940, -78.8986)],
    "ND": [("Bismarck", 46.8083, -100.7837), ("Fargo", 46.8772, -96.7898), ("Grand Forks", 47.9253, -97.0329), ("Minot", 48.2325, -101.2963)],
    "OH": [("Columbus", 39.9612, -82.9988), ("Cleveland", 41.4993, -81.6944), ("Cincinnati", 39.1031, -84.5120), ("Toledo", 41.6528, -83.5379)],
    "OK": [("Oklahoma City", 35.4676, -97.5164), ("Tulsa", 36.1540, -95.9928), ("Norman", 35.2226, -97.4395), ("Lawton", 34.6036, -98.3959)],
    "OR": [("Salem", 44.9429, -123.0351), ("Portland", 45.5152, -122.6784), ("Eugene", 44.0521, -123.0868), ("Bend", 44.0582, -121.3153)],
    "PA": [("Harrisburg", 40.2737, -76.8844), ("Philadelphia", 39.9526, -75.1652), ("Pittsburgh", 40.4406, -79.9959), ("Allentown", 40.6084, -75.4902)],
    "RI": [("Providence", 41.8240, -71.4128), ("Warwick", 41.7001, -71.4162), ("Cranston", 41.7798, -71.4373), ("Pawtucket", 41.8787, -71.3826)],
    "SC": [("Columbia", 34.0007, -81.0348), ("Charleston", 32.7765, -79.9311), ("Greenville", 34.8526, -82.3940), ("Spartanburg", 34.9496, -81.9320)],
    "SD": [("Pierre", 44.3668, -100.3538), ("Sioux Falls", 43.5446, -96.7311), ("Rapid City", 43.0750, -103.2020), ("Aberdeen", 45.4647, -98.4865)],
    "TN": [("Nashville", 36.1627, -86.7816), ("Memphis", 35.1495, -90.0490), ("Knoxville", 35.9606, -83.9207), ("Chattanooga", 35.0456, -85.3097)],
    "TX": [("Austin", 30.2672, -97.7431), ("Dallas", 32.7767, -96.7970), ("Houston", 29.7604, -95.3698), ("San Antonio", 29.4241, -98.4936)],
    "UT": [("Salt Lake City", 40.7608, -111.8910), ("Provo", 40.2338, -111.6585), ("Ogden", 41.2230, -111.9738), ("St. George", 37.0965, -113.5684)],
    "VT": [("Montpelier", 44.2601, -72.5754), ("Burlington", 44.4759, -73.2121), ("Rutland", 43.6106, -72.9726), ("Barre", 44.1970, -72.5021)],
    "VA": [("Richmond", 37.5407, -77.4360), ("Virginia Beach", 36.8529, -75.9780), ("Norfolk", 36.8468, -76.2852), ("Arlington", 38.8816, -77.0910)],
    "WA": [("Olympia", 47.0379, -122.9007), ("Seattle", 47.6062, -122.3321), ("Spokane", 47.6588, -117.4260), ("Tacoma", 47.2529, -122.4443)],
    "WV": [("Charleston", 38.3498, -81.6326), ("Huntington", 38.4192, -82.4452), ("Morgantown", 39.6295, -79.9559), ("Wheeling", 40.0640, -80.7209)],
    "WI": [("Madison", 43.0731, -89.4012), ("Milwaukee", 43.0389, -87.9065), ("Green Bay", 44.5192, -88.0198), ("Kenosha", 42.5847, -87.8212)],
    "WY": [("Cheyenne", 41.1400, -104.8197), ("Casper", 42.8666, -106.3131), ("Laramie", 41.3114, -105.5911), ("Gillette", 44.2911, -105.5022)],
    "DC": [("Washington", 38.9072, -77.0369), ("Georgetown", 38.9096, -77.0654), ("Capitol Hill", 38.8899, -77.0091), ("Dupont Circle", 38.9096, -77.0434)],
}


def get_state_earthquake_locations(state_abbr: str) -> List[Tuple[str, float, float]]:
    """Get realistic earthquake locations near state capital."""
    return STATE_EARTHQUAKE_LOCATIONS.get(state_abbr.upper(), [
        ("Regional Area", STATE_COORDINATES.get(state_abbr.upper(), (0, 0))[0], STATE_COORDINATES.get(state_abbr.upper(), (0, 0))[1])
    ])

