

The skill is to determine the team based on the presence of specific directory patterns and file extensions. The priority order is: 

1. **Payments**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`.  
2. **Quality**: If the path starts with `sdk/tests/`.  
3. **Sdk-Tooling**: If any directory component is `generated`, `v2`, or `models`.  
4. **Core**: If the filename ends with `.py`.  

**Unresolved Alternatives**:  
- Conflicts arise when paths like `sdk/tests/orders/...` (expected *quality*) are labeled as *payments* in feedback, suggesting possible overrides or additional rules not explicitly stated.  
- The `.py` extension mapping to *core* may not always hold, as seen in H05 (`.py` file labeled *payments*).  

**Guidance**:  
- Prioritize directory patterns over file extensions.  
- Validate against exceptions in feedback to refine rules dynamically.  

**Example**:  
- `sdk/src/payments/v2/custom/models/refund.ts` → **@example/payments** (matches condition 1).  
- `sdk/tests/orders/v1/generated/models/dispatch.test.ts` → **@example/quality** (matches condition 2).  
- `sdk/src/orders/v2/custom/models/dispatch.py` → **@example/sdk-tooling** (matches condition 3).  
- `sdk/tests/payments/v1/generated/codecs/test_refund_codec.py` → **@example/quality** (matches condition 2).  

This approach aligns with the majority of observed cases but requires further validation against edge scenarios.