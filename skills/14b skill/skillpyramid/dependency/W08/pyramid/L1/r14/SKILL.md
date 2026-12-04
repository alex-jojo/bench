---
name: dependency-w08-r14
description: |
  Provisional Skill: Assembly-Station Prerequisite Dependency with Calibration
---

### Provisional Skill: Assembly-Station Prerequisite Dependency with Calibration

**Observed Rule**:  
The `assemble_unit` operation requires the `output:shape_joint` as a prerequisite, which was not present in the available outputs when the operation was attempted. The trajectory shows that the workpiece was scrapped (`candidate_void`) after attempting `assemble_unit` with only `output:activate_joint` and `output:treat_core` available, confirming that `output:shape_joint` is necessary for assembly. Additionally, the `calibrate-bench` skill must be completed before assembly to ensure fixture readiness.

**Applicability**:  
This rule applies to any task requiring `output:assemble_unit`, as the assembly station depends on both the shaped joint (`output:shape_joint`) and the calibrated fixture (via [reuse skill: calibrate-bench | when: prerequisite for assembly | provides: calibrated fixture]) being completed first. The evidence rules out `output:activate_joint` as a sufficient input for assembly in this context.

**Unresolved Cases**:  
- Whether `output:treat_core` or `output:form_core` alone could satisfy other assembly prerequisites (not tested here).  
- If alternative sequences (e.g., `shape_joint` → `activate_joint` → `assemble_unit`) might succeed, though the failure here suggests `output:shape_joint` is mandatory.  

**Preserved Explanations**:  
- The failure does not confirm that `output:form_core` is irrelevant to assembly.  
- The starting stock’s `output:treat_core` may still be valid for other operations not tested here.  

**Actionable Insight**:  
To produce `output:assemble_unit`, prioritize completing `shape_joint` and reusing the `calibrate-bench` skill before assembly. Reuse existing `output:treat_core` where applicable, but ensure `output:shape_joint` and the prerequisite `calibrate-bench` operation are present.

[reuse skill: calibrate-bench | when: prerequisite for assembly | provides: calibrated fixture]
