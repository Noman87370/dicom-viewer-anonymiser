"""Command-line interface for the DICOM viewer and anonymiser.

Examples:
    python src/make_sample.py
    python src/main.py sample.dcm
    python src/main.py sample.dcm --anonymise --out clean.dcm --preview preview.png
"""

import argparse
from pathlib import Path

from dicom_tool import anonymise, export_preview, read_dicom, save_dicom, summarise


def main() -> None:
    parser = argparse.ArgumentParser(description="View and anonymise a DICOM file.")
    parser.add_argument("input", help="Path to the DICOM file")
    parser.add_argument("--anonymise", action="store_true",
                        help="Remove identifying patient tags")
    parser.add_argument("--out", help="Where to save the anonymised DICOM")
    parser.add_argument("--preview", help="Where to save a PNG preview")
    args = parser.parse_args()

    dataset = read_dicom(args.input)
    print("Metadata:")
    for key, value in summarise(dataset).items():
        print(f"  {key}: {value}")

    if args.anonymise:
        anonymise(dataset)
        out_path = Path(args.out or "anonymised.dcm")
        save_dicom(dataset, out_path)
        print(f"\nAnonymised file saved to {out_path}")
        print("Metadata after anonymisation:")
        for key, value in summarise(dataset).items():
            print(f"  {key}: {value}")

    if args.preview:
        export_preview(dataset, args.preview)
        print(f"Preview saved to {args.preview}")


if __name__ == "__main__":
    main()
