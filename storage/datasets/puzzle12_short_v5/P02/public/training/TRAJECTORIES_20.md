# P02 training histories

Buttons with the same glyph share a transition rule. Check the clicked cell's pre-click value and observe the full board after each click. Read each question's starting board, target and click budget from its initial_observation. Submit at the goal or exhaust the recorded budget for an automatic goal check.

Layout in row order: A[g1] B[g3] C[g2] D[g2] E[g2] F[g1] G[g3] H[g1] I[g3]

## H01

Start 110111111. Goal 010000101. Budget 6.

- 110111111 click E gives 110101111.
- 110101111 click I gives 110101110.
- 110101110 click G gives 110101000.
- 110101000 click F gives 110100001.
- 110100001 click A gives 010000001.
- 010000001 click G gives 010000101.

Terminal reward 1.

## H02

Start 000110111. Goal 110101111. Budget 4.

- 000110111 click F gives 000111111.
- 000111111 click A gives 100111111.
- 100111111 click G gives 100111001.
- 100111001 click D gives 100011001.

Terminal reward 0.

## H03

Start 000010110. Goal 111100110. Budget 7.

- 000010110 click G gives 000010000.
- 000010000 click A gives 100010000.
- 100010000 click E gives 100000000.
- 100000000 click A gives 000100000.
- 000100000 click H gives 000100010.
- 000100010 click A gives 100100010.
- 100100010 click C gives 101100010.

Terminal reward 0.

## H04

Start 010000111. Goal 111010001. Budget 4.

- 010000111 click A gives 110000111.
- 110000111 click E gives 110010111.
- 110010111 click G gives 110010001.
- 110010001 click C gives 111010001.

Terminal reward 1.

## H05

Start 011001000. Goal 111110111. Budget 8.

- 011001000 click D gives 011101000.
- 011101000 click A gives 111101000.
- 111101000 click E gives 111111000.
- 111111000 click I gives 111111001.
- 111111001 click F gives 111110000.
- 111110000 click I gives 111110001.
- 111110001 click C gives 110110001.
- 110110001 click D gives 110010001.

Terminal reward 0.

## H06

Start 101000111. Goal 000100010. Budget 8.

- 101000111 click C gives 100000111.
- 100000111 click B gives 110000111.
- 110000111 click C gives 111000111.
- 111000111 click A gives 011100111.
- 011100111 click H gives 011100101.
- 011100101 click G gives 011100011.
- 011100011 click B gives 000100011.
- 000100011 click I gives 000100010.

Terminal reward 1.

## H07

Start 011000100. Goal 101010101. Budget 7.

- 011000100 click C gives 010000100.
- 010000100 click I gives 010000101.
- 010000101 click B gives 001000101.
- 001000101 click E gives 001010101.
- 001010101 click H gives 001010111.
- 001010111 click A gives 101010111.
- 101010111 click H gives 101010101.

Terminal reward 1.

## H08

Start 001100001. Goal 010000100. Budget 6.

- 001100001 click F gives 001101001.
- 001101001 click C gives 000101001.
- 000101001 click F gives 000100000.
- 000100000 click D gives 000000000.
- 000000000 click B gives 010000000.
- 010000000 click G gives 010000100.

Terminal reward 1.

## H09

Start 000010101. Goal 001000001. Budget 5.

- 000010101 click E gives 000000101.
- 000000101 click B gives 010000101.
- 010000101 click B gives 001000101.
- 001000101 click H gives 001000111.
- 001000111 click G gives 001000001.

Terminal reward 1.

## H10

Start 101110111. Goal 111000110. Budget 4.

- 101110111 click D gives 101010111.
- 101010111 click F gives 101011111.
- 101011111 click D gives 101111111.
- 101111111 click H gives 101111101.

Terminal reward 0.

## H11

Start 101001001. Goal 001110100. Budget 6.

- 101001001 click A gives 001101001.
- 001101001 click B gives 011101001.
- 011101001 click D gives 011001001.
- 011001001 click B gives 000001001.
- 000001001 click F gives 000000000.
- 000000000 click D gives 000100000.

Terminal reward 0.

## H12

Start 101011111. Goal 110100110. Budget 5.

- 101011111 click F gives 101010110.
- 101010110 click E gives 101000110.
- 101000110 click C gives 100000110.
- 100000110 click B gives 110000110.
- 110000110 click D gives 110100110.

Terminal reward 1.

## H13

Start 010101101. Goal 111001110. Budget 6.

- 010101101 click G gives 010101011.
- 010101011 click G gives 010101111.
- 010101111 click B gives 001101111.
- 001101111 click E gives 001111111.
- 001111111 click H gives 001111101.
- 001111101 click E gives 001101101.

Terminal reward 0.

## H14

Start 000010001. Goal 101010010. Budget 5.

- 000010001 click I gives 000010000.
- 000010000 click E gives 000000000.
- 000000000 click H gives 000000010.
- 000000010 click F gives 000001010.
- 000001010 click A gives 100001010.

Terminal reward 0.

## H15

Start 000000101. Goal 100111001. Budget 8.

- 000000101 click B gives 010000101.
- 010000101 click I gives 010000100.
- 010000100 click F gives 010001100.
- 010001100 click B gives 001001100.
- 001001100 click D gives 001101100.
- 001101100 click G gives 001101010.
- 001101010 click I gives 001101011.
- 001101011 click F gives 001100010.

Terminal reward 0.

## H16

Start 000111011. Goal 001101000. Budget 5.

- 000111011 click H gives 000111001.
- 000111001 click A gives 100111001.
- 100111001 click A gives 000011001.
- 000011001 click B gives 010011001.
- 010011001 click B gives 001011001.

Terminal reward 0.

## H17

Start 111010001. Goal 110100000. Budget 7.

- 111010001 click E gives 111000001.
- 111000001 click D gives 111100001.
- 111100001 click E gives 111110001.
- 111110001 click C gives 110110001.
- 110110001 click D gives 110010001.
- 110010001 click F gives 110011001.
- 110011001 click C gives 111011001.

Terminal reward 0.

## H18

Start 000001110. Goal 000010000. Budget 7.

- 000001110 click F gives 000000111.
- 000000111 click B gives 010000111.
- 010000111 click I gives 010000110.
- 010000110 click B gives 001000110.
- 001000110 click G gives 001000000.
- 001000000 click E gives 001010000.
- 001010000 click C gives 000010000.

Terminal reward 1.

## H19

Start 101001010. Goal 011101001. Budget 4.

- 101001010 click A gives 001101010.
- 001101010 click H gives 001101000.
- 001101000 click I gives 001101001.
- 001101001 click B gives 011101001.

Terminal reward 1.

## H20

Start 101010110. Goal 010111100. Budget 8.

- 101010110 click G gives 101010000.
- 101010000 click C gives 100010000.
- 100010000 click A gives 000110000.
- 000110000 click D gives 000010000.
- 000010000 click B gives 010010000.
- 010010000 click D gives 010110000.
- 010110000 click G gives 010110100.
- 010110100 click F gives 010111100.

Terminal reward 1.
