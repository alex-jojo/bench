---
name: CO-co11-h20
description: |
  **Skill:**
---

**Skill:**  
If a file path contains `generated` or `v2` directories (conditions c or d), and is not under `payments` (rule a), assign to `@example/sdk-tooling`.  

**Observations from H20:**  
- Path starts with `sdk/src/orders/` → rule a fails (not `payments`).  
- Contains `v2` and `generated` directories → conditions c/d are true.  
- Filename ends in `.ts` → condition f is false.  
- Submission of `@example/payments` was incorrect, ruling out rule a as the basis for labeling.  

**Unresolved Alternatives:**  
- No evidence yet links `orders` directory to `@example/core` or `@example/quality`.  
- Need more data to confirm if `generated`/`v2` consistently maps to `@example/sdk-tooling`.  

**Future Guidance:**  
Prioritize conditions c/d (generated/v2) over filename or deeper directory structure when rule a fails. Default to `@example/sdk-tooling` for synthetically generated code.
