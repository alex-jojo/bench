---
name: CO-co09-h20
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
When a path starts with `sdk/src/payments/` or `sdk/tests/payments/` (satisfying condition **a**), the team is **@example/payments**, regardless of deeper directories like `v2`, `generated`, or `models`.  

**Supporting Evidence:**  
- Trajectory H20: Path `sdk/src/payments/v2/generated/models/refund.py` satisfies **a** (immediate `payments` directory after `sdk/src`). The incorrect submission of `@example/quality` was ruled out, confirming **@example/payments** as the correct label.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether `generated`, `v2`, or `models` directories override **a**.  
- No feedback distinguishes between `@example/sdk-tooling` or `@example/core` for paths under **a**.  

**Future Guidance:**  
Prioritize **a** (immediate `payments` directory) over deeper directories (`generated`, `v2`, etc.) when determining ownership. Use **@example/payments** unless additional rules explicitly override it.
