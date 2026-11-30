# P07 training histories

Buttons with the same glyph share a transition rule. Check the clicked cell's pre-click value and observe the full board after each click. Read each question's starting board, target and click budget from its initial_observation. Submit at the goal or exhaust the recorded budget for an automatic goal check.

Layout in row order: A[g2] B[g3] C[g1] D[g3] E[g3] F[g2] G[g1] H[g2] I[g1]

## H01

Start 010011111. Goal 110011010. Budget 4.

- 010011111 click I gives 010011110.
- 010011110 click B gives 100011110.
- 100011110 click G gives 100011010.
- 100011010 click B gives 110011010.

Terminal reward 1.

## H02

Start 101010000. Goal 000000000. Budget 5.

- 101010000 click A gives 001010000.
- 001010000 click H gives 001010010.
- 001010010 click A gives 101010010.
- 101010010 click G gives 101010110.
- 101010110 click H gives 101010100.

Terminal reward 0.

## H03

Start 101001011. Goal 001110010. Budget 4.

- 101001011 click F gives 101000011.
- 101000011 click G gives 101000111.
- 101000111 click I gives 101000110.
- 101000110 click A gives 001000110.

Terminal reward 0.

## H04

Start 111000111. Goal 101100000. Budget 6.

- 111000111 click B gives 101000111.
- 101000111 click C gives 100000111.
- 100000111 click D gives 100100111.
- 100100111 click H gives 100100100.
- 100100100 click G gives 100100000.
- 100100000 click C gives 101100000.

Terminal reward 1.

## H05

Start 000111110. Goal 111100110. Budget 6.

- 000111110 click I gives 000111111.
- 000111111 click F gives 000110111.
- 000110111 click H gives 000110100.
- 000110100 click G gives 000110000.
- 000110000 click D gives 000010000.
- 000010000 click E gives 000100000.

Terminal reward 0.

## H06

Start 110011111. Goal 000001100. Budget 4.

- 110011111 click E gives 110101111.
- 110101111 click D gives 110001111.
- 110001111 click H gives 110001100.
- 110001100 click A gives 000001100.

Terminal reward 1.

## H07

Start 011000010. Goal 101111111. Budget 5.

- 011000010 click F gives 011001010.
- 011001010 click B gives 101001010.
- 101001010 click I gives 101001011.
- 101001011 click E gives 101111011.
- 101111011 click G gives 101111111.

Terminal reward 1.

## H08

Start 101000111. Goal 101010000. Budget 8.

- 101000111 click G gives 101000011.
- 101000011 click F gives 101001011.
- 101001011 click E gives 101111011.
- 101111011 click H gives 101111000.
- 101111000 click D gives 101011000.
- 101011000 click A gives 001011000.
- 001011000 click F gives 001010000.
- 001010000 click A gives 101010000.

Terminal reward 1.

## H09

Start 110010001. Goal 001111001. Budget 5.

- 110010001 click F gives 110011001.
- 110011001 click B gives 100011001.
- 100011001 click A gives 000011001.
- 000011001 click D gives 000111001.
- 000111001 click C gives 001111001.

Terminal reward 1.

## H10

Start 010011010. Goal 001111100. Budget 6.

- 010011010 click B gives 100011010.
- 100011010 click C gives 101011010.
- 101011010 click D gives 101111010.
- 101111010 click H gives 101111000.
- 101111000 click A gives 001111000.
- 001111000 click G gives 001111100.

Terminal reward 1.

## H11

Start 101110000. Goal 110100110. Budget 8.

- 101110000 click G gives 101110100.
- 101110100 click D gives 101010100.
- 101010100 click C gives 100010100.
- 100010100 click I gives 100010101.
- 100010101 click A gives 000010101.
- 000010101 click H gives 000010110.
- 000010110 click E gives 000100110.
- 000100110 click B gives 110100110.

Terminal reward 1.

## H12

Start 101101101. Goal 000010101. Budget 7.

- 101101101 click E gives 101111101.
- 101111101 click I gives 101111100.
- 101111100 click E gives 101101100.
- 101101100 click G gives 101101000.
- 101101000 click A gives 001101000.
- 001101000 click H gives 001101010.
- 001101010 click B gives 111101010.

Terminal reward 0.

## H13

Start 110100001. Goal 000011001. Budget 4.

- 110100001 click G gives 110100101.
- 110100101 click B gives 100100101.
- 100100101 click C gives 101100101.
- 101100101 click H gives 101100110.

Terminal reward 0.

## H14

Start 010000100. Goal 101001010. Budget 5.

- 010000100 click F gives 010001100.
- 010001100 click I gives 010001101.
- 010001101 click E gives 010111101.
- 010111101 click E gives 010101101.
- 010101101 click B gives 100101101.

Terminal reward 0.

## H15

Start 001010010. Goal 101101100. Budget 6.

- 001010010 click E gives 001100010.
- 001100010 click D gives 001000010.
- 001000010 click H gives 001000000.
- 001000000 click F gives 001001000.
- 001001000 click B gives 111001000.
- 111001000 click E gives 111111000.

Terminal reward 0.

## H16

Start 010010000. Goal 101010111. Budget 8.

- 010010000 click D gives 010110000.
- 010110000 click I gives 010110001.
- 010110001 click B gives 100110001.
- 100110001 click H gives 100110010.
- 100110010 click F gives 100111010.
- 100111010 click D gives 100011010.
- 100011010 click H gives 100011000.
- 100011000 click F gives 100010000.

Terminal reward 0.

## H17

Start 001011001. Goal 101000010. Budget 7.

- 001011001 click E gives 001101001.
- 001101001 click C gives 000101001.
- 000101001 click D gives 000001001.
- 000001001 click A gives 100001001.
- 100001001 click C gives 101001001.
- 101001001 click F gives 101000001.
- 101000001 click H gives 101000010.

Terminal reward 1.

## H18

Start 100110111. Goal 111101011. Budget 7.

- 100110111 click C gives 101110111.
- 101110111 click I gives 101110110.
- 101110110 click C gives 100110110.
- 100110110 click G gives 100110010.
- 100110010 click C gives 101110010.
- 101110010 click F gives 101111010.
- 101111010 click I gives 101111011.

Terminal reward 0.

## H19

Start 000001011. Goal 110101001. Budget 7.

- 000001011 click I gives 000001010.
- 000001010 click F gives 000000010.
- 000000010 click H gives 000000000.
- 000000000 click D gives 000100000.
- 000100000 click B gives 110100000.
- 110100000 click I gives 110100001.
- 110100001 click F gives 110101001.

Terminal reward 1.

## H20

Start 001011011. Goal 110101000. Budget 8.

- 001011011 click H gives 001011000.
- 001011000 click I gives 001011001.
- 001011001 click C gives 000011001.
- 000011001 click D gives 000111001.
- 000111001 click C gives 001111001.
- 001111001 click G gives 001111101.
- 001111101 click F gives 001110101.
- 001110101 click G gives 001110001.

Terminal reward 0.
