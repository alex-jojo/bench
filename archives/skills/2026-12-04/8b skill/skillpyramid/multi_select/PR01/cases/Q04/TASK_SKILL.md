# Supplier Application Review Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by determining applicable checks based on public attributes, inspecting materials, and submitting compliant reports with final decisions.

## Possible Strategies
1. Use attribute-based rules to identify applicable checks (A, B, C, E in this case)
2. Inspect materials for each applicable check in any order
3. Document findings and evidence IDs from successful inspections
4. Submit comprehensive report with final decision

## Retrieved Lessons
- Always inspect checks A and B first as they are always required
- Check C applies when settlement_channel is direct (current value: direct)
- Check E applies when data_access is personal (current value: personal)
- Check D and F are not required for this application
- Complete all applicable checks even after defects (per policy)

## Execution Checklist
1. Inspect A (Entity Identity) - Compare applicant's name with credential
2. Inspect B (Account Ownership) - Compare account owner's entity ID with applicant's
3. Inspect C (Direct Settlement Documents) - Verify document number, issuer, and validity
4. Inspect E (Data Processing Terms) - Confirm purpose limitations, access controls, and deletion terms
5. Submit Report - Include findings and evidence IDs from inspections

## Cautions
- Attribute dependencies may vary between applications
- Policy consistency must be maintained across all applications
- Tool call budget limitations require efficient check selection
- Always verify findings against material facts from inspections

Current observations and environment feedback always override this skill.