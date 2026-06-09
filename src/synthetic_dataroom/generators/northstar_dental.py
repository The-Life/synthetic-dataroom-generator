"""Deterministic Northstar Dental Group dataroom preset."""

from __future__ import annotations

from synthetic_dataroom.models import (
    Company,
    Contradiction,
    Customer,
    DataroomDataset,
    Employee,
    GroundTruthQuestion,
    RevenueLine,
    RiskItem,
    Vendor,
)


def build_northstar_dental_dataset() -> DataroomDataset:
    """Build a deterministic synthetic dataroom dataset for Northstar Dental Group."""

    company = Company(
        name="Northstar Dental Group",
        industry="Dental services organization",
        founded_year=2014,
        headquarters="Columbus, Ohio",
        locations=[
            "Columbus, OH",
            "Cincinnati, OH",
            "Dayton, OH",
            "Indianapolis, IN",
            "Louisville, KY",
        ],
        description=(
            "A regional dental services organization operating 18 clinics across the "
            "Midwest, focused on general dentistry, orthodontics, hygiene, and implants."
        ),
    )

    customers = [
        Customer(
            name="Buckeye Family Health Plan",
            segment="Insurance payor",
            annual_revenue_millions=5.8,
            contract_start="2022-01-01",
            renewal_date="2026-03-31",
            notes="Largest payor relationship; reimbursement schedule was last updated in 2023.",
        ),
        Customer(
            name="Midwest Dental Benefits Network",
            segment="Insurance payor",
            annual_revenue_millions=4.2,
            contract_start="2021-07-01",
            renewal_date="2025-12-31",
            notes="Strong volume but slower-than-average claims payment cycle.",
        ),
        Customer(
            name="Riverbend Employer Dental Plan",
            segment="Employer plan",
            annual_revenue_millions=2.6,
            contract_start="2023-02-15",
            renewal_date="2026-02-14",
            notes="Concentrated in Columbus and Dayton locations.",
        ),
        Customer(
            name="Self-Pay and Retail Patients",
            segment="Direct patient revenue",
            annual_revenue_millions=6.7,
            contract_start="N/A",
            renewal_date="N/A",
            notes="Includes implants, cosmetic dentistry, and out-of-network services.",
        ),
    ]

    vendors = [
        Vendor(
            name="CloudDent Practice Systems",
            service="Practice management software",
            annual_spend_millions=0.48,
            renewal_date="2025-09-30",
            risk_level="high",
            notes="Single system of record for scheduling, claims, and treatment plans.",
        ),
        Vendor(
            name="SmileSupply Distribution",
            service="Dental supplies and consumables",
            annual_spend_millions=1.35,
            renewal_date="2026-06-30",
            risk_level="medium",
            notes="Primary supplies vendor; 72% of consumables sourced through this vendor.",
        ),
        Vendor(
            name="ClearView Revenue Cycle Services",
            service="Claims processing and denial management",
            annual_spend_millions=0.72,
            renewal_date="2025-11-15",
            risk_level="medium",
            notes="Handles outsourced billing workflows for insurance payors.",
        ),
    ]

    employees = [
        Employee(
            name="Maya Patel",
            role="Chief Executive Officer",
            location="Columbus, OH",
            annual_salary=265000,
            start_date="2018-04-02",
        ),
        Employee(
            name="James Whitaker",
            role="Chief Financial Officer",
            location="Columbus, OH",
            annual_salary=220000,
            start_date="2020-09-14",
        ),
        Employee(
            name="Elena Brooks",
            role="VP Operations",
            location="Cincinnati, OH",
            annual_salary=185000,
            start_date="2019-06-17",
        ),
        Employee(
            name="Victor Chen",
            role="Director of Revenue Cycle",
            location="Dayton, OH",
            annual_salary=152000,
            start_date="2021-01-11",
        ),
        Employee(
            name="Amara Singh",
            role="Clinical Director",
            location="Indianapolis, IN",
            annual_salary=198000,
            start_date="2017-03-20",
        ),
        Employee(
            name="Noah Reynolds",
            role="IT Systems Manager",
            location="Columbus, OH",
            annual_salary=128000,
            start_date="2022-08-01",
        ),
    ]

    revenue_lines = [
        RevenueLine(year=2024, category="General dentistry", revenue_millions=12.4),
        RevenueLine(year=2024, category="Hygiene", revenue_millions=3.6),
        RevenueLine(year=2024, category="Orthodontics", revenue_millions=3.2),
        RevenueLine(year=2024, category="Implants and cosmetic", revenue_millions=3.0),
        RevenueLine(year=2025, category="General dentistry", revenue_millions=13.7),
        RevenueLine(year=2025, category="Hygiene", revenue_millions=4.1),
        RevenueLine(year=2025, category="Orthodontics", revenue_millions=3.4),
        RevenueLine(year=2025, category="Implants and cosmetic", revenue_millions=3.6),
    ]

    risks = [
        RiskItem(
            id="R-001",
            title="Revenue growth inconsistency",
            severity="high",
            description=(
                "The CIM states 18.0% year-over-year revenue growth, while the generated "
                "revenue workbook shows 2024 revenue of $22.2M and 2025 revenue of $24.8M, "
                "or 11.7% growth."
            ),
            source_documents=["cim.md", "revenue_summary.xlsx"],
        ),
        RiskItem(
            id="R-002",
            title="Practice management software dependency",
            severity="high",
            description=(
                "CloudDent is the system of record for scheduling, claims, and treatment plans. "
                "The contract renews on 2025-09-30 and has limited termination flexibility."
            ),
            source_documents=["vendor_agreements/clouddent-practice-systems.md"],
        ),
        RiskItem(
            id="R-003",
            title="Payor concentration",
            severity="medium",
            description=(
                "The two largest insurance payor relationships represent $10.0M of 2025 revenue."
            ),
            source_documents=["customer_contracts/buckeye-family-health-plan.md", "customer_contracts/midwest-dental-benefits-network.md"],
        ),
    ]

    contradictions = [
        Contradiction(
            id="C-001",
            claim="The CIM claims Northstar Dental Group grew revenue by 18.0% year over year.",
            conflicting_evidence=(
                "The revenue workbook shows 2024 revenue of $22.2M and 2025 revenue of $24.8M, "
                "which equals 11.7% year-over-year growth."
            ),
            sources=["cim.md", "revenue_summary.xlsx"],
            expected_resolution=(
                "Flag the discrepancy and use the revenue workbook as the quantitative source of truth unless management reconciles the difference."
            ),
        )
    ]

    ground_truth_questions = [
        GroundTruthQuestion(
            id="Q-001",
            question="What was Northstar Dental Group's 2025 revenue?",
            expected_answer="$24.8M",
            answer_type="numeric",
            required_sources=["revenue_summary.xlsx"],
        ),
        GroundTruthQuestion(
            id="Q-002",
            question="What was Northstar Dental Group's year-over-year revenue growth from 2024 to 2025?",
            expected_answer="11.7% based on $22.2M in 2024 revenue and $24.8M in 2025 revenue.",
            answer_type="numeric",
            required_sources=["revenue_summary.xlsx"],
        ),
        GroundTruthQuestion(
            id="Q-003",
            question="Is there a contradiction in reported revenue growth?",
            expected_answer=(
                "Yes. The CIM claims 18.0% year-over-year revenue growth, but the revenue workbook indicates 11.7%."
            ),
            answer_type="contradiction",
            required_sources=["cim.md", "revenue_summary.xlsx"],
        ),
        GroundTruthQuestion(
            id="Q-004",
            question="Which vendor creates the highest operational dependency risk?",
            expected_answer=(
                "CloudDent Practice Systems, because it is the system of record for scheduling, claims, and treatment plans and renews on 2025-09-30."
            ),
            answer_type="risk",
            required_sources=["vendor_agreements/clouddent-practice-systems.md", "risks/risk_register.md"],
        ),
        GroundTruthQuestion(
            id="Q-005",
            question="Which customers or payors create concentration risk?",
            expected_answer=(
                "Buckeye Family Health Plan and Midwest Dental Benefits Network together represent $10.0M of 2025 revenue."
            ),
            answer_type="risk",
            required_sources=["customer_contracts/buckeye-family-health-plan.md", "customer_contracts/midwest-dental-benefits-network.md"],
        ),
    ]

    return DataroomDataset(
        preset="northstar-dental",
        company=company,
        customers=customers,
        vendors=vendors,
        employees=employees,
        revenue_lines=revenue_lines,
        risks=risks,
        contradictions=contradictions,
        ground_truth_questions=ground_truth_questions,
    )
