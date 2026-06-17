from src.validators import validate_file_extension, validate_required_text


def test_empty_input_validation_returns_error():
    assert validate_required_text("", "Candidate CV") == (
        "Candidate CV is required. Paste text or upload a supported file."
    )


def test_non_empty_input_validation_returns_none():
    assert validate_required_text("Python experience", "Candidate CV") is None


def test_file_type_validation_accepts_supported_files():
    assert validate_file_extension("cv.pdf")
    assert validate_file_extension("cv.docx")
    assert validate_file_extension("cv.txt")


def test_file_type_validation_rejects_unsupported_files():
    assert not validate_file_extension("cv.png")
