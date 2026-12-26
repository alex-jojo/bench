---
name: prerequisite-validation-before-operation-execution
description: |
  Ensure operational prerequisites are validated via [reuse skill: inspect-and-validate-prerequisites | when: before executing any processing step | provides: prerequisite validation] to prevent irreversible failures.
---

### Prerequisite Validation Before Operation Execution  

**Purpose**  
This abstract skill delegates the concrete validation of worksheet state and dependency availability to the [reuse skill: inspect-and-validate-prerequisites | when: before executing any processing step | provides: prerequisite validation] atomic skill, ensuring operations are only executed when their prerequisites are satisfied.  

**When to Use**  
- Before executing any processing tool (`expand_*`, `index_accounts`, `map_lines`, `aggregate`)  
- When the worksheet's `available_outputs` must be inspected to confirm required prerequisites (e.g., `source_rows`, `account_index`, `dictionary_attached`)  
- To avoid voiding candidates by applying operations with missing dependencies  

**Inputs / Expected Context**  
- Current worksheet state (including `available_outputs`, `starting_stock`, and remaining work units)  
- Target deliverable's required outputs (e.g., `store_expanded`, `mapped_rows`, `account_index`)  

**Workflow**  
1. **Delegate validation** to [reuse skill: inspect-and-validate-prerequisites | when: before executing any processing step | provides: prerequisite validation] to confirm available outputs and required prerequisites.  
2. **Execute the operation** only if validation confirms dependencies are satisfied.  
3. **Publish** when the deliverable is fully met and no further processing is required.  

**Verification**  
- Confirm that [reuse skill: inspect-and-validate-prerequisites | when: before executing any processing step | provides: prerequisite validation] was used to validate prerequisites before execution.  
- Ensure the operation's output is present in `available_outputs` and matches the deliverable requirements.  

**Constraints / Guardrails**  
- Operations with unmet prerequisites must be skipped to avoid voiding the candidate.  
- Redundant inspections or operations that do not contribute to the deliverable should be avoided.  

**Output**  
A worksheet state where all operations have been executed in dependency-compliant order, and the deliverable is fully satisfied without irreversible failures.
