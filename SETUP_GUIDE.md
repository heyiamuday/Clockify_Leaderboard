
# Clockify API Leaderboard Setup Guide

## Prerequisites
1. Clockify account with API access
2. GitHub repository for hosting
3. GitHub Pages enabled on your repository

## Step 1: Get Clockify API Credentials
1. Log into Clockify and go to Profile Settings
2. Scroll to API section and generate an API key
3. Note your Workspace ID from the URL (e.g., workspace/WORKSPACE_ID)

## Step 2: Repository Setup
1. Create a new GitHub repository or use existing one
2. Upload the implementation files:
   - `update_leaderboard.py` (renamed from clockify_leaderboard.py)
   - `.github/workflows/leaderboard.yml` (create directories)
   - `index.html` (in root or docs folder)

## Step 3: Configure GitHub Secrets
1. Go to your repository Settings > Secrets and Variables > Actions
2. Add the following secrets:
   - `CLOCKIFY_API_KEY`: Your Clockify API key
   - `CLOCKIFY_WORKSPACE_ID`: Your workspace ID

## Step 4: Enable GitHub Pages
1. Go to repository Settings > Pages
2. Set source to "Deploy from a branch"
3. Select main branch and root folder (or docs if using that)
4. Save settings

## Step 5: Test the Workflow
1. Go to Actions tab in your repository
2. Find the "Update Clockify Leaderboard" workflow
3. Click "Run workflow" to test manually
4. Check that leaderboard_data.json is created/updated

## Step 6: Customize (Optional)
- Modify the date range in the Python script
- Add more metrics (project-specific tracking, etc.)
- Customize the HTML/CSS styling
- Adjust the update frequency in the cron schedule

## Troubleshooting
- Check GitHub Actions logs for API errors
- Verify API key has necessary permissions
- Ensure workspace ID is correct
- Check rate limits if seeing 429 errors
