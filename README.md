# x-profile-bio-updater

A simple script that updates my X profile bio daily from a list of saved bios.

A GitHub Actions cron job runs every night at midnight UTC, picks a random bio
from the list below, and calls the X API to set it as my profile description.

## Setup

### 1. X API Credentials

You need an [X Developer](https://developer.x.com) account with a project and app.

1. Go to the [Developer Portal](https://developer.x.com/en/portal/dashboard)
2. Create a Project and an App inside it
3. Under your App settings, generate:
   - **API Key** and **API Key Secret** (consumer keys)
   - **Access Token** and **Access Token Secret** (with read/write permissions)

### 2. GitHub Secrets

Add these four secrets to your repo under **Settings > Secrets and variables > Actions**:

- `X_API_KEY`
- `X_API_SECRET`
- `X_ACCESS_TOKEN`
- `X_ACCESS_SECRET`

### 3. Schedule

The workflow runs at midnight UTC by default. To change the time, edit the
`cron` line in `.github/workflows/update-bio.yml`:

```yaml
- cron: '0 0 * * *'   # midnight UTC
```

You can also trigger a run manually from the **Actions** tab using the
"Run workflow" button.

### 4. Pre-commit Hook (optional)

Install the pre-commit hook to validate bio character limits before committing:

```bash
cp hooks/pre-commit .git/hooks/pre-commit && chmod +x .git/hooks/pre-commit
```

This checks that every bio in the `## Bios` section is <= 160 characters
(the X profile bio limit).

### 5. Local Development

```bash
cp .env.example .env
# Fill in your credentials in .env
pip install -r requirements.txt

# Source .env and run
export $(grep -v '^#' .env | xargs) && python update_bio.py
```

## Bios

i get this funky high on a yellow sun
i have a history of losing my shirt
wannabe rocket scientist
