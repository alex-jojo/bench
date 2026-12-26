

**Skill:**

- **If the path starts with `sdk/tests/`**, assign to `@example/quality` (Trajectories H02, H05, H07, H09, H10).  
- **If the path contains `generated` or `models` and is under `sdk/src/payments` or `sdk/tests/payments`**, assign to `@example/sdk-tooling` (Trajectories H06, H13, H19).  
- **If the path contains `generated` or `models` but is not under `payments`**, assign to `@example/core` (Trajectory H18).  
- **Otherwise, if the path is under `sdk/src/payments` or `sdk/tests/payments`**, assign to `@example/payments` (Trajectories H01, H20).  
- **Default to `@example/core`** for all other cases (e.g., `sdk/src/orders/v1/custom/codecs/dispatch_codec.py` in H15, though this may require further refinement).  

**Unresolved Alternatives:**  
- Trajectory H15 (`sdk/src/orders/v1/custom/codecs/dispatch_codec.py`) correctly labels `@example/payments` despite not meeting any of the above conditions, suggesting potential exceptions or additional rules for `codecs` directories.  
- Trajectory H08 (`sdk/src/payments/v2/generated/models/refund.py`) should be `@example/sdk-tooling` (per conditions), but this case highlights the need to prioritize `generated`/`models` over `payments` in the presence of both.