# FORGE REV8.5 — Angular Fidelity Recovery
2026-12-11. Original synthetic fixtures, actual Python, Blender 5.3 RC and Godot 4.7.2. No private code or assets published, production, merge or model weights.

## FORGE-43 — Diagnóstico de violações angulares sob travas rígidas
Status: SCOPED
- Evidence: A REV84 preservado exatamente. No certificado de profundidade5, quatro faces extremas contribuem 53/21/21/53 unidades, total148 de4718592. Todos os três vértices de cada face satisfazem a trava histórica da borda de duas células. As posições não foram modificadas. Gates legados A PASS; novas reservas53/73 geométrico FAIL e 53 variação FAIL.
- Limits: A inviabilidade é apenas para movimentar os vértices das quatro faces sob a conectividade fixa; não prova impossibilidade de subdivisão conformante com vértices antigos preservados. Área paramétrica, receita ideal, sem G2 ou aprovação artística.
- Reuse: Localizar a falha por IDs e examinar primeiro o conjunto de graus de liberdade permitidos. Não tentar melhorar uma face protegida movimentando os seus vértices. Investigar subdivisão compatível com bordas e controles, em separado.

## FORGE-44 — Restauração quase integral não garante recuperação angular
Status: NEGATIVE_CONTROL
- Evidence: Doze blocos 2x2 elegíveis no chart E com centro já ausente e desbloqueado, nove alturas originais zero. Três blocos fixados espacialmente, restauração para4606 de4608 tris, ordem original por chart (não busca por ordem BVH). Sem reset, normais suaves e variação passam, face falha; com reversão limitada, face passa e suave falha. Reversão de9 patches: face2,076193° PASS, suave .395871 e variação .091516 FAIL. Primeira tentativa integral violou guard de .126mm, rejeitada.
- Limits: Não prova inviabilidade, nem equivalência de todos os estados das chaves ou independência de ordem da BVH. Guard acumulado relativo REV7 explícito no poll final, etapas de reversion guard de movimento local. Não ajustar gates pela proximidade numérica.
- Reuse: Comparar custo de reconstrução, alterações de posições e normais separadamente. Manter negativos quase idênticos e limites; não promover pelo número pequeno de faces removidas. Testar reversion parcial e variação nativa como restrição.

## FORGE-45 — Reversão parcial e correções nativas de escala micrométrica
Status: SCOPED
- Evidence: 24 alternativas novas E mais3 controles, nenhuma passa todos os gates. Reversion parcial .25/.5/.75/.9 e propostas joint_face/slope com3,90625/7,8125µm. Selecionado9 patches, 4554 vs4608 tris, max razão conjunta1,025708→1,010526. P95 geométrico2,122759→2,099663° ainda >2,082150; suave .346855<.395460, variação .085147<.088942, todos cinco grids complementares suave/variação PASS. Reserva53 PASS e73 geométrico FAIL. 140 dirigidos,26 anteriores+7 auditorias novas,25350 consultas idênticas,39516 células posicionais ideais zero inconclusivas,170545 pares exatos zero inválidos; 2/2 imports estáticos por motor.
- Limits: Objetivo minimax sob restrições de normais suaves e variação em seis grades, não solver global. Near-full 1,005461 rejeitado por restrições suplementares. Variação piora frente a REV84 embora passe. Sem robustez geral, arte, segurança, morphs, G2 ou suíte histórica integral.
- Reuse: Conservar o resultado diferencial já aprovado, rejeitar propostas que perdem gates de qualquer grade. Usar chaves aditivas e guard acumulado com IDs originais; reabrir e comparar estados e certificados contínuos. Registrar cada tradeoff e preservar original.

Preserve FORGE-01–42, REV3, REV81–84, prior numerical passes and negatives. Full historical native and DV26/DV29 independent art remain open. No FORGE 0.2.
