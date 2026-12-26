

### Skill: Determine Team Ownership Based on Path Components

**Guidance:**
- **Core Team (@example/core):**  
  If the path starts with `sdk/tests/payments/` **and** contains either `generated` or `models` in any directory (regardless of depth), assign to `@example/core`.  
  *Supporting Trajectories:* H11, H20, H09 (correct label is core despite incorrect submission).

- **Quality Team (@example/quality):**  
  If the path starts with `sdk/tests/` **and** contains `codecs` in any directory **and** the filename ends with `.py` or `.test.ts`, assign to `@example/quality`.  
  *Supporting Trajectories:* H02, H07, H14.

- **Payments Team (@example/payments):**  
  If the path starts with `sdk/src/` **and** contains `generated` or `models` in any directory, assign to `@example/payments`.  
  *Supporting Trajectories:* H05, H13.

- **Default Team (@example/sdk-tooling):**  
  If none of the above conditions are met, assign to `@example/sdk-tooling`.  
  *Unresolved Alternatives:* Some paths (e.g., H04, H19) may fall into this default if their structure doesn't clearly align with the above rules.

**Unresolved Cases:**  
- Paths under `sdk/tests/orders/` with `models` (e.g., H03) are ambiguously labeled as `@example/payments`, but this may depend on additional context not captured by the current rules.  
- Version numbers (e.g., `v1` vs `v2`) do not consistently affect team assignment, as seen in H10 and H11.