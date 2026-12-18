# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on public attributes and submit a compliant report with findings and evidence IDs.

## Possible Strategies
1. Identify applicable checks using attribute combinations
2. Inspect required materials for each applicable check
3. Compile findings and evidence IDs
4. Submit a decision based on inspection results

## Retrieved Lessons
- Use public attributes to determine check applicability with maximum two attributes per check
- Always inspect checks A (Entity Identity) and C (Direct Settlement Documents) when settlement_channel is direct
- Inspect B (Account Ownership) when settlement_region is overseas
- Inspect E (Data Processing Terms) when data_access is personal

## Execution Checklist
1. Inspect check A (Entity Identity) - Verify applicant name matches credential (material defect does not affect applicability)
2. Inspect check B (Account Ownership) - Compare account owner's entity ID with applicant's (required for overseas settlements)
3. Inspect check C (Direct Settlement Documents) - Validate document number, issuer verification, and validity (required for direct settlements)
4. Inspect check E (Data Processing Terms) - Confirm purpose limitations, access controls, and deletion terms (required for personal data access)
5. After inspecting all applicable checks, submit_report with findings and evidence IDs
6. Use approve if all applicable checks pass; otherwise, request_changes

## Cautions
- Policy may differ from surface-level expectations
- Attribute combinations determine applicability, not individual attributes
- Ensure checks are based on the fixed organizational policy
- Complete all applicable checks even if a material defect is found

Current observations and environment feedback always override this skill.