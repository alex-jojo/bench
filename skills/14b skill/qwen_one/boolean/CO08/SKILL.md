

### Skill: Determine Team Ownership Based on File Path

**Instance-Specific Guidance:**

1. **Condition 1:** If the path starts with `sdk/tests/` and the directory immediately after is `payments` (i.e., `sdk/tests/payments/`), assign to `@example/payments`.  
   - *Supporting Trajectories:* H04, H17.

2. **Condition 2:** If the path contains a directory component `generated` (at any depth), assign to `@example/sdk-tooling`.  
   - *Supporting Trajectories:* H05, H08, H09, H20 (except H20, which is an exception; see below).

3. **Condition 3:** If the path is under `sdk/src/payments/` and contains `v1` (not `v2`), assign to `@example/quality`.  
   - *Supporting Trajectories:* H03, H06, H20 (conflict noted).

**Default:** If none of the above conditions apply, assign to `@example/core`.  
- *Supporting Trajectories:* H07, H18, H19.

---

### Unresolved Alternatives:
- **Generated Files in `payments` (v1):**  
  Trajectory H20 (`sdk/src/payments/v1/generated/codecs/refund_codec.ts`) conflicts with Condition 2 (assigned to `@example/sdk-tooling`) but was correctly labeled `@example/quality`. This suggests a potential exception for `generated` files in `payments` under `v1`, which may require additional rules or exceptions not yet captured.

- **Model Files in `v2`:**  
  Trajectory H14 (`sdk/src/payments/v2/custom/models/dispatch.py`) was correctly labeled `@example/payments` despite containing `models` (fact `e`), which might imply that `models` in `v2` under `payments` overrides other conditions.

---

### Summary:
Use the three conditions in order, defaulting to `@example/core` if none apply. Note exceptions for `generated` files in `payments` under `v1` and `models` in `v2` under `payments`.