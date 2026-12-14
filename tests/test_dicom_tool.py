import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from dicom_tool import anonymise, read_dicom, summarise
from make_sample import make_sample


def test_anonymise_removes_patient_identity(tmp_path):
    sample = make_sample(tmp_path / "sample.dcm")
    dataset = read_dicom(sample)
    assert summarise(dataset)["PatientName"] == "Doe^John"

    anonymise(dataset)

    summary = summarise(dataset)
    assert summary["PatientName"] == "ANONYMOUS"
    assert summary["PatientID"] == "ANONYMOUS"
    assert dataset.InstitutionName == ""
    assert dataset.ReferringPhysicianName == ""
