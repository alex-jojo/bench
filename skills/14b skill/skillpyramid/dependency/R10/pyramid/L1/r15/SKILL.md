---
name: dependency-r10-r15
description: |
  Provisional Skill: Prerequisite Validation for Mapping Operations
---

### Provisional Skill: Prerequisite Validation for Mapping Operations

**Supported Rule:**  
[reuse skill: inspect-and-validate-prerequisites | when: before executing map_lines | provides: prerequisite validation for source_rows]

**Applicability:**  
In trajectory **R15**, the agent attempted `map_lines` without confirming `source_rows` existed. The initial `available_outputs` (including starting_stock) did not list `source_rows`, and the operation failed as a result. This establishes that `map_lines` cannot proceed without `source_rows`.

**Untested Possibility:**  
It is unclear whether `source_rows` could be derived from `base_worksheet` or another untested operation. The evidence does not rule out alternative pathways to generate `source_rows`, but none were attempted here.

**Unresolved Cases:**  
- Whether `base_worksheet` implicitly contains `source_rows` (not confirmed by available_outputs).  
- If `source_rows` could be generated via an untried tool or expansion step.  

**Observations from R15:**  
- `source_rows` was explicitly missing from `available_outputs` at the time of `map_lines` execution.  
- The irreversible failure occurred because `map_lines` was applied without its prerequisite.  
- The agent had 6 work units and 6 remaining calls after `index_accounts`, but no steps were taken to resolve the missing `source_rows`.  

**Actionable Insight:**  
Future tasks must prioritize checking for prerequisites like `source_rows` before invoking operations such as `map_lines`. This avoids voiding candidates and ensures efficient use of work units.
