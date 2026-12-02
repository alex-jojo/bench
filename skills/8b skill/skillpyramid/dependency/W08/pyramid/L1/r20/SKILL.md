---
name: dependency-w08-r20
description: |
  Handle treated core output with reuse of treat-core-production
---

### Treated Core Output Handling with Reuse

**Purpose**  
Streamline treated core output handling by reusing the `treat-core-production` skill for direct production.

**When to Use**  
Valid when the work order requires `output:treat_core` and the starting stock may or may not contain it.

**Inputs / Expected Context**  
- Starting stock may contain `output:treat_core` (optional).  
- No prerequisites required for direct production via `treat-core-production`.

**Workflow**  
1. [reuse skill: treat-core-production | when: treat_core required | provides: treat_core]  
2. Inspect available_outputs to confirm `output:treat_core` is present.  
3. If absent:  
   a. Perform `form_core` to generate `output:form_core`.  
   b. [reuse skill: treat-core-production | when: treat_core required | provides: treat_core]  
4. Submit via `finish_work_order` to complete the work order.

**Verification**  
- Confirm `output:treat_core` is in `available_outputs` post-processing.  
- Ensure no missing_processing_prerequisite errors occur.

**Constraints / Guardrails**  
- Reusing `treat-core-production` ensures single-use compliance.  
- Repeating `treat_core` when already present causes `candidate_void` failure; always inspect before processing.  
- `form_core` is only executed when `output:treat_core` is absent and prerequisites are unconfirmed.

**Output**  
- `output:treat_core` produced via `treat-core-production` or submitted directly from starting stock.
