# Regras de cálculo de frete

1. **Peso:** o peso em kg deve ser maior que zero. Peso zero ou negativo é `ValueError`.
2. **Faixas de peso:**
   - até 1 kg (inclusive): R$ 10,00;
   - acima de 1 kg até 5 kg (inclusive): R$ 18,00;
   - acima de 5 kg: R$ 18,00 mais R$ 4,00 por kg excedente, proporcional à fração (5,5 kg custa R$ 2,00 a mais que 5 kg).
3. **Frete grátis:** quando o subtotal, já com o cupom aplicado, é maior ou igual a R$ 300,00.
4. **Multiplicador por região:** SUL e SUDESTE 1,00; CENTRO-OESTE 1,15; NORTE e NORDESTE 1,30. Região desconhecida é `ValueError`.
5. **Cupom:** BEMVINDO dá 10% sobre o subtotal, antes do frete. Cupom desconhecido é `ValueError`.
6. **Valores em reais** (subtotal, frete e total) são arredondados para 2 casas com arredondamento comercial: a metade sobe (0,125 vira 0,13; 0,124 vira 0,12).
