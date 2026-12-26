# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically review supplier applications by determining applicable checks based on attribute combinations, inspecting required materials, and submitting a decision based on findings.

## Possible Strategies
1. Identify applicable checks using attribute-based rules
2. Inspect required materials for each applicable check
3. Compile findings and evidence IDs
4. Submit a final decision (approve/request_changes) based on consistency

## Retrieved Lessons
- **supplier-application-check-applicability-rules**: 
  - Check C (Direct settlement documents) applies only if settlement_channel is "direct"
  - Check D (Platform payment authorization) applies only if settlement_channel is "platform"
  - Check E (Data processing terms) applies only if data_access is "personal"
  - Check F (Onsite staff credentials) applies only if onsite_service is true
  - Checks A and B are always required

## Execution Checklist
1. **Determine Applicable Checks** (0 calls)
   - Check A (Entity identity): Always required
   - Check B (Account ownership): Always required
   - Check D (Platform payment authorization): settlement_channel is "platform"
   - Check E (Data processing terms): data_access is "personal"

2. **Inspect Applicable Checks** (4 calls)
   - Call `inspect("P1", "A")` for Entity identity verification
   - Call `inspect("P1", "B")` for Account ownership validation
   - Call `inspect("P1", "D")` for Platform payment authorization
   - Call `inspect("P1", "E")` for Data processing terms

3. **Submit Report** (1 call)
   - Compile findings from inspections
   - Use `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`

## Cautions
- Always inspect checks even if material is defective
- Limited tool call budget requires efficient inspection order
- Some checks may require specific material handles (M1-M6)
- Final decision depends on all findings, not just the first defect

Current observations and environment feedback always override this skill.