from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from datetime import datetime
from daily_analysis import analyze_yesterday
import os

REPORT_DIR = "../daily_reports"
os.makedirs(REPORT_DIR, exist_ok=True)

def generate_report():
    data = analyze_yesterday()
    if not data:
        print("No data for yesterday.")
        return

    date_str = (datetime.now().strftime("%Y-%m-%d"))
    path = f"{REPORT_DIR}/Wellness_Report_{date_str}.pdf"

    doc = SimpleDocTemplate(path)
    styles = getSampleStyleSheet()
    story = []

    story.append(Paragraph("<b>Daily Wellness Reflection</b>", styles["Title"]))
    story.append(Spacer(1, 12))

    story.append(Paragraph(
        f"""
        <b>Physical Health</b><br/>
        Fatigue alerts: {data['fatigue']}<br/>
        Dehydration alerts: {data['dehydration']}<br/>
        Hunger alerts: {data['hunger']}<br/>
        Cough alerts: {data['cough']}<br/><br/>

        <b>Mental Health Insight</b><br/>
        Repeated alerts may indicate pressure, poor rest, or urgency-driven behavior.<br/><br/>

        <b>Psychological Reflection</b><br/>
        When responsibilities override recovery, the body speaks through signals.<br/><br/>

        <b>Natural Recovery Suggestions</b><br/>
        • Slow your pace today<br/>
        • Take a walk without devices<br/>
        • Hydrate consciously<br/>
        • Sleep without stimulation<br/><br/>

        <i>This is a wellness reflection, not a medical diagnosis.</i>
        """,
        styles["Normal"]
    ))

    doc.build(story)
    print("Report generated:", path)

if __name__ == "__main__":
    generate_report()
