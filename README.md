# Permission Dashboard

An offline CLI for comparing app permission snapshots that you export yourself. It highlights newly granted permissions in tracked sensitive categories—camera, microphone, location, contacts, accessibility, and files—and prints a readable timeline. It does not scrape platforms, access device APIs, connect to the network, or determine whether an app is malicious.

## Snapshot JSON format

Each input is UTF-8 JSON with `format` set to `1`, an ISO-8601 `captured_at` string, and an `apps` array. Each app has a stable string `id` and a string-array `permissions`. Example (`tests/fixtures/before.json`):

```json
{
  "format": 1,
  "captured_at": "2026-04-01T09:00:00Z",
  "apps": [{"id": "com.example.notes", "permissions": ["contacts"]}]
}
```

Use consistent app IDs and permission names across exports. Recognized names are `camera`, `microphone`, `location`, `contacts`, `accessibility`, and `files`; `storage` and `file_access` map to `files`. Other permissions are ignored.

## Usage

```sh
python3 permission_dashboard.py export-older.json export-newer.json [later.json ...]
```

Inputs are sorted by `captured_at`. First appearance is treated as a newly observed grant in the first snapshot. A permission that disappears and later returns is shown as newly granted again. Only tracked sensitive categories are reported. Exit 0 means a report was produced; exit 2 indicates invalid input. Keep exported snapshots private; they can reveal installed apps and usage context.

## Tests

`python3 -m unittest discover -s tests -v`
