---
name: CO-co08-h08
description: |
  Skill for Future Cases
---

### Skill for Future Cases

**Observation:**  
When a file path includes `generated` and `v2` directories (regardless of depth), and is under `sdk/src/` (not `sdk/tests/`), the correct team is **@example/sdk-tooling**, not @example/quality.  

**Supporting Evidence:**  
- Trajectory H08: Path `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` includes both `generated` and `v2` (conditions c and d), and is under `sdk/src/` (not `sdk/tests/`). The submission of @example/quality was incorrect, ruling out that label for this pattern.  

**Unresolved Alternatives:**  
- If the file were in `sdk/tests/` (condition b), it might map to @example/quality. However, this case does not meet that condition.  
- The presence of `orders` in the path does not override the `generated`/`v2` pattern for team assignment.  

**Instance-Specific Guidance:**  
For paths containing `generated` or `v2` (at any depth), prioritize **@example/sdk-tooling** over other labels unless explicitly contradicted by other conditions.
