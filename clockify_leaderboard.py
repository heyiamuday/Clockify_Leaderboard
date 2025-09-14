
import requests
import json
from datetime import datetime, timedelta
import os

class ClockifyLeaderboard:
    def __init__(self, api_key, workspace_id):
        self.api_key = api_key
        self.workspace_id = workspace_id
        self.base_url = "https://api.clockify.me/api/v1"
        self.reports_url = "https://reports.api.clockify.me/v1"
        self.headers = {
            "X-Api-Key": api_key,
            "Content-Type": "application/json"
        }

    def get_workspace_users(self):
        """Get all users in the workspace"""
        url = f"{self.base_url}/workspaces/{self.workspace_id}/users"
        response = requests.get(url, headers=self.headers)
        return response.json() if response.status_code == 200 else []

    def get_time_reports(self, start_date, end_date):
        """Get detailed time reports for all users"""
        url = f"{self.reports_url}/workspaces/{self.workspace_id}/reports/detailed"
        payload = {
            "dateRangeStart": start_date,
            "dateRangeEnd": end_date,
            "detailedFilter": {
                "page": 1,
                "pageSize": 1000
            },
            "exportType": "JSON"
        }
        response = requests.post(url, headers=self.headers, json=payload)
        return response.json() if response.status_code == 200 else {"timeentries": []}

    def generate_leaderboard(self):
        """Generate leaderboard data"""
        # Get date range (last 30 days)
        end_date = datetime.utcnow()
        start_date = end_date - timedelta(days=30)

        # Get users and time data
        users = self.get_workspace_users()
        reports = self.get_time_reports(
            start_date.strftime("%Y-%m-%dT%H:%M:%S.%fZ"),
            end_date.strftime("%Y-%m-%dT%H:%M:%S.%fZ")
        )

        # Process data into leaderboard format
        user_stats = {}
        for entry in reports.get("timeentries", []):
            user_id = entry.get("userId")
            user_name = entry.get("userName", "Unknown")
            duration = entry.get("timeInterval", {}).get("duration", 0)
            project = entry.get("projectName", "No Project")

            if user_id not in user_stats:
                user_stats[user_id] = {
                    "name": user_name,
                    "total_time": 0,
                    "projects": set(),
                    "entries_count": 0
                }

            user_stats[user_id]["total_time"] += self.duration_to_seconds(duration)
            user_stats[user_id]["projects"].add(project)
            user_stats[user_id]["entries_count"] += 1

        # Convert to leaderboard format
        leaderboard = []
        for user_id, stats in user_stats.items():
            leaderboard.append({
                "rank": 0,  # Will be set after sorting
                "name": stats["name"],
                "total_hours": round(stats["total_time"] / 3600, 2),
                "projects_count": len(stats["projects"]),
                "entries_count": stats["entries_count"],
                "avg_hours_per_day": round((stats["total_time"] / 3600) / 30, 2)
            })

        # Sort by total hours and assign ranks
        leaderboard.sort(key=lambda x: x["total_hours"], reverse=True)
        for i, user in enumerate(leaderboard):
            user["rank"] = i + 1

        return {
            "updated_at": datetime.utcnow().isoformat(),
            "period": "Last 30 days",
            "leaderboard": leaderboard
        }

    def duration_to_seconds(self, duration_str):
        """Convert duration string to seconds"""
        if not duration_str or duration_str == "PT0S":
            return 0

        # Parse ISO 8601 duration (e.g., "PT2H30M45S")
        import re
        pattern = r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?'
        match = re.match(pattern, duration_str)

        if match:
            hours = int(match.group(1) or 0)
            minutes = int(match.group(2) or 0)
            seconds = int(match.group(3) or 0)
            return hours * 3600 + minutes * 60 + seconds

        return 0

def main():
    # Get environment variables
    api_key = os.getenv("CLOCKIFY_API_KEY")
    workspace_id = os.getenv("CLOCKIFY_WORKSPACE_ID")

    if not api_key or not workspace_id:
        print("Error: Missing API key or workspace ID")
        return

    # Generate leaderboard
    leaderboard = ClockifyLeaderboard(api_key, workspace_id)
    data = leaderboard.generate_leaderboard()

    # Save to JSON file
    with open("leaderboard_data.json", "w") as f:
        json.dump(data, f, indent=2)

    print("Leaderboard generated successfully!")

if __name__ == "__main__":
    main()
