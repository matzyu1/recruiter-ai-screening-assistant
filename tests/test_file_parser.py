from io import BytesIO

from src.file_parser import extract_text_from_txt, is_supported_file


def test_extract_text_from_txt_file():
    file_obj = BytesIO("Candidate has Python and Streamlit experience.".encode("utf-8"))

    assert extract_text_from_txt(file_obj) == "Candidate has Python and Streamlit experience."


def test_is_supported_file():
    assert is_supported_file("job_description.TXT")
    assert not is_supported_file("job_description.xlsx")
