---
name: CO-co03-h18
description: |
  **Skill Induction for Instance H18** (Delegates to Ordered Path Evaluation)
---

**Skill Induction for Instance H18**  
When a file path contains a directory component `models` (condition e), the team ownership is determined by delegating to the shared `ordered-path-evaluation` logic. This ensures consistent application of the structured evaluation sequence (a → b → c → d → e → f) to resolve ownership, including condition e's implications for team mapping.

**Unresolved Alternatives**:  
- The exact team for condition e (e.g., `@example/core` or `@example/quality`) is resolved through the shared evaluation logic rather than local assumptions.  
- The `@example/sdk-tooling` team is excluded when condition e applies, as enforced by the shared evaluation sequence.  

**Guidance for Future Cases**:  
- Use the `ordered-path-evaluation` skill to handle all condition-based team mappings, ensuring consistency across rules.  
- Verify that condition e is evaluated after conditions a and b, as required by the shared logic.  

**Supporting Trajectory ID**: H18.

[reuse skill: ordered-path-evaluation | when: evaluating condition e in file path | provides: team ownership determination]
