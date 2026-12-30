import sys
import pathlib
import urllib.request

BASE = "https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_{ym}.parquet"

for ym in sys.argv[1:]:
    out = pathlib.Path("src") / "data" / "raw" / f"yellow_{ym}.parquet"
    out.parent.mkdir(parents=True, exist_ok=True)

    if out.exists():
        print(f"{out} already exists, skipping")
        continue

    print(f"Downloading {out}")
    urllib.request.urlretrieve(BASE.format(ym=ym), out)