---
name: dependency-w10-r02
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
When the treated core output is available (as per starting stock), the `form_core` processing is required to produce the formed core output. Inspection confirms that `form_core` completes the necessary step, and submission via `finish_work_order` is valid once the required output is achieved.  

**Observed Conditions:**  
- Starting stock includes `output:treat_core`.  
- `form_core` produces `output:form_core` when executed.  
- Inspection reports available outputs after `form_core` is completed.  
- `finish_work_order` is correctly applied upon meeting the target.  

**Tested vs. Untested:**  
- **Tested:** `form_core` is necessary when `treat_core` is present (as per starting stock).  
- **Untested:** Whether additional steps (e.g., `calibrate_bench`, `tune_unit`) are required for the final product, though the starting stock explicitly states other processing has not been performed.  

**Alternative Explanations:**  
- The trajectory does not confirm whether `treat_core` is a prerequisite for `form_core` (though the starting stock implies it is).  
- The success of `finish_work_order` could depend on other unobserved acceptance rules for the product target.  

**Rules Applied:**  
- `form_core` requires `treat_core` (implied by starting stock).  
- `finish_work_order` is valid when `form_core` is completed.  
- Inspection validates outputs and operations.
