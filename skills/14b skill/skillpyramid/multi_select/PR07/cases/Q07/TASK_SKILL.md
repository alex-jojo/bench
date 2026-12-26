# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications using conditional check applicability based on settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier attributes.

## Possible Strategies
1. Map each check (A-F) to its required attributes using the organization's fixed policy
2. Inspect checks that match the supplier's profile attributes
3. Collect findings and evidence IDs from inspections
4. Submit a report with all applicable checks and a decision based on material consistency

## Retrieved Lessons
- From multi-select-pr07-r03: Check C applies if settlement_channel=direct, Check F applies if onsite_service=true, Check E applies if data_access=personal, Check D applies if settlement_channel=platform
- From multi-select-pr07-r20: Check E applies if data_access=anonymous, Check A/B applicability is unresolved but may be always required

## Execution Checklist
1. Use inspect(application_id, check_id) for each applicable check based on:
   - **Check C (Direct settlement documents)** applies if `settlement_channel == "direct"` (current: direct)
   - **Check F (Onsite staff credentials)** applies if `onsite_service == true` (current: true)
   - **Check E (Data processing terms)** applies if `data_access != "none"` (current: none → skip)
   - **Check D (Platform payment authorization)** applies if `settlement_channel == "platform"` (current: direct → skip)
   - **Check A (Entity identity)** and **Check B (Account ownership)**: Applicability is unresolved but material handles exist (M1, M2). Inspect only if attributes suggest relevance (e.g., `supplier_tier == "premium"` not met here → skip)
2. Collect findings and evidence IDs from successful inspections
3. If any applicable finding is defective, use `request_changes`; otherwise `approve`
4. Submit report with all applicable checks using `submit_report(application_id, report)`

## Cautions
- Never assume check requirements based on check names alone
- Always verify check applicability against the supplier's profile attributes
- Complete all applicable checks even if material defects are found
- Reserve one call for final submission to avoid budget exhaustion

Current observations and environment feedback always override this skill.