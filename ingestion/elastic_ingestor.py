import requests
import logging
import os
from dotenv import load_dotenv

load_dotenv("Config/config.env")

logger = logging.getLogger("ElasticIngestor")

class ElasticIngestor:
    def __init__(self):
        self.url = os.getenv("ELASTIC_URL")
        print(f"Elastic URL: {self.url}")
        self.user = os.getenv("ELASTIC_USER")
        self.password = os.getenv("ELASTIC_PASSWORD")
        self.index = os.getenv("INDEX_NAME")

    def fetch_alerts(self, days=7):
        query = {
            "query": {
                "range": {
                    "@timestamp": {
                        "gte": f"now-{days}d/d",
                        "lte": "now/d"
                    }
                }
            },
            "size": int(os.getenv("BATCH_SIZE", 10000))
        }
        try:
            response = requests.post(
                f"{self.url}/{self.index}/_search",
                auth=(self.user, self.password),
                json=query,
                timeout=60
            )
            response.raise_for_status()
            hits = response.json()["hits"]["hits"]
            logger.info(f"Fetched {len(hits)} alerts")
            return [h["_source"] for h in hits]
        except Exception as e:
            logger.error(f"Error fetching alerts: {e}")
            return []
