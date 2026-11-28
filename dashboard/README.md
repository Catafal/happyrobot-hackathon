# Run the local dashboard

From the repository root, start the local server:

```sh
python3 -m http.server 8787 --bind 127.0.0.1
```

Open [the leaderboard](http://127.0.0.1:8787/dashboard/). It reads [SCOREBOARD.md](../SCOREBOARD.md) on load and every 30 seconds while the tab is visible. Use **Refresh** to read it immediately. Record official leaderboard observations in the scorecard when the organizers display them.
