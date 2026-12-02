---
name: dependency-w10-r14
description: |
  Provisional Skill: Calibrate Bench Prerequisites
---

### Provisional Skill: Calibrate Bench Prerequisites  
**Supported Rules:**  
- The `calibrate_bench` tool requires **all outputs from prior steps** (`treat_core`, `form_core`, `assemble_unit`, `activate_joint`) to be available before execution.  
- These outputs must be produced in a specific order (e.g., `treat_core` → `form_core` → `assemble_unit` → `activate_joint`) to satisfy the tool's implicit prerequisites.  

**Applicability:**  
- Valid if the work order's target explicitly requires `output:calibrate_bench` and the starting_stock does not include this output.  
- Applicable when prior steps (e.g., core treatment, assembly, joint activation) have been completed.  

**Unresolved Cases:**  
- The exact dependency chain for `calibrate_bench` is untested. The failure in the trajectory suggests that **not all prior outputs** may be sufficient, or an additional prerequisite (e.g., a specific sequence, resource, or intermediate step) is required.  
- The tool’s description does not explicitly list inputs, leaving ambiguity about whether `calibrate_bench` depends on any of the prior outputs.  

**Evidence Rules Out:**  
- The `calibrate_bench` tool does not require **external inputs** beyond those produced by the listed steps (e.g., no external materials or tools).  
- The failure was not due to resource exhaustion (work units remained at 19) or incorrect tool usage (the tool was called correctly).  

**Preserved Alternatives:**  
- The calibration bench might require a **subset** of the prior outputs (e.g., only `form_core` and `assemble_unit`).  
- The failure could stem from a **missing step** (e.g., `shape_joint` or `tune_unit`) not included in the observed trajectory.  

**Example Context:**  
In the failed trajectory, `calibrate_bench` was attempted after `assemble_unit`, `form_core`, `treat_core`, and `activate_joint` were completed. The failure indicates that **one or more of these outputs** were insufficient, or **another prerequisite** (e.g., a calibration-specific resource) was unmet. This does not establish a universal rule but highlights the need to verify dependencies in future instances.

## Workflow  
1. **[reuse skill: direct-tool-application | when: treat_core input available | provides: treat_core output]**  
   - Inspect `starting_stock` for `treat_core` input.  
   - Apply `treat_core` directly if input is present.  
   - Reinspect to confirm `output:treat_core` is available.  

2. **[reuse skill: direct-tool-application | when: form_core input available | provides: form_core output]**  
   - Inspect `starting_stock` for `form_core` input.  
   - Apply `form_core` directly if input is present.  
   - Reinspect to confirm `output:form_core` is available.  

3. **[reuse skill: direct-tool-application | when: assemble_unit input available | provides: assemble_unit output]**  
   - Inspect `starting_stock` for `assemble_unit` input.  
   - Apply `assemble_unit` directly if input is present.  
   - Reinspect to confirm `output:assemble_unit` is available.  

4. **[reuse skill: direct-tool-application | when: activate_joint input available | provides: activate_joint output]**  
   - Inspect `starting_stock` for `activate_joint` input.  
   - Apply `activate_joint` directly if input is present.  
   - Reinspect to confirm `output:activate_joint` is available.  

5. **Execute `calibrate_bench`** after all prior outputs are confirmed.  
6. **Submit** via `finish_work_order` for local targets or `deliver` for product/delivery orders.  

## Constraints / Guardrails  
- Prior steps must be completed via direct tool application if inputs are available.  
- Single-use: Repeating any tool after success scrapes the workpiece.  
- Only applicable to tools with direct outputs (e.g., `treat_core`, `form_core`, `assemble_unit`, `activate_joint`).  
- Calibration prerequisites remain unverified; failure may indicate missing steps or sequence requirements.
