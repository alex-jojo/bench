---
name: inspect-and-validate-prerequisites
description: |
  Validate worksheet state and dependencies before executing any operation to prevent irreversible failures.
---

### Prerequisite Inspection and Validation  

**Purpose**  
This atomic skill encapsulates the concrete process of inspecting the worksheet's available outputs, verifying required prerequisites for a target operation, and ensuring the operation is only executed when all dependencies are satisfied.  

**When to Use**  
- Before executing any processing tool (`expand_*`, `index_accounts`, `map_lines`, `aggregate`)  
- When the worksheet's `available_outputs` must be inspected to confirm required prerequisites (e.g., `source_rows`, `account_index`, `dictionary_attached`)  
- To avoid voiding candidates by applying operations with missing dependencies  

**Inputs / Expected Context**  
- Current worksheet state (including `available_outputs`, `starting_stock`, and remaining work units)  
- Target operation's required prerequisites (e.g., `source_rows` for `map_lines`, `account_index` for `load_dictionary`)  

**Workflow**  
1. **Inspect the worksheet** to confirm available outputs and remaining resources.  
2. **Validate prerequisites** for the target operation (e.g., ensure `source_rows` exists before `map_lines`, `account_index` before `load_dictionary`).  
3. **Skip the operation** if any prerequisites are unmet to avoid voiding the candidate.  
4. **Proceed with the operation** only if all prerequisites are satisfied.  

**Verification**  
- Confirm that all prerequisites for the operation were explicitly validated before execution.  
- Ensure the operation is skipped or executed only when dependencies are fully met.  

**Constraints / Guardrails**  
- Operations with unmet prerequisites must be skipped to avoid voiding the candidate.  
- Redundant inspections or operations that do not contribute to the deliverable should be avoided.  

**Output**  
A worksheet state where operations are only executed when their prerequisites are satisfied, preventing irreversible failures and ensuring dependency-compliant processing.
