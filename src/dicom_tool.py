"""Core DICOM reading and anonymisation logic."""

from pathlib import Path

import pydicom
from PIL import Image
import numpy as np

# DICOM tags that can identify a patient. These are cleared or replaced
# before a scan is shared for research or teaching.
IDENTIFYING_TAGS = [
    "PatientName",
    "PatientID",
    "PatientBirthDate",
    "PatientSex",
    "PatientAge",
    "PatientAddress",
    "PatientTelephoneNumbers",
    "OtherPatientIDs",
    "OtherPatientNames",
    "ReferringPhysicianName",
    "InstitutionName",
    "InstitutionAddress",
    "StudyID",
    "AccessionNumber",
]


def read_dicom(path: str | Path) -> pydicom.Dataset:
    """Load a DICOM file and return its dataset."""
    return pydicom.dcmread(str(path))


def summarise(dataset: pydicom.Dataset) -> dict:
    """Return the key metadata fields as a plain dictionary."""
    return {
        "PatientName": str(dataset.get("PatientName", "")),
        "PatientID": str(dataset.get("PatientID", "")),
        "Modality": str(dataset.get("Modality", "")),
        "StudyDate": str(dataset.get("StudyDate", "")),
        "Rows": int(dataset.get("Rows", 0)),
        "Columns": int(dataset.get("Columns", 0)),
    }


def anonymise(dataset: pydicom.Dataset) -> pydicom.Dataset:
    """Remove identifying tags in place and return the dataset.

    PatientName and PatientID are replaced with anonymous values so the
    file stays valid; every other identifying tag is emptied.
    """
    for tag in IDENTIFYING_TAGS:
        if tag in dataset:
            dataset[tag].value = ""
    dataset.PatientName = "ANONYMOUS"
    dataset.PatientID = "ANONYMOUS"
    # Remove private tags, which can hide identifying data.
    dataset.remove_private_tags()
    return dataset


def save_dicom(dataset: pydicom.Dataset, path: str | Path) -> None:
    if not getattr(dataset, "preamble", None):
        dataset.preamble = b"\0" * 128
    dataset.save_as(str(path), enforce_file_format=True)


def export_preview(dataset: pydicom.Dataset, path: str | Path) -> None:
    """Save the image as a PNG so it can be viewed without a DICOM viewer."""
    pixels = dataset.pixel_array.astype(np.float32)
    pixels -= pixels.min()
    if pixels.max() > 0:
        pixels = pixels / pixels.max() * 255.0
    Image.fromarray(pixels.astype(np.uint8)).save(str(path))
