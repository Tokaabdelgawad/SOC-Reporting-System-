import pandas as pd
import logging

logger = logging.getLogger("Analyzer")

class Analyzer:
    def analyze(self, alerts):
        df = pd.DataFrame(alerts)
        results = {
            "top_ips": df["src_ip"].value_counts().head(10),
            "top_rules": df["rule"].value_counts().head(10),
            "severity_distribution": df["severity_score"].describe(),
            "timeline": df.groupby(df["timestamp"].str[:10]).size()
        }
        logger.info("Analytics complete")
        return results, df
