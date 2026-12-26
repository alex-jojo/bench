---
name: dependency-w12-r07
description: |
  Product-Orion Acceptance Workflow with Direct Tool Execution via Shared Atomic Skill
---

### Provisional Skill: Product-Orion Acceptance Workflow  
**Supported Rules:**  
1. **Core Formation and Treatment:** `form_core` and `treat_core` must precede `assemble_unit` to ensure the core is both shaped and treated.  
2. **Joint Activation and Calibration:** `activate_joint` and `calibrate_bench` are prerequisites for `assemble_unit` (already provided in starting stock).  
3. **Tuning as a Required Step:** `tune_unit` must be executed before final assembly to ensure functional alignment.  
4. **Submission Condition:** `finish_work_order` is valid only after all required outputs (`assemble_unit`, `form_core`, `treat_core`, `tune_unit`) are available.  

**Applicability:**  
This workflow applies to product-orion orders where the starting stock includes `activate_joint` and `calibrate_bench`, and the target requires assembly of a treated core and tuned unit.  

**Unresolved Cases:**  
- If `form_core` or `treat_core` is omitted, the workflow fails (observed in this trajectory as a critical step).  
- If `tune_unit` is skipped, the assembly may not meet quality standards (untested possibility; evidence rules out its omission here).  
- Alternative paths (e.g., using `package_unit` before assembly) are not validated but could exist under different acceptance rules.  

**Observations:**  
- The sequence `tune_unit → [reuse skill: direct-tool-execution | when: treat_core | provides: output:treat_core] → [reuse skill: direct-tool-execution | when: form_core | provides: output:form_core] → assemble_unit → finish_work_order` was successful.  
- Starting stock provided `activate_joint` and `calibrate_bench`, reducing required steps.  
- All outputs were verified via `inspect` before submission.  

**Caveats:**  
This trajectory does not establish a universal rule; success depends on the target’s acceptance criteria and starting stock.

## Workflow
1. **Execute** `tune_unit` to ensure functional alignment.  
2. **[reuse skill: direct-tool-execution | when: treat_core | provides: output:treat_core]**  
3. **[reuse skill: direct-tool-execution | when: form_core | provides: output:form_core]**  
4. **Execute** `assemble_unit` to combine treated core with other components.  
5. **Submit** using `finish_work_order` for local targets or `deliver` for product/delivery orders.  

## Inputs / Expected Context  
- Starting stock must include `activate_joint` and `calibrate_bench`.  
- `tune_unit` must be available for execution.  

## Verification  
- Confirm `treat_core` and `form_core` outputs via `inspect` after direct execution.  
- Ensure `assemble_unit` is completed and validated.  

## Constraints / Guardrails  
- Requires `tune_unit` to be executed prior to core treatment.  
- Cannot omit `form_core` or `treat_core` without workflow failure.  
- Starting stock must satisfy all tool-specific input requirements for direct execution.  

## Output  
- Final assembled unit ready for submission via `finish_work_order` or `deliver`.
