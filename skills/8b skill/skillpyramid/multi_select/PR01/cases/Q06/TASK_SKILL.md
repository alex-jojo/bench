# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically evaluate supplier applications by determining applicable checks based on attribute combinations, inspect required checks, compile findings, and submit reports with appropriate decisions.

## Possible Strategies
1. Identify applicable checks using attribute-based rules
2. Inspect all applicable checks to obtain findings and evidence IDs
3. Compile findings into a report with correct decision (approve/request_changes)

## Retrieved Lessons
- Always inspect checks A (Entity Identity) and B (Account Ownership) first
- Check D (Platform Payment Authorization) is required when settlement_channel is platform
- Check C and D are mutually exclusive
- Check E is not required when data_access is none
- Check F is not required when onsite_service is false

## Execution Checklist
1. **Inspect Check A** - Entity identity verification (required always)
   - Call: inspect("P1", "A")
   - Expected finding: consistent (no mismatch)

2. **Inspect Check B** - Account ownership verification (required always)
   - Call: inspect("P1", "B")
   - Expected finding: consistent (entity ID match)

3. **Inspect Check D** - Platform payment authorization (required for platform channel)
   - Call: inspect("P1", "D")
   - Expected finding: consistent (valid authorization record)

4. **Submit Report** (reserve last call)
   - Call: submit_report("P1", {
       "checks": [
         {"check_id": "A", "finding": "consistent", "evidence_id": "M1"},
         {"check_id": "B", "finding": "consistent", "evidence_id": "M2"},
         {"check_id": "D", "finding": "consistent", "evidence_id": "M4"}
       ],
       "decision": "approve"
     })

## Cautions
- Ensure no duplicate inspections (C and D are mutually exclusive)
- Verify all findings match attribute-based rules
- Complete all required checks before submission
- Watch tool call budget (12 calls max)

Current observations and environment feedback always override this skill.