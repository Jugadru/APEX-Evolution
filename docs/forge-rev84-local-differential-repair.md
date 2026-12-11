# FORGE REV8.4 — local differential repair
2026-12-11. Original synthetic fixtures. Actual Python, Blender 5.3 RC, Godot 4.7.2. No private source or assets published; no production, merge or model weights changed.

## FORGE-40 — Localização angular adaptativa com proveniência de faces
Status: SCOPED
- Evidence: 24 análises em quatro peles A/E, REV3/REV83, três limites e dois campos de normais; 3.667.756 células visitadas, pesos inteiros no nível5, subdivisão somente de inconclusivos. Preservação de todas as áreas PASS/FAIL do nível3 verificada. No limite2,862405°, área inconclusiva A geométrica15,82→3,00%, E16,54→.76%, E suave .64→0%. A quatro faces extremas >11,309932° têm XYZ e IDs exatamente iguais ao REV3; duas faces adicionais incidentes em(3,3) após correção. Cinco testes novos e auditoria de área PASS.
- Limits: Área paramétrica, limites inferiores de violação e superiores de incerteza, não área física, BVH, shading ou prova geral G2. Condicionado a domínio conhecido e operações IEEE/sqrt corretamente arredondadas.
- Reuse: Manter IDs de faces e peso exato, subdividir só indecisos, comparar extremos com a referência original antes de atribuir causas à redução. Preservar violações, não converter incerteza em aprovação.

## FORGE-41 — Reversão localizada de correção com preservação da escultura
Status: SCOPED
- Evidence: Três candidatos A, todos gates originais PASS. Reverter .064062500314mm no único vértice(3,3) por chave aditiva recupera contagens extremas do REV3: área PASS/FAIL/UNKNOWN4718150/148/294 de4718592; REV83 tinha4718146/150/296. Reabertura e toggle exatos, 673 vértices antigos protegidos, todas chaves anteriores e candidatos REV81/82/83 arquivados. Grade64 PASS, nova reserva59 PASS em três métricas.
- Limits: Quatro faces extremas herdadas permanecem; P95 geométrico original piora2,811202→2,817935 embora aprovado, reservas63/61/67 continuam FAIL. Não equivale a robustez geral, alteração artística aprovada ou otimização ótima.
- Reuse: Isolar os vértices responsáveis, usar chave reversível, comparar limites intervalares e todos os gates antigos; manter reservas negativas e original, mesmo quando nova grade passa.

## FORGE-42 — Restauração seletiva de patches para recuperar variação diferencial
Status: SCOPED
- Evidence: Dez componentes triangulares E; interseção racional com duas metades de cada célula original, exigir área inteira e incidência conforme. Seis alternativas de restauração parcial, três recuperam gate de variação, 0/6 todos gates. Selecionados9 patches, +89 vértices originais/+178 triângulos, 4554 vs4608 REV3; posições existentes e chaves exatas. Variação .094166→.081920 abaixo .088942, todas cinco grades complementares passam variação e suave; geométrica ainda falha2,122759 vs2,082150. Minimax1,080432→1,025708. 140 dirigidos,19+7 auditorias,25350 consultas históricas idênticas; limites contínuos ideais1,994233125/1,858162993mm,39516 células zero inconclusivas; cena20260 tris,170594 pares exatos zero inválidos,2/2 imports estáticos por motor.
- Limits: Ranking por diferença de normais nativas em IDs comuns por triângulo adicional; prefixos não são ótimo de redução. Requer partição conhecida e chaves relativas à Basis, não remesh arbitrário, prova G2 ou segurança. Arte e histórico nativo completos não homologados.
- Reuse: Restaurar patches inteiros quando a redução causa erros diferenciais, preservar vértices e fronteiras, comparar custo e qualidade; reexecutar todos os gates, reservas, certificados e leitura nativa. Nunca promover com falha geométrica.

Preserve FORGE-01–39, original REV3 and prior gate-passing candidates; DV26/DV29, complete historical Foundation/Surface/Godot and independent art remain open. Do not confuse partial numerical success with homologation. No FORGE 0.2.
