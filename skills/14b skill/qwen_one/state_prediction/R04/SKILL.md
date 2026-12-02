

### Skill: Toggle Inspection Pair Track Based on Connection Status

**Rule**: When a button is pressed, the action depends on the current relationship between the inspection pair's stations:  
- **Direct**: Remove the direct track between the pair.  
- **Indirect/Disconnected**: Add a direct track between the pair.  

**Applicability**:  
- This rule consistently explains button effects in most trajectories (e.g., H01, H05, H09, H14), where pressing a button toggles the inspection pair's track based on their connection status.  
- **Exceptions**: Trajectories like H06 (K3 adds DE instead of BE) or H01's second step (K1 adds CE instead of removing AB) suggest the rule may not apply universally. These cases may involve additional, unobserved logic or errors in the data.  

**Unresolved Cases**:  
- When the inspection pair is indirect, but the button press affects a track unrelated to the pair (e.g., H01 step 2, H06 step 1).  
- When the inspection pair is disconnected, but the button press adds a track not between the pair (e.g., H06 step 1).  

**Supporting Evidence**:  
- **H01**: K1 adds AB (indirect → add), then removes AB (direct → remove).  
- **H05**: K3 removes BE (direct → remove), then adds BE (disconnected → add).  
- **H14**: K3 removes BE (direct → remove).  

**Conclusion**: The rule holds in most cases but requires further validation for exceptions. Use it as a baseline, and consider alternative logic for inconsistent outcomes.