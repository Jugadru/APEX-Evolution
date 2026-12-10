# FORGE REV8.1 — constrained native optimization
2026-12-10. Original synthetic experiments in Python 3.13.5, Blender 5.3 RC, Godot 4.7.2. 117 prior directed tests and 9 separate artifact checks. No private source/geometry, model weights, merge or production.

## FORGE-31 — Busca restrita de normais nativas por banda ativa
Status: SCOPED
- Evidence: Direções de correção a partir da derivada de erro da normal de faces selecionadas por BVH na banda P90–P99, integração do resíduo de inclinação e resíduo de alta frequência. Dois raios de confiança 31,25/15,625 micrômetros, 673 vértices travados por superfície e limite acumulado preservado. A 6/12 passam todos os gates numéricos originais; selecionado P95 geométrico 2,808485° vs 2,854061°, suave .613505° vs .654400°, variação .413312 vs .414054. Métricas reproduzidas exatamente após reabrir.
- Limits: Busca direta em poucas direções, não solver KKT ou prova de ótimo. E 0/12. A piora normal geométrica na grade deslocada; não promover nem inferir robustez ou arte.
- Reuse: Separar banda ativa de percentil e pior outlier, recalcular direção com normais avaliadas, manter sinais opostos e controles, restringir região de confiança e avaliar gates nativos reais após reabrir.

## FORGE-32 — Correção localizada radial e saturação de restrições
Status: NEGATIVE_CONTROL
- Evidence: E recebeu 24 sondagens adicionais com máscaras radiais de suporte compacto em quatro bandas, mantendo correção cumulativa e travas; pior razão normalizada 1,093306 (REV8) →1,077120 (busca global) →1,074064 (localizada). P95 geométrico 2,106405° e variação .095530 ainda acima de 2,082150°/.088942; 0/36 passam tudo. Leitura A idêntica antes/depois.
- Limits: Suporte radial é prior específico do fixture E; não demonstra inviabilidade, convergência ou transferência geral. Não liberar cap nem gates para obter aprovação.
- Reuse: Congelar componente que passou, localizar correções no que falha, medir saturação e todos os critérios. Preservar tentativas negativas e explorar novas direções/conectividade sob o mesmo contrato.

## FORGE-33 — Gate amostrado recuperado não equivale a validação robusta
Status: SCOPED
- Evidence: 48 variantes dentro de 2mm amostrados, 6/48 todos os gates originais (A); 117 testes dirigidos anteriores e 9 auditorias de artefatos PASS. A escolhido melhora P95 geométrico no grid original, mas no deslocado 2,657900→2,680049°. Certificados ideais contínuos finais 40400 subtriângulos, 0 inconclusivos, limites 1,994234/1,962491mm; PL correspondente <=.426485mm. Cena 20082 tris, 169500 pares exatos, zero inválidos detectados; 2/2 imports estáticos por motor.
- Limits: Sondagem deslocada no mesmo fixture não é validação independente de família; prova posicional ideal não certifica normal contínua, G2, espessura ou arte. E ideal vs receita numérica histórica distinta. Render diferenças persistem.
- Reuse: Congelar seleção antes de sondagem complementar, preservar os grids e separar aprovação original de robustez. Repetir prova contínua, identidade dos controles, reabertura e auditoria de cena; não promover com evidência contraditória.

Preserve all FORGE-28–30 and previous evidence, all old gates, REV3 original, DV26/DV29, full historic native and independent art. No promotion. New partial numeric success is not full homologation.
