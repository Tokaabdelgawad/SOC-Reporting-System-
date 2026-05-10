import logging

logger = logging.getLogger("CSVExporter")

class CSVExporter:
    def export(self, df, filename="soc_dataset.csv"):
        df.to_csv(filename, index=False)
        logger.info(f"CSV exported: {filename}")
