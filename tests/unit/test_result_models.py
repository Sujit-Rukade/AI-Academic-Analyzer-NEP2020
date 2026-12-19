import json
from pathlib import Path

import pytest
from pydantic import ValidationError

from backend.app.domain.result_models import (
    CourseResult,
    ExtractionReport,
    ExtractionWarning,
    ParsedResultDocument,
)


def test_synthetic_result_document_fixture_validates() -> None:
    fixture_path = Path(__file__).parents[1] / "fixtures" / "synthetic_result_document.json"
    payload = json.loads(fixture_path.read_text(encoding="utf-8"))

    document = ParsedResultDocument.model_validate(payload)

    assert document.students[0].seat_no == "SYN001"
    assert document.students[0].courses[0].fields["TH-TOT"] == "70"
    assert not document.report.has_blocking_errors


def test_course_confidence_must_be_normalized() -> None:
    with pytest.raises(ValidationError):
        CourseResult(
            course_code="CS101",
            course_name="Synthetic Programming",
            extraction_confidence=1.01,
        )


def test_extraction_report_counts_warning_severities() -> None:
    report = ExtractionReport(
        warnings=[
            ExtractionWarning(code="MISSING_FIELD", message="Missing mark", severity="warning"),
            ExtractionWarning(code="PAGE_PARSE", message="Page failed", severity="error"),
        ]
    )

    assert report.warning_count == 1
    assert report.error_count == 1
    assert report.has_blocking_errors
