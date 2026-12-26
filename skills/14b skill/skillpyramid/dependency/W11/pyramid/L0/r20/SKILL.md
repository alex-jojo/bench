---
name: dependency-w11-r20
description: |
  Provisional Skill: **Direct Submission When Target Output Is Preloaded**
---

### Provisional Skill: **Direct Submission When Target Output Is Preloaded**

**Observations:**  
- The required output `output:treat_core` was explicitly stated to be present in the starting stock.  
- No prior processing steps (e.g., `form_core`, `treat_core`) were required to generate it.  
- The trajectory erroneously executed `form_core` (consuming 1 work unit) and attempted `treat_core` (which caused irreversible scrapping).  

**Supported Rule:**  
If the target output is already in the starting stock, **inspect** to confirm availability and use **finish_work_order** to submit immediately. No additional processing is needed.  

**Untested Possibility vs. Evidence-Ruled-Out Cases:**  
- **Untested:** Could the preloaded `output:treat_core` require validation via `inspect` before submission? (Not ruled out; inspection is still required to confirm availability.)  
- **Ruled Out:** Processing steps like `form_core` or `treat_core` are unnecessary and invalid when the target output is already present. Repeating such steps scrapps the workpiece.  

**Alternative Explanations Preserved:**  
- The initial stock’s `output:treat_core` might have been invalid, requiring reprocessing. However, this is not confirmed by the evidence.  
- The work order’s acceptance rules might implicitly require reprocessing even if the output is present, but this conflicts with the public task context’s emphasis on reusing existing outputs.  

**Actionable Guidance:**  
Prioritize inspecting preloaded outputs and submitting directly. Avoid redundant processing steps that consume resources and risk scrapping.
