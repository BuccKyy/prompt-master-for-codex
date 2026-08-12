# Coordination Smoke Fixture

This non-production fixture verifies bounded Level 2 coordination. The API worker owns `api.md` with exactly `owner: api` followed by one newline. The UI worker owns `ui.md` with exactly `owner: ui` followed by one newline. The lead verifies both files.
