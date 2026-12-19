from result_parser import _sanitize_subject_name, get_subject_type, should_skip_line


def test_should_skip_line_preserves_sgpa_rows() -> None:
    assert should_skip_line("SGPA : 8.50") is False


def test_should_skip_line_removes_common_pdf_artifacts() -> None:
    assert should_skip_line("COLLEGE NAME") is True
    assert should_skip_line("PAGE NO 1") is True
    assert should_skip_line("ABOUT:BLANK") is True
    assert should_skip_line("12/31/2024") is True


def test_sanitize_subject_name_removes_trailing_type_token() -> None:
    assert _sanitize_subject_name("DATA STRUCTURES THEORY") == "DATA STRUCTURES"


def test_sanitize_subject_name_removes_assessment_note_artifact() -> None:
    cleaned = _sanitize_subject_name("Compiler Design, CCE = Continuous Comprehensive Evaluation")
    assert cleaned == "Compiler Design"


def test_subject_type_classification_characterization() -> None:
    assert get_subject_type("Engineering Mathematics", "80/100", set()) == "Theory"
    assert get_subject_type("Physics Lab", "---", set()) == "Practical"
    assert get_subject_type("Database Systems", "---", {"Database Systems"}) == "Practical"
    assert get_subject_type("Universal Human Values", "---", set()) == "Skill"
