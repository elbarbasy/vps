from pathlib import Path

LIMIT=5000
SAVE_EVERY=100

DATASET_DIR=Path('dataset')
LOG_DIR=Path('logs')
DATASET_DIR.mkdir(exist_ok=True)
LOG_DIR.mkdir(exist_ok=True)

OUTPUT_FILE=DATASET_DIR/'raw.csv'

QUERIES=[
'"WFH ASN"','"WFA ASN"','"ASN WFH"','"ASN WFA"','"PNS WFH"','"PNS WFA"','"Kerja dari Rumah ASN"','"ASN kerja dari rumah"','"WFH hari Jumat"','"WFA hari Jumat"','"Kebijakan WFH ASN"','"Kebijakan WFA ASN"','"Menteri PANRB WFH"','"PANRB WFH"']

SEARCH_FILTER=' lang:id -is:retweet since:2026-04-01 until:2026-06-15'
