from utils.logger import setup_logger
from ingestion.elastic_ingestor import ElasticIngestor
from processing.normalizer import Normalizer
from processing.enricher import Enricher
from analytics.analyzer import Analyzer
from reporting.csv_exporter import CSVExporter
from reporting.pdf_reporter import PDFReporter

def run(days=7):
    setup_logger()
    ingestor = ElasticIngestor()
    alerts = ingestor.fetch_alerts(days)

    # normalizer = Normalizer()
    # alerts = normalizer.normalize(alerts)

    # # enricher = Enricher()
    # # alerts = enricher.enrich(alerts)

    # analyzer = Analyzer()
    # analytics, df = analyzer.analyze(alerts)

    # csv_exporter = CSVExporter()
    # csv_exporter.export(df)

    # pdf_reporter = PDFReporter()
    # pdf_reporter.generate(analytics)

if __name__ == "__main__":
    run(days=7)
