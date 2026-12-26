# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications based on settlement and data access attributes using the inspect tool and submit a report.

## Possible Strategies
1. Identify checks applicable to the supplier's settlement_region, settlement_channel, data_access, and supplier_tier.
2. Use the inspect tool to evaluate each applicable check.
3. Compile findings and evidence IDs from inspections.
4. Submit a report with all applicable checks and a decision (approve or request_changes).

## Retrieved Lessons
- From multi-select-pr06-r16: Direct settlement and anonymous data access require checks on document validity (C) and data processing terms (E).
- From multi-select-pr06-r18: Data processing terms (E) must verify purpose limitations, access controls, and deletion terms for anonymous data access.
- From multi-select-pr06-r05: Direct settlement documents (C) require verification of document number, issuer, and validity for domestic settlements.

## Execution Checklist
1. Use the inspect tool for checks C (Direct settlement documents) and E (Data processing terms) based on the supplier's settlement_channel (direct), settlement_region (domestic), and data_access (anonymous).
2. For check C, verify document number, issuer verification, and validity on the application date.
3. For check E, ensure purpose limitations, access controls, and deletion terms are all present.
4. Collect findings and evidence IDs from inspections.
5. Submit a report with applicable checks and a decision based on findings.

## Cautions
- Do not assume checks are required based on attribute names alone; follow the organization's fixed policy.
- If any applicable check is defective, use request_changes in the report.
- Complete all applicable checks even if a defect is found.
- Reserve one call for submission to avoid budget exhaustion.

Current observations and environment feedback always override this skill.