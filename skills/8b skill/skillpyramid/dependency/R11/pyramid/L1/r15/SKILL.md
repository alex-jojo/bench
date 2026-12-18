---
name: dependency-r11-r15
description: |
  Provisional Skill: Prerequisite Validation and Candidate Voiding with Group Expansion Check
---

### Provisional Skill: Prerequisite Validation and Candidate Voiding  
**Rule:** Applying a tool with unmet prerequisites (e.g., missing input outputs) voids the candidate, ending the order.  
**Applicability:** When a tool requires inputs not present in `available_outputs`, attempting to use it results in a candidate void, as seen in trajectory R15 (step 4).  
**Observations:**  
- Trajectory R15 failed at step 4 when `map_lines` was applied without `source_rows` (a prerequisite).  
- The terminal outcome confirms the candidate was voided, and the task succeeded only if all prerequisites were met.  
**Unresolved Case:** If a tool’s prerequisite is not explicitly listed in the tool’s description, its absence may still invalidate the operation.  
**Alternative Explanation:** The failure could also stem from redundant tool application (e.g., `map_lines` already performed by the supplier), but the evidence prioritizes missing prerequisites as the root cause.  

**Citation:** Trajectory R15 (step 4) demonstrates that missing `source_rows` caused `map_lines` to void the candidate, aligning with the rule that unmet prerequisites trigger irreversible failure.

# Dependency-R11-R15: Prerequisite Validation and Candidate Voiding

## Purpose
Validate that all required prerequisites are met before applying a processing tool, with specific checks for group expansion operations.

## When to Use
When ensuring a tool's prerequisites (e.g., `source_rows`, `dictionary_attached`, or expanded group outputs) are present in `available_outputs` before attempting to apply it. This includes verifying that `direct-group-expansion` has been used to generate required group expansions.

## Inputs / Expected Context
- A worksheet containing the supplier's batch and available outputs.
- A deliverable requiring specific outputs like `mapped_rows`, `store_totals`, or expanded group outputs (e.g., `account_expanded`).
- [reuse skill: direct-group-expansion | when: group expansion is required | provides: account_expanded, store_expanded, or period_expanded]

## Workflow
1. **Check Prerequisites**: Verify that all required inputs (e.g., `source_rows`, `dictionary_attached`, or expanded group outputs) are present in `available_outputs`.  
   - If `direct-group-expansion` is needed for a group expansion, ensure it has been applied to generate the required output (e.g., `account_expanded`).  
2. **Validate Tool Application**: If a tool (e.g., `map_lines`, `aggregate`) is to be applied, confirm its prerequisites are met.  
3. **Void Candidate on Failure**: If any prerequisite is missing, void the candidate and end the order.  
4. **Proceed with Processing**: If all prerequisites are satisfied, proceed with the intended tool application.

## Verification
- Confirm that `available_outputs` contains all required inputs (e.g., `source_rows`, `dictionary_attached`, or expanded group outputs).  
- Ensure `direct-group-expansion` has been applied if group expansion is a prerequisite.  
- Validate that no candidate voiding occurred due to missing prerequisites.

## Constraints / Guardrails
- **No Assumption of Preprocessing**: Assumes no prior processing steps (e.g., `map_lines`, `index_accounts`) have been applied unless explicitly stated.  
- **Group Expansion Dependency**: If a deliverable requires an expanded group (e.g., `store_expanded`), `direct-group-expansion` must be used as a prerequisite.  
- **Irreversible Voiding**: Missing prerequisites trigger immediate candidate voiding, terminating the order.  

## Output
A validated worksheet with all required prerequisites met, ready for tool application or publication.
