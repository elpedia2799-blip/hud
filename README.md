# HUDÀ Website

Flask + PostgreSQL website for HUDÀ (Ghana Muslim Students Association).

## Included
- Public pages: Home, About, Executives, Events, News, Resources, Gallery, Contact and Privacy.
- Member registration, login, email verification and password reset.
- Member profile and dashboard.
- Event registration.
- Flask-Admin management for users, member profiles, executives, events, announcements, news, resources, gallery, messages, audit logs and site settings.
- PostgreSQL support and Render deployment configuration.

## 1. Run locally (Windows PowerShell)

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env`. For local development you can leave `DATABASE_URL` unset to use SQLite. Then run:

```powershell
flask --app run.py db init
flask --app run.py db migrate -m "Initial schema"
flask --app run.py db upgrade
flask --app run.py create-admin
flask --app run.py run --debug
```

Open http://127.0.0.1:5000

If the `migrations` folder already exists in the project, do not run `db init` again. Run `db migrate` and `db upgrade`.

## 2. Render deployment

1. Push this project to a GitHub repository.
2. In Render, choose **New + → Blueprint** and connect the repository. Render reads `render.yaml` and creates the web service and PostgreSQL database.
3. Wait for the first deployment to finish.
4. Open the service's Shell if your plan provides it, then run:

```bash
flask --app run.py create-admin
```

If Shell is unavailable, temporarily add a one-off protected deployment command or run the CLI locally against the Render `DATABASE_URL`. Do not expose an admin-creation URL publicly.
5. In the Render service environment, set `RESEND_API_KEY`, `MAIL_DEFAULT_SENDER`, and `SITE_URL`. Verify your sending domain in Resend before sending to real members. Render Free blocks outbound SMTP ports, so this project sends mail through Resend's HTTPS API.
6. Visit the deployed URL and test registration, email verification, login, event registration and admin access.

### Email setup (Render-compatible)

1. Create an account at https://resend.com and create an API key.
2. Verify a domain you control in Resend for production sending. The `onboarding@resend.dev` sender is for limited testing and is not a general production sender.
3. Add `RESEND_API_KEY`, `MAIL_DEFAULT_SENDER`, and `SITE_URL` in Render Environment. `SITE_URL` must be your exact public HTTPS website URL, without a trailing slash.
4. Redeploy. Registration verification and password-reset emails use the Resend HTTPS API.

Keep API keys secret and never commit them to GitHub.

### Database migrations

The Render start command runs `flask --app run.py db upgrade` before Gunicorn. Commit the `migrations/` folder after creating it locally. The first deploy must have a valid migration repository. The project includes a starter migrations folder only after you run the commands above; see note below.

## 3. Create the migration repository before first deployment

On your local machine, after installing dependencies:

```bash
flask --app run.py db init
flask --app run.py db migrate -m "Initial database"
flask --app run.py db upgrade
```

Commit the generated `migrations/` directory to GitHub. Do not delete migration files after deployment.

## 4. Create an administrator without Render Shell

For a production database, run the command from a trusted local machine using the Render **External Database URL** temporarily as `DATABASE_URL` and the same `SECRET_KEY` is not required for account creation. Install requirements, set `DATABASE_URL`, then run:

```bash
flask --app run.py create-admin
```

Remove the external database URL from your local environment afterwards. Never commit credentials.

## Important production notes

- Set a unique, long random `SECRET_KEY`.
- Configure Resend before relying on email verification and password reset. If `RESEND_API_KEY` is missing or the provider rejects a message, the app logs the failure and shows an appropriate registration warning.
- Render's local filesystem is ephemeral. The included uploads directory is suitable for development only. For production uploads, configure durable object storage (such as Cloudinary or an S3-compatible service) and store the resulting URLs in the database.
- Review the privacy policy and membership data practices with the organisation before collecting real member information.
- Flask-Admin is protected by login and role checks. Create the first administrator using the CLI command; there is no public admin-registration route.
