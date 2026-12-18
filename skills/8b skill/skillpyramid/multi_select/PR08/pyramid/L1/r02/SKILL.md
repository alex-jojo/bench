---
name: multi-select-pr08-r02
description: |
  Supplier Application Check Applicability Rules with Shared Checks
---

# Supplier Application Check Applicability Rules

## Purpose
Determines applicable checks for supplier applications based on attributes like settlement_channel, data_access, and onsite_service. Delegates mandatory checks A and B to a shared atomic skill.

## When to Use
- When evaluating check applicability for new supplier applications
- When determining which checks to inspect based on public attributes
- When handling cases where checks C-F depend on specific conditions

## Inputs / Expected Context
- Application ID
- Settlement_region, settlement_channel, data_access, onsite_service attributes
- Applicant's name, credential name, entity ID, and account owner's entity ID (for shared checks)

## Workflow
1. **Delegate Mandatory Checks**  
   [reuse skill: always-required-checks-a-b | when: verifying entity identity or account ownership | provides: mandatory checks A and B]  
   - Inspect checks A and B using the shared skill's workflow.

2. **Check C (Direct settlement documents)**  
   - If `settlement_channel == "direct"`, inspect check C.  
   - Evidence: Reward 1 for direct channels, 0 for platform.

3. **Check D (Platform payment authorization)**  
   - If `settlement_channel == "platform"`, inspect check D.  
   - Evidence: Reward 1 for platform channels.

4. **Check E (Data processing terms)**  
   - If `data_access == "anonymous"` or `data_access == "personal"`, inspect check E.  
   - Evidence: Reward 1 for anonymous data access.

5. **Check F (Onsite staff credentials)**  
   - If `onsite_service == true`, inspect check F.  
   - Evidence: Reward 0 when onsite_service is false.

6. **Submit Report**  
   - Include findings from all inspected checks (A, B, C, D, E, F).  
   - Use `request_changes` if any findings are defective (e.g., account owner mismatch).

## Verification
- Confirm all applicable checks (A, B, C, D, E, F) are inspected.  
- Ensure shared checks A and B are delegated correctly.  
- Validate findings for consistency and material quality.

## Constraints / Guardrails
- **Mandatory Checks**: A and B are always required, independent of other attributes.  
- **Attribute Dependencies**: C-F depend on specific attributes (settlement_channel, data_access, onsite_service).  
- **No Overrides**: No attribute can override the mandatory nature of checks A and B.  

## Output
- Findings for all inspected checks with evidence IDs.  
- Decision: `approve` if all findings are valid; `request_changes` if defects exist.
