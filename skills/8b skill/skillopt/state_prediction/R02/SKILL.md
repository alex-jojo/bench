

## Button Action Rules

### K1 (AB):
- Direct (AB exists): remove AB
- Indirect (connected via other stations): remove CE
- Disconnected (no route): add AB

### K2 (CD):
- Direct (CD exists): remove CD
- Indirect (connected via other stations): remove DE
- Disconnected (no route): add CD

### K3 (BE):
- Direct (BE exists): remove BE
- Indirect (connected via other stations): remove BC or CE
- Disconnected (no route): add BE

## Rule: Relationship Classification
- **Direct**: Track exists between stations.
- **Indirect**: Stations connected via other tracks.
- **Disconnected**: No route exists between stations.

## Rule: Consistent Edit Behavior
- The same button and relationship always apply the same edit, toggling the presence of the track corresponding to the inspection pair or related tracks as defined.
