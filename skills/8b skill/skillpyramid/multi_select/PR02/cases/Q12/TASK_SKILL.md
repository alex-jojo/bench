# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute pairs, inspecting required materials, and submitting a decision based on findings.

## Possible Strategies
1. Evaluate the five public attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
2. Select applicable checks based on attribute pairs using the following rules:
   - Check F (Onsite Staff Credentials) → onsite_service == true
   - Check B (Account Ownership) → settlement_region == domestic
   - Check D (Platform Payment Authorization) → settlement_channel == platform
   - Check A (Entity Identity) → always required
3. Execute inspections and generate a final decision

## Retrieved Lessons
- **Check F (Onsite Staff Credentials)**: Required when onsite_service is true (current profile: true)
- **Check B (Account Ownership)**: Required when settlement_region is domestic (current profile: domestic)
- **Check D (Platform Payment Authorization)**: Required when settlement_channel is platform (current profile: platform)
- **Check A (Entity Identity)**: Always required (policy mandate)

## Execution Checklist
1. **Inspect Check F** (Onsite Staff Credentials):
   - Call: inspect("P1", "F")
   - Verify staff credentials validity

2. **Inspect Check B** (Account Ownership):
   - Call: inspect("P1", "B")
   - Compare account owner's entity ID with applicant's

3. **Inspect Check D** (Platform Payment Authorization):
   - Call: inspect("P1", "D")
   - Verify platform authorization records

4. **Inspect Check A** (Entity Identity):
   - Call: inspect("P1", "A")
   - Compare applicant's name with credential

5. **Submit Report**:
   - Call: submit_report("P1", {
       "checks": [
           {"check_id": "F", "finding": "...", "evidence_id": "..."},
           {"check_id": "B", "finding": "...", "evidence_id": "..."},
           {"check_id": "D", "finding": "...", "evidence_id": "..."},
           {"check_id": "A", "finding": "...", "evidence_id": "..."}
       ],
       "decision": "approve/request_changes"
   })

## Cautions
- **Tool Call Budget**: 12 calls available (reserve 1 for submission)
- **Defect Handling**: Continue inspecting all applicable checks even after finding defects
- **Unresolved Cases**: Check E (Data Processing Terms) is not applicable due to data_access: none

Current observations and environment feedback always override this skill.