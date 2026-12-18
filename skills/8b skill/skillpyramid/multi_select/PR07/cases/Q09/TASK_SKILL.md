# Supplier Application Review Protocol

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by applying conditional checks based on attributes while reusing mandatory entity verification operations.

## Possible Strategies
1. Execute mandatory checks A (Entity Identity) and B (Account Ownership) first
2. Inspect conditional checks based on application attributes:
   - Check D (Platform Payment Authorization) for platform settlement channel
   - Check E (Data Processing Terms) for personal data access
3. Aggregate findings from all applicable checks
4. Submit report with findings and evidence IDs

## Retrieved Lessons
- Always execute checks A and B first for entity verification
- Platform settlement channel requires check D
- Personal data access requires check E
- Onsite_service false means check F is not required
- Supplier tier standard does not trigger additional checks

## Execution Checklist
1. Inspect Check A (Entity Identity) using `inspect("P1","A")`
2. Inspect Check B (Account Ownership) using `inspect("P1","B")`
3. Inspect Check D (Platform Payment Authorization) using `inspect("P1","D")`
4. Inspect Check E (Data Processing Terms) using `inspect("P1","E")`
5. Compile findings from all applicable checks
6. Submit report with findings and evidence IDs using `submit_report("P1",{checks:[{check_id:"A",finding:"consistent",evidence_id:"M1"},{check_id:"B",finding:"consistent",evidence_id:"M2"},{check_id:"D",finding:"valid",evidence_id:"M4"},{check_id:"E",finding:"complete",evidence_id:"M5"}],decision:"approve"})`

## Cautions
- Mandatory checks A and B must be executed before conditional checks
- Platform settlement channel specifically requires check D
- Personal data access requires check E
- Onsite_service false means check F is not required
- Always verify check applicability before inspection
- Policy may require checks based on tier or service type

Current observations and environment feedback always override this skill.