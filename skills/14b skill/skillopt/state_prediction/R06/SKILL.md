

**Rule for K1 (AB):** If the inspection pair AB is *direct* (track exists), remove AB. If *indirect* (connected via other stations), add BC. If *disconnected*, add AB.

**Rule for K2 (CD):** If the inspection pair CD is *disconnected*, add DE. If *indirect* (connected via other stations), add CD. If *direct* (track exists), remove CD.

**Rule for K3 (BE):** If the inspection pair BE is *direct* (track exists), remove BE. If *indirect* (connected via other stations) or *disconnected*, add BE.

**State Transition Rule**
When applying an edit: 
1. Check if the inspection pair (from key) has a direct, indirect, or disconnected relationship
2. Apply the corresponding rule for the key
3. Modify only the target track specified by the rule (not the inspection pair itself)
