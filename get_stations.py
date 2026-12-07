"""Download and manage radio station lists from the Radio Browser API."""

import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from config import stations_list


API_URL = "https://all.api.radio-browser.info/json/stations/search"


def save_index(station_files):
    index_file = Path(__file__).resolve().parent / "stations" / "index.txt"
    index_file.parent.mkdir(parents=True, exist_ok=True)
    with index_file.open("w", encoding="utf-8", newline="\n") as output:
        output.write("\n\n".join(f"{name}\n{count}" for name, count in station_files))
        if station_files:
            output.write("\n")
    print(f"Index saved to {index_file}")


def download_station(station_name, params_dict):
    params_dict = params_dict.copy()
    api_url = params_dict.pop("API_URL", API_URL)

    params = urlencode(params_dict)
    request = Request(
        f"{api_url}?{params}",
        headers={"User-Agent": "esp32-stations/1.0"},
    )
    with urlopen(request, timeout=60) as response:
        stations = json.load(response)

    if not isinstance(stations, list):
        print(f"{station_name}: The API did not return a list of stations")
        return []
    if not stations:
        return []

    entries = []
    for station in stations:
        try:
            fields = [station[key] for key in ("stationuuid", "name", "url")]
        except (KeyError, TypeError):
            print(f"{station_name}: The API returned invalid station fields; skipping station")
            continue
        if not all(isinstance(field, str) for field in fields):
            print(f"{station_name}: The API returned invalid station fields; skipping station")
            continue
        entries.append("\n".join(" ".join(field.splitlines()) for field in fields))

    output_file = Path(__file__).resolve().parent / "stations" / f"{station_name}.txt"
    output_file.parent.mkdir(parents=True, exist_ok=True)
    with output_file.open("w", encoding="utf-8", newline="\n") as output:
        output.write("\n\n".join(entries))
        if entries:
            output.write("\n")
    station_files = [(output_file.name, len(entries))]
    print(f"Saved {len(entries)} stations to {output_file}")
    return station_files


def remove_obsolete_lists():
    stations_dir = Path(__file__).resolve().parent / "stations"
    configured_files = {f"{name}.txt" for name in stations_list}
    configured_files.update({"index.txt", "last_updated.txt"})
    for path in stations_dir.glob("*.txt"):
        if path.is_file() and path.name not in configured_files:
            path.unlink()
            print(f"Removed obsolete list {path}")


def main():
    station_files = []
    for station_name, params_dict in stations_list.items():
        station_files.extend(download_station(station_name, params_dict))
    save_index(station_files)
    remove_obsolete_lists()
    timestamp_file = Path(__file__).resolve().parent / "stations" / "last_updated.txt"
    timestamp = datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    timestamp_file.write_text(f"{timestamp}\n", encoding="utf-8")
    print(f"Last update saved to {timestamp_file}")


if __name__ == "__main__":
    main()
