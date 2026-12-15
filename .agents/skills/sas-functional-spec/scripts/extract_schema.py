"""Read SAS column descriptors without loading data rows."""

import argparse
import json
from pathlib import Path
import sys

SAS_TYPES = {"string": "character", "double": "numeric"}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", type=Path, help="Path to a .sas7bdat file")
    path = parser.parse_args().dataset
    if path.suffix.lower() != ".sas7bdat":
        parser.error("dataset must have a .sas7bdat extension")

    try:
        import pyreadstat
    except ImportError as error:
        print(f"Install the skill's requirements.txt: {error}", file=sys.stderr)
        return 1

    try:
        path = path.resolve(strict=True)
        _, metadata = pyreadstat.read_sas7bdat(str(path), metadataonly=True, output_format="dict")
    except (OSError, pyreadstat.ReadstatError, pyreadstat.PyreadstatError) as error:
        print(f"Cannot read SAS metadata for {path}: {error}", file=sys.stderr)
        return 1

    columns = [
        {
            "position": position,
            "name": name,
            "sas_type": SAS_TYPES.get(metadata.readstat_variable_types.get(name)),
            "length_bytes": metadata.variable_storage_width.get(name) or None,
            "format": metadata.original_variable_types.get(name) or None,
            "label": metadata.column_names_to_labels.get(name) or None,
        }
        for position, name in enumerate(metadata.column_names, start=1)
    ]
    print(json.dumps({"source_path": str(path), "columns": columns}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
