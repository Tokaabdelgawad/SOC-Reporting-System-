import logging
from fpdf import FPDF
import matplotlib.pyplot as plt

logger = logging.getLogger("PDFReporter")

class PDFReporter:
    def generate(self, analytics, filename="soc_report.pdf"):
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=12)

        pdf.cell(200, 10, "SOC Executive Report", ln=True, align="C")
        pdf.ln(10)

        pdf.multi_cell(0, 10, "Executive Summary:\nThis report summarizes security alerts and incidents.")
        pdf.ln(10)

        pdf.multi_cell(0, 10, f"Top Attacking IPs:\n{analytics['top_ips'].to_string()}")
        pdf.ln(10)

        pdf.multi_cell(0, 10, f"Top Rules Triggered:\n{analytics['top_rules'].to_string()}")
        pdf.ln(10)

        # Chart example
        plt.figure()
        analytics["timeline"].plot(kind="bar")
        plt.title("Alerts Timeline")
        plt.savefig("timeline.png")
        pdf.image("timeline.png", x=10, y=None, w=180)

        pdf.output(filename)
        logger.info(f"PDF report generated: {filename}")
