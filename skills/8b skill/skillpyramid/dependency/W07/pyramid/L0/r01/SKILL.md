---
name: dependency-w07-r01
description: |
  Provisional Skill: Direct Tool Invocation for Standalone Outputs
---

### Provisional Skill: Direct Tool Invocation for Standalone Outputs

**Supported Rules:**  
If the target output is a direct tool's output (e.g., `output:treat_core`) and is not present in the starting stock, invoke the corresponding tool (`treat_core`) immediately. This bypasses intermediate steps when no dependencies exist.  

**Applicability:**  
Valid when the required output is a terminal process with no prerequisite tools listed in the starting stock. For example, if `treat_core` does not depend on `form_core` or `calibrate_bench` in this instance, direct invocation succeeds.  

**Unresolved Cases:**  
- **Dependencies:** If the target output requires intermediate steps (e.g., `treat_core` needing `form_core`), this rule fails. The evidence does not confirm whether such dependencies exist in other scenarios.  
- **Resource Constraints:** The rule assumes sufficient work units (e.g., 24 in this case). If resources are insufficient, direct invocation may fail.  

**Observations:**  
- The trajectory confirms that `treat_core` produced the required output without prerequisites.  
- Inspection after processing validated the output, and submission succeeded.  
- No alternative paths (e.g., calibration or assembly) were used, ruling out their necessity for this specific target.  

**Alternative Explanations:**  
- The absence of starting stock might have forced direct invocation, but other workflows (e.g., `form_core → treat_core`) could also exist.  
- The tool’s design may inherently require no dependencies, making this a universal rule for similar standalone outputs.  

**Caveat:**  
This skill is provisional and applies only to cases matching the observed conditions. It does not generalize to workflows with hidden dependencies or resource limitations.
