"""Create a synthetic DICOM file with fake patient data for testing.

No real patient data is used anywhere in this project.
"""

from pathlib import Path

import numpy as np
import pydicom
from pydicom.dataset import Dataset, FileMetaDataset
from pydicom.uid import ExplicitVRLittleEndian, generate_uid


def make_sample(path: str | Path = "sample.dcm") -> Path:
    file_meta = FileMetaDataset()
    file_meta.MediaStorageSOPClassUID = pydicom.uid.CTImageStorage
    file_meta.MediaStorageSOPInstanceUID = generate_uid()
    file_meta.TransferSyntaxUID = ExplicitVRLittleEndian

    dataset = Dataset()
    dataset.file_meta = file_meta
    dataset.SOPClassUID = file_meta.MediaStorageSOPClassUID
    dataset.SOPInstanceUID = file_meta.MediaStorageSOPInstanceUID

    # Fake identifying data, so anonymisation has something to remove.
    dataset.PatientName = "Doe^John"
    dataset.PatientID = "123456"
    dataset.PatientBirthDate = "19900101"
    dataset.PatientSex = "M"
    dataset.InstitutionName = "Example Hospital"
    dataset.ReferringPhysicianName = "Smith^Anna"

    dataset.Modality = "CT"
    dataset.StudyDate = "20261214"
    dataset.Rows = 128
    dataset.Columns = 128
    dataset.SamplesPerPixel = 1
    dataset.PhotometricInterpretation = "MONOCHROME2"
    dataset.BitsAllocated = 16
    dataset.BitsStored = 16
    dataset.HighBit = 15
    dataset.PixelRepresentation = 0

    # A simple synthetic image: a bright circle on a dark background.
    y, x = np.ogrid[:128, :128]
    image = np.where((x - 64) ** 2 + (y - 64) ** 2 < 40**2, 800, 100)
    dataset.PixelData = image.astype(np.uint16).tobytes()

    dataset.preamble = b"\0" * 128
    path = Path(path)
    dataset.save_as(str(path), enforce_file_format=True)
    return path


if __name__ == "__main__":
    created = make_sample()
    print(f"Created {created}")
