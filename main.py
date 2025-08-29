from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet

def generate_fee_receipt(filename, student_name, roll_no, course, amount, txn_id, date):
    # Create PDF file
    doc = SimpleDocTemplate(filename, pagesize=A4)
    styles = getSampleStyleSheet()
    elements = []

    # Title
    title_style = styles['Title']
    title_style.textColor = colors.green
    elements.append(Paragraph("Payment Receipt", title_style))
    elements.append(Spacer(1, 12))

    # Success Tick Simulation
    tick_box = Table([[Paragraph("✔", styles['Title'])]])
    tick_box.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.lightgreen),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('FONTSIZE', (0, 0), (-1, -1), 48),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.darkgreen),
    ]))
    elements.append(tick_box)
    elements.append(Spacer(1, 20))

    # Success Message
    elements.append(Paragraph("<b>Payment Successful</b>", styles['Heading2']))
    elements.append(Paragraph("Thank you! Your fee has been received successfully.", styles['Normal']))
    elements.append(Spacer(1, 20))

    # Fee Details Table
    data = [
        ["Name:", student_name],
        ["Roll No:", roll_no],
        ["Course:", course],
        ["Amount Paid:", amount],
        ["Transaction ID:", txn_id],
        ["Date:", date]
    ]
    table = Table(data, colWidths=[120, 300])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.lightblue),
        ('TEXTCOLOR', (0, 0), (0, -1), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 12),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('BACKGROUND', (1, 0), (1, -1), colors.whitesmoke),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey)
    ]))
    elements.append(table)
    elements.append(Spacer(1, 30))

    # Footer
    footer = Paragraph("This is a system generated receipt.", styles['Italic'])
    elements.append(footer)

    # Build PDF
    doc.build(elements)
    print(f"✅ Receipt saved as {filename}")


# Example usage
generate_fee_receipt(
    filename="fee_receipt.pdf",
    student_name="John Doe",
    roll_no="CSE12345",
    course="B.Tech - CSE",
    amount="₹25,000",
    txn_id="TXN98456231",
    date="29-08-2025"
  )
