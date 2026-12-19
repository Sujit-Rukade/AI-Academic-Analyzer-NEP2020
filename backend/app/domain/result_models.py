"""Canonical models for parsed academic result documents.

These models are the contract that the parser, persistence layer, analytics
service, and AI tools will share. They intentionally preserve uncertain source
values as strings because result PDFs use placeholders such as ``---``.
"""

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class CourseResult(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    course_code: str = Field(min_length=1)
    course_name: str = Field(min_length=1)
    course_type: str | None = None
    fields: dict[str, str] = Field(default_factory=dict)
    grade: str | None = None
    total: str | None = None
    credits: str | None = None
    source_page: int | None = Field(default=None, ge=1)
    extraction_confidence: float | None = Field(default=None, ge=0.0, le=1.0)


class StudentResult(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    seat_no: str = Field(min_length=1)
    name: str = Field(min_length=1)
    mother_name: str | None = None
    prn: str | None = None
    sgpa: str | None = None
    courses: list[CourseResult] = Field(default_factory=list)


class ExtractionWarning(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    code: str = Field(min_length=1)
    message: str = Field(min_length=1)
    severity: Literal["info", "warning", "error"] = "warning"
    page: int | None = Field(default=None, ge=1)
    seat_no: str | None = None
    course_code: str | None = None


class ExtractionReport(BaseModel):
    total_pages: int = Field(default=0, ge=0)
    students_detected: int = Field(default=0, ge=0)
    courses_detected: int = Field(default=0, ge=0)
    warnings: list[ExtractionWarning] = Field(default_factory=list)

    @property
    def warning_count(self) -> int:
        return sum(1 for warning in self.warnings if warning.severity == "warning")

    @property
    def error_count(self) -> int:
        return sum(1 for warning in self.warnings if warning.severity == "error")

    @property
    def has_blocking_errors(self) -> bool:
        return self.error_count > 0


class ParsedResultDocument(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    source_filename: str | None = None
    parser_version: str = Field(min_length=1)
    students: list[StudentResult] = Field(default_factory=list)
    report: ExtractionReport = Field(default_factory=ExtractionReport)
