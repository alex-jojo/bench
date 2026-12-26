---
name: dependency-w05-r01
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
**"Treat core directly when target is 'output:treat_core'."**  

**Observations:**  
- The work order required **output:treat_core** as the sole target.  
- The trajectory confirmed that **treat_core** (tool) directly produces the required output without needing prior steps like **form_core** or **shape_joint**.  
- **Inspect** confirmed the output was available after applying **treat_core**, and **finish_work_order** succeeded with no failures.  

**Untested possibility:**  
- Could **treat_core** require intermediate steps (e.g., **form_core** → **treat_core**) in other scenarios?  

**Evidence rules out:**  
- Dependencies like **form_core** or **shape_joint** are unnecessary here, as the target is directly achievable via **treat_core**.  
- No scrap or irreversible failure occurred during the process.  

**Alternative explanations:**  
- The success might depend on the specific tool configuration (e.g., **treat_core** is designed to accept raw stock directly).  
- Other tools (e.g., **assemble_unit**) were not needed, but this is not ruled out in general cases.  

**Applicability:**  
- Valid for work orders where the target is **output:treat_core** and no prior processing is required.  
- Preserves flexibility for cases where additional steps might be needed (e.g., if the target were a composite output).
