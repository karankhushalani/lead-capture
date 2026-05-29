import os
import smtplib
from email.message import EmailMessage

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Lead Capture")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

SMTP_HOST = os.getenv("SMTP_HOST")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
SMTP_USER = os.getenv("SMTP_USER")
SMTP_PASS = os.getenv("SMTP_PASS")
EMAIL_FROM = os.getenv("EMAIL_FROM") or SMTP_USER
EMAIL_TO = os.getenv("EMAIL_TO")


class Lead(BaseModel):
    name: str
    email: EmailStr
    company: str
    message: str = ""


def send_email(lead: Lead):
    html = f"""
    <html>
    <body style="font-family:Arial,sans-serif;max-width:600px;margin:0 auto;padding:20px">
        <h2 style="color:#1f2937">New Lead Captured</h2>
        <table style="width:100%;border-collapse:collapse;margin-top:12px">
            <tr>
                <td style="padding:10px 8px;border-bottom:1px solid #e5e7eb;color:#6b7280;font-weight:600">Name</td>
                <td style="padding:10px 8px;border-bottom:1px solid #e5e7eb">{lead.name}</td>
            </tr>
            <tr>
                <td style="padding:10px 8px;border-bottom:1px solid #e5e7eb;color:#6b7280;font-weight:600">Email</td>
                <td style="padding:10px 8px;border-bottom:1px solid #e5e7eb">{lead.email}</td>
            </tr>
            <tr>
                <td style="padding:10px 8px;border-bottom:1px solid #e5e7eb;color:#6b7280;font-weight:600">Company</td>
                <td style="padding:10px 8px;border-bottom:1px solid #e5e7eb">{lead.company}</td>
            </tr>
            <tr>
                <td style="padding:10px 8px;color:#6b7280;font-weight:600">Message</td>
                <td style="padding:10px 8px">{lead.message or '—'}</td>
            </tr>
        </table>
        <hr style="margin-top:24px;border:none;border-top:1px solid #e5e7eb">
        <p style="color:#9ca3af;font-size:12px">Sent from Lead Capture System</p>
    </body>
    </html>
    """

    msg = EmailMessage()
    msg["Subject"] = f"New Lead: {lead.name} from {lead.company}"
    msg["From"] = EMAIL_FROM
    msg["To"] = EMAIL_TO
    msg.set_content(f"Name: {lead.name}\nEmail: {lead.email}\nCompany: {lead.company}\nMessage: {lead.message}")
    msg.add_alternative(html, subtype="html")

    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
        server.starttls()
        server.login(SMTP_USER, SMTP_PASS)
        server.send_message(msg)


@app.post("/api/lead")
async def submit_lead(lead: Lead):
    try:
        send_email(lead)
        return {"success": True, "message": "Lead submitted successfully!"}
    except Exception as e:
        return {"success": False, "message": str(e)}
