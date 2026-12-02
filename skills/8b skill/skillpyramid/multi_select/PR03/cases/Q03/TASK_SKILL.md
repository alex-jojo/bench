# Supplier Application Review Skill

This skill provides a systematic method for reviewing supplier applications based on predefined checks and attributes. The agent must adapt the process to the current observation and environment feedback.

## Purpose
Review the supplier application by applying attribute-based checks to determine applicability, gather evidence through inspect calls, and submit a decision (approve/request_changes) based on findings.

## Possible Strategies
1. Identify applicable checks using the application's attributes
2. Execute inspect calls for each applicable check
3. Compile findings and evidence IDs from inspections
4. Submit a report with all applicable checks and a decision based on findings

## Retrieved Lessons
- **Check E (Data processing terms)** applies when `data_access = "personal"` and `supplier_tier = "premium"` (confirmed in trajectory R05)
- **Check B (Account ownership)** applies when `supplier_tier = "premium"` (confirmed in trajectory R10)
- **Check F (Onsite staff credentials)** applies when `onsite_service = true` (confirmed in trajectory R11)
- **Check D (Platform payment authorization)** applies when `settlement_channel = "platform"` (confirmed in trajectory R05)
- **Check A (Entity identity)** applies for premium-tier applications (observed in multiple trajectories)

## Execution Checklist
1. **Determine Applicable Checks**:
   - Check E: `data_access = "personal"` and `supplier_tier = "premium"` ✅
   - Check B: `supplier_tier = "premium"` ✅
   - Check F: `onsite_service = true` ✅
   - Check D: `settlement_channel = "platform"` ✅
   - Check A: Premium tier application (assumed applicable) ✅
   - Check C: Not applicable (channel is platform, not direct) ❌

2. **Execute Inspect Calls** (12 tool calls available):
   - `inspect("P1", "E")` → Check data processing terms (material_handle: M5)
   - `inspect("P1", "B")` → Verify account ownership (material_handle: M2)
   - `inspect("P1", "F")` → Validate onsite staff credentials (material_handle: M6)
   - `inspect("P1", "D")` → Confirm platform payment authorization (material_handle: M4)
   - `inspect("P1", "A")` → Compare entity identity (material_handle: M1)

3. **Compile Findings**:
   - For each successful inspection, record `finding` (e.g., "consistent") and `evidence_id` (e.g., "E123")

4. **Submit Report**:
   - Include all applicable checks with findings and evidence IDs
   - Use `request_changes` if any findings are defective (e.g., "data_terms_missing")
   - Use `approve` if all findings are consistent

## Cautions
- Complete all applicable checks before submitting, even if defects are found
- Budget constraints limit inspect calls (12 available)
- Defective findings (e.g., "account_owner_mismatch") require `request_changes` decision
- Attribute dependencies may vary between applications
- Material defects do not invalidate applicability but affect the decision

Current observations and environment feedback always override this skill.