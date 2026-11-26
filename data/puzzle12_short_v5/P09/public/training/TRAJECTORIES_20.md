# P09 training histories

Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1. Observe the full board after each click. Submit at the goal or exhaust the recorded budget for an automatic goal check.

Layout in row order: A[g2] B[g3] C[g2] D[g1] E[g1] F[g2] G[g3] H[g3] I[g1]

## H01

Start 011000010. Goal 010100001. Budget 8.

- 011000010 click H gives 011000000.
- 011000000 click D gives 011100000.
- 011100000 click I gives 011100001.
- 011100001 click C gives 010100001.

Terminal reward 1.

## H02

Start 011000010. Goal 010100001. Budget 8.

- 011000010 click E gives 011010000.
- 011010000 click E gives 011000000.
- 011000000 click D gives 011100000.
- 011100000 click I gives 011100001.
- 011100001 click C gives 010100001.

Terminal reward 1.

## H03

Start 011000010. Goal 010100001. Budget 8.

- 011000010 click H gives 011000000.
- 011000000 click B gives 001000000.
- 001000000 click E gives 001010000.
- 001010000 click C gives 010010000.
- 010010000 click D gives 010100000.
- 010100000 click I gives 010100001.

Terminal reward 1.

## H04

Start 011000010. Goal 010100001. Budget 8.

- 011000010 click G gives 011000110.
- 011000110 click B gives 001000110.
- 001000110 click G gives 001000010.
- 001000010 click I gives 001000011.
- 001000011 click H gives 001000001.
- 001000001 click D gives 001100001.
- 001100001 click C gives 010100001.

Terminal reward 1.

## H05

Start 011000010. Goal 010100001. Budget 8.

- 011000010 click E gives 011010000.
- 011010000 click D gives 011100000.
- 011100000 click F gives 011111000.
- 011111000 click B gives 001111000.
- 001111000 click I gives 001111001.
- 001111001 click E gives 001100001.
- 001100001 click C gives 010100001.

Terminal reward 1.

## H06

Start 011000010. Goal 010100001. Budget 8.

- 011000010 click H gives 011000000.
- 011000000 click C gives 010000000.
- 010000000 click D gives 010100000.
- 010100000 click I gives 010100001.

Terminal reward 1.

## H07

Start 011000010. Goal 010100001. Budget 8.

- 011000010 click C gives 010000010.
- 010000010 click H gives 010000000.
- 010000000 click I gives 010000001.
- 010000001 click D gives 010100001.

Terminal reward 1.

## H08

Start 011000010. Goal 010100001. Budget 8.

- 011000010 click C gives 010000010.
- 010000010 click G gives 010000110.
- 010000110 click E gives 010010100.
- 010010100 click D gives 010100000.
- 010100000 click I gives 010100001.

Terminal reward 1.

## H09

Start 011000010. Goal 010100001. Budget 8.

- 011000010 click E gives 011010000.
- 011010000 click D gives 011100000.
- 011100000 click D gives 011000000.
- 011000000 click I gives 011000001.
- 011000001 click D gives 011100001.
- 011100001 click B gives 001100001.
- 001100001 click C gives 010100001.

Terminal reward 1.

## H10

Start 011000010. Goal 010100001. Budget 8.

- 011000010 click B gives 001000010.
- 001000010 click I gives 001000011.
- 001000011 click F gives 001011011.
- 001011011 click F gives 001010011.
- 001010011 click E gives 001000001.
- 001000001 click B gives 011000001.
- 011000001 click D gives 011100001.
- 011100001 click C gives 010100001.

Terminal reward 1.

## H11

Start 011000010. Goal 010100001. Budget 4.

- 011000010 click C gives 010000010.
- 010000010 click B gives 000000010.
- 000000010 click H gives 000000000.
- 000000000 click C gives 011000000.

Terminal reward 0.

## H12

Start 011000010. Goal 010100001. Budget 5.

- 011000010 click C gives 010000010.
- 010000010 click G gives 010000110.
- 010000110 click H gives 010000100.
- 010000100 click C gives 011000100.
- 011000100 click F gives 011011100.

Terminal reward 0.

## H13

Start 011000010. Goal 010100001. Budget 6.

- 011000010 click B gives 001000010.
- 001000010 click I gives 001000011.
- 001000011 click D gives 001100011.
- 001100011 click E gives 001110001.
- 001110001 click H gives 001110011.
- 001110011 click B gives 011110011.

Terminal reward 0.

## H14

Start 011000010. Goal 010100001. Budget 7.

- 011000010 click G gives 011000110.
- 011000110 click A gives 111000110.
- 111000110 click C gives 110000110.
- 110000110 click A gives 010000110.
- 010000110 click I gives 010000111.
- 010000111 click B gives 000000111.
- 000000111 click G gives 000000011.

Terminal reward 0.

## H15

Start 011000010. Goal 010100001. Budget 8.

- 011000010 click G gives 011000110.
- 011000110 click H gives 011000100.
- 011000100 click C gives 010000100.
- 010000100 click I gives 010000101.
- 010000101 click B gives 000000101.
- 000000101 click H gives 000000111.
- 000000111 click D gives 000100011.
- 000100011 click I gives 000100010.

Terminal reward 0.

## H16

Start 011000010. Goal 010100001. Budget 4.

- 011000010 click G gives 011000110.
- 011000110 click A gives 111000110.
- 111000110 click I gives 111000111.
- 111000111 click C gives 110000111.

Terminal reward 0.

## H17

Start 011000010. Goal 010100001. Budget 5.

- 011000010 click E gives 011010000.
- 011010000 click D gives 011100000.
- 011100000 click A gives 111100000.
- 111100000 click B gives 101100000.
- 101100000 click C gives 110100000.

Terminal reward 0.

## H18

Start 011000010. Goal 010100001. Budget 6.

- 011000010 click G gives 011000110.
- 011000110 click B gives 001000110.
- 001000110 click G gives 001000010.
- 001000010 click E gives 001010000.
- 001010000 click A gives 101010000.
- 101010000 click F gives 101011000.

Terminal reward 0.

## H19

Start 011000010. Goal 010100001. Budget 7.

- 011000010 click H gives 011000000.
- 011000000 click C gives 010000000.
- 010000000 click A gives 110000000.
- 110000000 click F gives 111011000.
- 111011000 click G gives 111011100.
- 111011100 click A gives 011011100.
- 011011100 click D gives 011101000.

Terminal reward 0.

## H20

Start 011000010. Goal 010100001. Budget 8.

- 011000010 click A gives 111000010.
- 111000010 click B gives 101000010.
- 101000010 click F gives 101011010.
- 101011010 click H gives 101011000.
- 101011000 click D gives 101101000.
- 101101000 click F gives 101110000.
- 101110000 click H gives 101110010.
- 101110010 click A gives 001110010.

Terminal reward 0.
