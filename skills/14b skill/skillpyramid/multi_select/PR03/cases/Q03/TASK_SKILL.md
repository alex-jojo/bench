# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications using conditional checks based on profile attributes (data_access, onsite_service, settlement_channel, etc.) and submit a structured report.

## Possible Strategies
1. Map each check (A-F) to the supplier's profile attributes using the organization's fixed policy.
2. Execute inspections for applicable checks using the inspect function.
3. Aggregate findings and evidence IDs from inspections.
4. Submit a report with all applicable checks and a decision (approve/request_changes) based on findings.

## Retrieved Lessons
- **multi-select-pr03-r19**: Keywords like "access," "data," "platform," and "onsite" indicate checks E (data_access=personal), D (settlement_channel=platform), and F (onsite_service=true) are applicable.
- **multi-select-pr03-r17**: Check applicability depends on Boolean functions of attributes (e.g., check D applies when settlement_channel=platform).
- **multi-select-pr03-r14**: Profile attributes like "domestic" and "premium" may influence check relevance, though no direct mapping is provided.

## Execution Checklist
1. Use the `inspect` function for checks D, E, and F, as they align with the current profile:
   - **D (Platform payment authorization)**: settlement_channel is "platform".
   - **E (Data processing terms)**: data_access is "personal".
   - **F (Onsite staff credentials)**: onsite_service is "true".
2. For each inspection, record the `finding` and `evidence_id` from the tool response.
3. If any finding is "defective" (e.g., "platform_authorization_invalid"), set the decision to "request_changes".
4. Submit the report using `submit_report` with all applicable checks and the final decision.

## Cautions
- Do not assume check applicability based on check names; strictly follow attribute-based conditions.
- Ensure all inspections are completed before submission to avoid incomplete reports.
- Use the exact `check_id` and `application_id` values provided in the environment.

Current observations and environment feedback always override this skill.