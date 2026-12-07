# ESP32 Stations

Generates radio station lists from the [Radio Browser](https://www.radio-browser.info/) API in a simple text format for use in projects such as ESP32 radio players.

## Requirements and usage

Python 3.11 and an Internet connection are required. The script uses only the Python standard library.

```bash
python get_stations.py
```

The script fetches the configured lists, updates the index, and removes `.txt` files from `stations` that do not correspond to a configured list, except for `index.txt` and `last_updated.txt`.

## Configuration

In [config.py](config.py), the `stations_list` dictionary defines the lists. Each key determines the filename, and its value contains the parameters sent to the API. For example:

```python
"country_es": {
    "countrycode": "ES",
    **common_params,
}
```

This example generates `stations/country_es.txt`. `common_params` contains shared parameters, such as `hidebroken` and `limit`; each list can also define its own `API_URL`. The project includes searches by country, language, and tag, as well as lists of popular stations.

The available parameters are described in the [Radio Browser documentation](https://all.api.radio-browser.info/#Advanced_station_search). The `tag` filter searches for a single string: searching for any of several tags requires separate queries.

## Generated files

In [stations](stations):

- Each list contains the UUID, name, and original URL of each station, one per line, with a blank line between stations.
- [index.txt](stations/index.txt) contains the name of each generated list and the number of stations written to it.
- [last_updated.txt](stations/last_updated.txt) records when the last run finished, in ISO 8601 UTC format.

Example entry:

```text
01234567-89ab-cdef-0123-456789abcdef
Station name
http://example.com/stream
```

If a query returns an empty list or an unexpected format, it is omitted from the index; an older file for that list may remain in the folder. Stations with invalid fields are skipped. The timestamp does not guarantee that all queries returned results.

## Updating with GitHub Actions

[stations.yml](stations.yml) defines a daily run at 05:00 UTC and allows manual execution. To use it, place the file at `.github/workflows/stations.yml` on the repository's default branch and enable write permissions for the workflow. After running the script, the workflow saves changes to `stations` in the repository. Scheduled runs may be delayed.
