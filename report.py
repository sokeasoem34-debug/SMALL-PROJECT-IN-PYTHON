# report.py
from inventory import products

def generate_report():
    report = "=== Sales Report ===\n"
    for p in products:
        line_total = p.price * p.qty
        report += f"{p.name} - ${p.price:.2f} x {p.qty} = ${line_total:.2f}\n"
    total = sum(p.price * p.qty for p in products)
    report += f"\nTotal Sales: ${total:.2f}\n"
    return report
