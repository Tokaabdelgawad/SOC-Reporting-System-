import logging
logger = logging.getLogger("Normalizer")

class Normalizer:
    def normalize(self, alerts):
        normalized = []
        for a in alerts:
            normalized.append({
                "timestamp": a.get("@timestamp"),
                "src_ip": a.get("source.ip"),
                "dest_ip": a.get("destination.ip"),
                "rule": a.get("rule.name"),
                "severity": a.get("event.severity", 0),
                "message": a.get("message", "")
            })
        logger.info(f"Normalized {len(normalized)} alerts")
        return normalized
