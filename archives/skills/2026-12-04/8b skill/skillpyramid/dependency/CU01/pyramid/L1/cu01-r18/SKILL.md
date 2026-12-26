---
name: dependency-cu01-cu01-r18
description: |
  Ensures runtime readiness before screen installation prerequisites
---

### Provisional Skill: Screen Installation Prerequisites  
**Supported Rules:**  
- **Dependency Rule:** Installing `screen_ready` requires prerequisite components not explicitly listed in the available outputs at the time of installation.  
- **Voidance Rule:** Attempting to install `screen_ready` without fulfilling its prerequisites permanently voids the image and ends the order.  

**Applicability:**  
This rule applies when the `screen_ready` installation fails due to missing prerequisites, as observed in the trajectory. The failure in the example confirms that prerequisites must be met before installation, but the specific components required remain unresolved.  

**Unresolved Cases:**  
- **Untested Possibility:** The exact prerequisites for `screen_ready` (e.g., `layout_ready`, `text_ready`, or others) are not determined by this single instance.  
- **Ruled Out:** The possibility that `screen_ready` can be installed independently of other components, as the failure explicitly ties the voidance to missing prerequisites.  

**Workflow**  
1. [reuse skill: runtime-installation-prerequisite | when: installing screen_ready | provides: runtime_ready]  
2. Verify `runtime_ready` is in `available_outputs` via `inspect`.  
3. Attempt to install `screen_ready` only after confirming `runtime_ready` is available.  
4. If `screen_ready` fails due to missing prerequisites, trigger voidance and end the order.  

**Verification**  
- Confirm `runtime_ready` is listed in `available_outputs` before attempting `screen_ready` installation.  
- Ensure no irreversible failures (e.g., `candidate_void`) occur during installation.  

**Constraints / Guardrails**  
- **Single-use installation**: Installing `runtime` again after `runtime_ready` is already present voids the image.  
- **Mandatory prerequisite**: Failure to install `runtime_ready` before dependent components results in voided candidates.  
- **No resource constraints**: This step consumes 1 work unit.  

**Output**  
- `runtime_ready`: Confirmed availability in `available_outputs` after successful installation.  
- `screen_ready`: Installation attempted only after runtime prerequisites are fulfilled.
