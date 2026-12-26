---
name: CO-co10-h11
description: |
  Provisional Skill for Path-to-Team Assignment with Immediate Payments Check
---

### Provisional Skill for Path-to-Team Assignment with Immediate Payments Check

**Observations from Trajectory H11:**  
- **Path:** `sdk/src/orders/v2/generated/codecs/dispatch_codec.ts`  
- **Submitted Label:** `@example/payments`  
- **Feedback:** Incorrect  

**Key Inferences:**  
1. [reuse skill: check-immediate-payments-directory | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: @example/payments] returns **false** (next directory is `orders`, not `payments`).  
2. **Condition b** (path starts with `sdk/tests/`) is **false** (starts with `sdk/src/`).  
3. **Conditions c/d** (presence of `generated` or `v2` in any directory) are **true** (`v2` and `generated` are present).  

**Team Assignment Logic:**  
- Use [reuse skill: check-immediate-payments-directory | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: @example/payments] to determine if the immediate directory is `payments`.  
- If the above check returns **@example/payments**, assign that team immediately.  
- If not, the presence of **`generated`** or **`v2`** in the path (conditions c/d) maps to **`@example/sdk-tooling`**, not `@example/payments`.  
- Files in `sdk/src/` with `generated`/`v2` are **not** owned by the payments team.  

**Unresolved Alternatives:**  
- No evidence yet distinguishes between `@example/sdk-tooling` and `@example/quality` for paths with `generated`/`v2`.  
- Requires further examples to confirm if `generated`/`v2` consistently maps to `@example/sdk-tooling`.  

**Guidance for Future Cases:**  
- If a path contains **`generated`** or **`v2`** (at any depth), prioritize **`@example/sdk-tooling`** over `@example/payments`.  
- Default to `@example/core` only if no conditions apply.  

**Example Rule (Hypothesis):**  
> If a file contains `generated` OR `v2` in its path, assign to `@example/sdk-tooling`. Otherwise, use default logic.
