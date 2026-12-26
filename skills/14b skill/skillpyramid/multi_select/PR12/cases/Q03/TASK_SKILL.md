# Supplier Application Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications using predefined checks and submit a report based on findings.

## Possible Strategies
1. Map each check (A-F) to the application's attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).
2. Use the inspect function for each check to determine applicability and gather findings.
3. Submit a report with all applicable checks, their findings, and a decision.

## Retrieved Lessons
- Use material handles (M1-M6) for each check to access verification records.
- Prioritize checks based on attributes: platform settlement_channel triggers check D, personal data_access triggers check E, onsite_service triggers check F.
- Collect evidence IDs from inspections to include in the report.

## Execution Checklist
1. Inspect check D (Platform payment authorization) since settlement_channel is platform.
2. Inspect check E (Data processing terms) since data_access is personal.
3. Inspect check F (Onsite staff credentials) since onsite_service is true.
4. For each inspection, record the finding and evidence_id.
5. Submit report with applicable checks, their findings, and decision (approve if all consistent, request_changes if any defective).

## Cautions
- Do not assume checks apply based on attribute names alone.
- Ensure all applicable checks are inspected even if a defect is found.
- Use only the current application's material handles for inspections.
- Respect the 12-call budget limit, reserving one call for submission.

Current observations and environment feedback always override this skill.