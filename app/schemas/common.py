"""
Common Pydantic Schemas and Response Envelopes
"""
from datetime import datetime
from typing import Any, Generic, List, Optional, TypeVar, Literal
from pydantic import BaseModel, Field
from app.core.constants import MEDICAL_DISCLAIMER
from app.core.publication_access import (
    publication_use, noncommercial_access_denied, NONCOMMERCIAL_ACCESS_DENIED,
    NONCOMMERCIAL_ACCESS_DENIED_MESSAGE,
)

T = TypeVar("T")


class PaginationMeta(BaseModel):
    page: int = Field(..., description="Current page number (1-indexed)")
    limit: int = Field(..., description="Number of records per page")
    total_records: int = Field(..., description="Total number of matching records")
    total_pages: int = Field(..., description="Total pages available")
    has_next: bool = Field(..., description="Whether a subsequent page exists")
    has_prev: bool = Field(..., description="Whether a preceding page exists")


class ResponseWarning(BaseModel):
    code: Literal["NONCOMMERCIAL_ACCESS_DENIED"]
    message: str


def publication_warnings() -> list[ResponseWarning]:
    if noncommercial_access_denied.get():
        return [ResponseWarning(code=NONCOMMERCIAL_ACCESS_DENIED,
                                message=NONCOMMERCIAL_ACCESS_DENIED_MESSAGE)]
    return []


class MetaInfo(BaseModel):
    api_version: str = Field(default="v1", description="CancerInfo API version")
    generated_at: str = Field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    result_count: int = Field(..., description="Number of results in this response")
    disclaimer: str = Field(default=MEDICAL_DISCLAIMER)
    publication_use: Literal["COMMERCIAL", "NONCOMMERCIAL"] = Field(
        default_factory=publication_use.get, description="Effective publication scope for this request")
    warnings: list[ResponseWarning] = Field(
        default_factory=publication_warnings, description="Generic authorization feedback; empty when no warning applies")


class ErrorDetail(BaseModel):
    code: str
    message: str
    details: Optional[dict] = Field(default_factory=dict)


class ErrorResponse(BaseModel):
    error: ErrorDetail


class StandardResponse(BaseModel, Generic[T]):
    data: T
    meta: MetaInfo
    pagination: Optional[PaginationMeta] = None
