# Supplier Review Check Applicability and Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by applying checks (A–F) based on five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Submit a report with findings and decision.

## Possible Strategies
1. Identify applicable checks based on attribute dependencies.
2. Inspect each applicable check to determine findings.
3. Use findings to decide approval or request changes.

## Retrieved Lessons
- **multi-select-pr09-r14**: Checks A, B, D, E, F apply based on supplier_tier, settlement_channel, data_access, and onsite_service.
- **multi-select-pr09-r09**: Check D is applicable when settlement_channel is platform.
- **multi-select-pr09-r20**: Check E applies when data_access is personal.

## Execution Checklist
1. **Check A (Entity Identity)**: 
   - **Applicable**: supplier_tier is premium.
   - **Action**: `inspect("P1", "A")`.
   - **Expected Finding**: "consistent" (applicant name matches credential).

2. **Check B (Account Ownership)**: 
   - **Applicable**: supplier_tier is premium.
   - **Action**: `inspect("P1", "B")`.
   - **Expected Finding**: "account_owner_mismatch" (entity ID mismatch).

3. **Check D (Platform Payment Authorization)**: 
   - **Applicable**: settlement_channel is platform.
   - **Action**: `inspect("P1", "D")`.
   - **Expected Finding**: "consistent" (authorized entity matches).

4. **Check E (Data Processing Terms)**: 
   - **Applicable**: data_access is personal.
   - **Action**: `inspect("P1", "E")`.
   - **Expected Finding**: "consistent" (terms include purpose limitation, access control, deletion).

5. **Check F (Onsite Staff Credentials)**: 
   - **Applicable**: onsite_service is true.
   - **Action**: `inspect("P1", "F")`.
   - **Expected Finding**: "onsite_qualification_invalid" (qualification invalid).

## Cautions
- Only inspect checks explicitly tied to public attributes (e.g., supplier_tier, settlement_channel).
- If a check is untested, do not assume applicability without evidence.
- Submit report with all applicable checks, even if defects are found.

Current observations and environment feedback always override this skill.