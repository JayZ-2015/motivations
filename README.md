# Motivational Slack Bot

Sends a randomly selected motivational quote to a Slack channel every 30 minutes from 9 AM to 5 PM Eastern Time, organized by theme.

## Themes

- ⏰ Time Management
- 💪 Hard Work & Discipline
- 🔮 Future & Goals
- 🧘 Be Present
- 😊 Happiness & Positivity
- 🪞 Self-Growth
- 🧠 Stop Overthinking

---

## Setup

### 1. Create a Slack Incoming Webhook

1. Go to [https://api.slack.com/apps](https://api.slack.com/apps) and click **Create New App**.
2. Choose **From scratch**, give it a name, and select your workspace.
3. In the left sidebar, click **Incoming Webhooks** and toggle it **On**.
4. Click **Add New Webhook to Workspace**, select the channel you want to post to, and click **Allow**.
5. Copy the **Webhook URL** — it looks like `https://hooks.slack.com/services/T.../B.../...`.

### 2. Add the Webhook URL as a GitHub Secret

1. Go to your GitHub repository → **Settings** → **Secrets and variables** → **Actions**.
2. Click **New repository secret**.
3. Name it `SLACK_WEBHOOK_URL` and paste the webhook URL as the value.
4. Click **Add secret**.

### 3. Push to GitHub

```bash
git remote add origin https://github.com/<your-username>/<your-repo>.git
git push -u origin main
```

Once pushed, the workflow will run automatically on schedule. You can also trigger it manually from the **Actions** tab using **Run workflow**.

---

## Running Locally

```bash
export SLACK_WEBHOOK_URL="https://hooks.slack.com/services/..."
python motivations.py
```

No third-party packages required — only Python built-ins.
