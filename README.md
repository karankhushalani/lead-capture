# Lead Capture & Automation System

A full-stack lead capture form with React + Tailwind frontend and FastAPI backend. On submission, the backend sends an HTML email notification via SMTP.

![Form](screenshots/lead-capture.png)
*Lead capture form in the browser*

![Terminal](screenshots/cmd.png)
*Backend server running*

![Email](screenshots/email.png)
*Example lead notification email*

## Project Structure

```
lead-capture/
├── backend/
│   ├── main.py            # FastAPI app
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── App.jsx        # Lead form + success screen
│   │   └── ...
│   ├── package.json
│   └── ...
├── .env.example
└── README.md
```

## Prerequisites

- Python 3.10+
- Node.js 18+
- A Google account (for SMTP)

## Local Setup

### 1. Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Frontend

```bash
cd frontend
npm install
npm run dev
```

The dev server starts on `http://localhost:5173` and proxies `/api` to the backend.

## Configuration

Copy `.env.example` to `backend/.env` and fill in the values:

```bash
cp .env.example backend/.env
```

### SMTP Setup (Gmail)

1. Enable [2-Step Verification](https://myaccount.google.com/security) on your Google account.
2. Go to [App Passwords](https://myaccount.google.com/apppasswords) and generate a password for "Mail".
3. Use your Gmail address as `SMTP_USER` / `EMAIL_FROM` and the 16-character app password as `SMTP_PASS`.
4. Set `EMAIL_TO` to the email address that should receive lead notifications.

### Environment Variables

| Variable | Description |
|---|---|
| `SMTP_HOST` | SMTP server host (default: `smtp.gmail.com`) |
| `SMTP_PORT` | SMTP server port (default: `587`) |
| `SMTP_USER` | SMTP username / email address |
| `SMTP_PASS` | SMTP app password |
| `EMAIL_FROM` | From address for the email (defaults to `SMTP_USER`) |
| `EMAIL_TO` | Recipient email for lead notifications |

## Running

```bash
# Terminal 1 — backend
cd backend
uvicorn main:app --reload

# Terminal 2 — frontend
cd frontend
npm run dev
```

## API

### POST `/api/lead`

**Request body:**
```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "company": "Acme Inc.",
  "message": "I'd like to learn more about your services."
}
```

**Success response:**
```json
{ "success": true, "message": "Lead submitted successfully!" }
```

**Error response:**
```json
{ "success": false, "message": "Error description" }
```

## How It Works

1. Frontend validates and sends the form data to `/api/lead`.
2. Backend validates all fields (email format, required fields).
3. An HTML email is sent via SMTP to the configured recipient.
4. On success, a confirmation is returned. On failure, the error message is returned.

## Deployment

### Backend — Railway

```bash
cd backend
pip freeze > requirements.txt   # already done
railway login
railway init
railway up
```

Set the environment variables in the Railway dashboard. The start command is `uvicorn main:app --host 0.0.0.0 --port $PORT`.

### Frontend — Vercel

Import the `frontend/` folder as a Vercel project (auto-detects Vite). Set `VITE_API_URL` to your Railway backend URL.
