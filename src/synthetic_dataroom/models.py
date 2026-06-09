"""Domain models for synthetic dataroom generation."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field


class Company(BaseModel):
    name: str
    industry: str
    founded_year: int
    headquarters: str
    description: str
    locations: list[str]


class Customer(BaseModel):
    name: str
    segment: str
    annual_revenue_millions: float
    contract_start: str
    renewal_date: str
    notes: str


class Vendor(BaseModel):
    name: str
    service: str
    annual_spend_millions: float
    renewal_date: str
    risk_level: Literal["low", "medium", "high"]
    notes: str


class Employee(BaseModel):
    name: str
    role: str
    location: str
    annual_salary: int
    start_date: str


class RevenueLine(BaseModel):
    year: int
    category: str
    revenue_millions: float


class RiskItem(BaseModel):
    id: str
    title: str
    severity: Literal["low", "medium", "high"]
    description: str
    source_documents: list[str] = Field(default_factory=list)


class Contradiction(BaseModel):
    id: str
    claim: str
    conflicting_evidence: str
    sources: list[str]
    expected_resolution: str


class GroundTruthQuestion(BaseModel):
    id: str
    question: str
    expected_answer: str
    answer_type: Literal["numeric", "factual", "contradiction", "risk", "summary"]
    required_sources: list[str]


class DataroomDataset(BaseModel):
    preset: str
    company: Company
    customers: list[Customer]
    vendors: list[Vendor]
    employees: list[Employee]
    revenue_lines: list[RevenueLine]
    risks: list[RiskItem]
    contradictions: list[Contradiction]
    ground_truth_questions: list[GroundTruthQuestion]

    def revenue_total(self, year: int) -> float:
        return round(
            sum(line.revenue_millions for line in self.revenue_lines if line.year == year),
            2,
        )

    def revenue_growth_pct(self, previous_year: int, current_year: int) -> float:
        previous = self.revenue_total(previous_year)
        current = self.revenue_total(current_year)
        return round(((current - previous) / previous) * 100, 1)
