# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute dependencies, inspecting required checks, and submitting a report with findings and decision.

## Possible Strategies
1. Perform mandatory entity verification checks (A and B) first
2. Inspect conditional checks based on attribute values:
   - Check C for direct settlement channel
   - Check E for personal data access
   - Check D for platform settlement channel
   - Check F for onsite service requirement
3. Aggregate findings from all applicable checks
4. Submit report with approval or change request decision

## Retrieved Lessons
- Entity verification checks (A/B) are always required regardless of other attributes
- Direct settlement channel (C) is required when settlement_channel == "direct"
- Data processing terms (E) are required when data_access == "personal"
- Platform payment authorization (D) is required when settlement_channel == "platform"
- Onsite staff credentials (F) are required when onsite_service == true

## Execution Checklist
1. Inspect Check A (Entity identity) using application_id "P1" and material_handle "M1"
2. Inspect Check B (Account ownership) using application_id "P1" and material_handle "M2"
3. Inspect Check C (Direct settlement documents) using application_id "P1" and material_handle "M3" (required for direct channel)
4. Verify findings from all inspections:
   - Check if any findings are defective (e.g., "subject_identity_mismatch")
   - Ensure evidence IDs match material_handles
5. Submit report with all applicable checks and decision:
   - Use "approve" if all findings are consistent
   - Use "request_changes" if any findings are defective

## Cautions
- Always inspect mandatory checks (A/B) before conditional checks
- Verify attribute values match check requirements (e.g., direct channel for C)
- Ensure no duplicate inspections consume budget
- Complete all applicable checks before submission
- Premium tier applications may require additional verification for data access and settlement methods

Current observations and environment feedback always override this skill.