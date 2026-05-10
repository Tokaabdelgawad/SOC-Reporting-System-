import logging
from utils.geoip import GeoIPResolver
import json
import os

logger = logging.getLogger("Enricher")

class Enricher:
    def __init__(self):
        self.geoip = GeoIPResolver()
        with open(os.path.join(os.path.dirname(__file__), "mitre_mapping.json")) as f:
            self.mitre_map = json.load(f)

    def enrich(self, alerts):
        enriched = []
        for a in alerts:
            geo = self.geoip.resolve(a["src_ip"])
            mitre = self.mitre_map.get(a["rule"], "Unknown")
            severity_score = min(100, int(a["severity"]) * 10)
            a.update({
                "geo_country": geo.get("country"),
                "geo_city": geo.get("city"),
                "mitre_attack": mitre,
                "severity_score": severity_score
            })
            enriched.append(a)
        logger.info(f"Enriched {len(enriched)} alerts")
        return enriched
