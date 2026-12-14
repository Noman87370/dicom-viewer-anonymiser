# DICOM Viewer and Anonymiser

Medical scans in DICOM format contain patient names, IDs and hospital details
inside the file. Before a scan can be shared for research, teaching or AI
development, that identifying data must be removed. This tool reads a DICOM
file, shows its key metadata, removes the identifying tags, saves a safe copy,
and exports a PNG preview that anyone can view.

Built as a Medical Engineering portfolio project: medical imaging, data
privacy and clean, tested Python.

## How to run

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

# Create a synthetic sample scan (fake patient data, no real patients)
python src/make_sample.py

# View metadata
python src/main.py sample.dcm

# Anonymise and export a preview image
python src/main.py sample.dcm --anonymise --out clean.dcm --preview preview.png
```

## Features
- Reads DICOM metadata (patient, modality, study date, image size)
- Removes identifying tags: patient name, ID, birth date, address, phone,
  referring physician, institution, study and accession numbers
- Removes private DICOM tags, which can hide identifying data
- Exports the scan as a PNG preview
- Synthetic sample generator, so the project never needs real patient data
- Unit test proving anonymisation removes patient identity

## Tools
Python, pydicom, NumPy, Pillow, pytest

## Roadmap
- Batch anonymisation of a whole folder of scans
- Before/after metadata report as PDF
- Simple web interface with Streamlit
- Window/level adjustment for the preview image

## What I learned
How DICOM stores metadata and pixel data, which tags identify a patient,
and why anonymisation must also remove private tags.
