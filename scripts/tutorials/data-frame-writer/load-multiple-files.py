import re
from pathlib import Path

import pyarrow as pa
from load_arrow import load_arrow_file

def file_number(path):
    return int(re.search(r"_(\d+)\.arrow$", path.name).group(1))

paths = sorted(Path(".").glob("memory-monitor_*.arrow"), key=file_number)
table = pa.concat_tables(load_arrow_file(path) for path in paths)
