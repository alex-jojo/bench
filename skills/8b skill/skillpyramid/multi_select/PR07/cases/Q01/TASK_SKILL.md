# Supplier Application Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by identifying applicable checks based on attributes, inspecting materials, and submitting a report with findings and decision.

## Possible Strategies
1. Inspect mandatory checks A (Entity Identity) and B (Account Ownership) first
2. Inspect conditional checks based on attributes:
   - Check D (Platform Payment Authorization) for platform settlement channel
   - Check E (Data Processing Terms) for anonymous data access
   - Check F (Onsite Staff Credentials) for onsite service requirement
3. Aggregate findings from all applicable checks
4. Submit report with findings and evidence IDs

## Retrieved Lessons
- Always execute checks A and B first (multi-select-pr07-r19)
- Conditional checks depend on specific attributes (multi-select-pr07-r05)
- Platform payment authorization (D) applies to platform settlements (multi-select-pr07-r14)
- Data processing terms (E) apply to anonymous data access (multi-select-pr07-r05)
- Onsite staff credentials (F) apply to true onsite service (multi-select-pr07-r13)

## Execution Checklist
1. Inspect A: Entity identity - Compare applicant's name with credential
2. Inspect B: Account ownership - Compare entity ID with account owner
3. Inspect D: Platform payment authorization - Verify authorizing entity and signature
4. Inspect E: Data processing terms - Confirm purpose limitations and deletion terms
5. Inspect F: Onsite staff credentials - Validate staff credentials and employer
6. Compile findings from all applicable checks
7. Submit report with decision based on findings

## Cautions
- Mandatory checks A and B must precede conditional checks
- Attribute combinations may trigger multiple checks
- Always inspect all applicable checks before submission
- Defective findings in any check require request_changes

Current observations and environment feedback always override this skill.