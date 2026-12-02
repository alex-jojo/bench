# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review using attribute-based check applicability and compliant report submission

## Possible Strategies
1. Identify applicable checks based on attribute combinations
2. Execute inspect calls for applicable checks
3. Compile findings and evidence IDs
4. Submit report with final decision

## Retrieved Lessons
- Use settlement_channel to determine C/D applicability
- Apply F when onsite_service is true
- Check E only when data_access is personal
- Always inspect A/B but with tier-dependent outcomes
- Complete all applicable checks regardless of findings

## Execution Checklist
1. **Check D (Platform Payment Authorization)**  
   - Inspect using `inspect("P1", "D")` with material handle M4  
   - Verify authorizing entity and signature verification (check_id: D, evidence_id: M4)

2. **Check F (Onsite Staff Credentials)**  
   - Inspect using `inspect("P1", "F")` with material handle M6  
   - Confirm staff employer and credential validity (check_id: F, evidence_id: M6)

3. **Submit Report**  
   - Call `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`  
   - Include findings from D and F inspections

## Cautions
- Limited to 12 tool calls including submission
- Assume platform channel requires check D
- Onsite service requires check F
- Data access "none" excludes check E
- Standard tier may affect A/B applicability

Current observations and environment feedback always override this skill.