---
name: dependency-cu08-cu08-r11
description: |
  Install required output directly with text readiness prerequisite
---

### Provisional Skill: **Install Required Output Directly**

#### **Supported Rules**  
1. **Minimal Installation**: To achieve a required output (e.g., `preview_ready`), install only the component that directly produces the required output.  
   - **Applicability**: When the required output is explicitly listed (e.g., `preview_ready`), installing the corresponding tool (`install_preview`) suffices.  
   - **Observation**: In the trajectory, `preview_ready` was achieved by installing `install_preview` as the final step, with no explicit dependency on other components.  

2. **Independent Installations**: Non-required components can be installed in any order, but they are not prerequisites for the required output.  
   - **Applicability**: If the required output is achieved, other components (e.g., `runtime_ready`, `font_ready`) can be installed independently, though their installation is not mandated by the task.  
   - **Observation**: The trajectory included unnecessary steps (e.g., installing `runtime`, `font`) but still succeeded. However, the task success depends solely on the required output (`preview_ready`).  

3. **Submission Condition**: Submit the installation only when the required output is ready.  
   - **Applicability**: Submission ends the task and is valid only if all requested outputs (e.g., `preview_ready`) are completed.  
   - **Observation**: The final `submit_installation` step was valid because `preview_ready` was already produced.  

#### **Unresolved Cases**  
- **Dependency Ambiguity**: The trajectory installs unrelated components (e.g., `runtime`, `font`) before `preview`. While the task succeeded, this may suggest hidden dependencies not explicitly stated in the rules. However, the evidence does not confirm such dependencies, so they remain untested.  
- **Work Unit Cost**: Installing unnecessary components consumes work units, but the task outcome was unaffected. This implies that non-critical installations are permitted but not optimal.  

#### **Key Distinction**  
- **Valid**: Installing `preview_ready` directly achieves the goal.  
- **Invalid**: Installing redundant components (e.g., `runtime`, `font`) is not required but does not invalidate the task.  

#### **Workflow**  
1. [reuse skill: runtime-glyph-font-text-installation | when: text_ready | provides: text_ready]  
2. [reuse skill: install_preview | when: preview_ready | provides: preview_ready]  
3. [reuse skill: submit_installation | when: preview_ready | provides: task_complete]
