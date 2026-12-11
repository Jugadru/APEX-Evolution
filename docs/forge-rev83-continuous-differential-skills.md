# FORGE REV8.3 — continuous differential fidelity
2026-12-11. Original synthetic fixtures; Python, Blender 5.3 RC and Godot 4.7.2. No private source or assets, production, model-weight change or merge.

## FORGE-37 — Envoltória angular contínua no domínio comum
Status: SCOPED
- Evidence: Derivadas ideais de duas receitas compactas, incluindo offset radial com normal analítica, comparadas com faces e normais nativas interpoladas. Intervalos binary64 arredondados externamente; oito representações, 2.274.432 subtriângulos no nível3. E em todas as versões auditadas certificado até atan(1/10)≈5,710593° em toda área paramétrica, faces e suaves; A tem violação positiva mesmo em atan(1/5)≈11,309932°. A REV82/83 congelado, em atan(1/20) 244989/294912 área certificada geométrica, 3269 violada, 46654 inconclusiva. E final 246102/294912, 22 violada, 48788 inconclusiva.
- Limits: Hipóteses IEEE de operações básicas e sqrt corretamente arredondadas; domínio conformante conhecido e fórmulas ideais, não BVH nem receita E histórica por diferenças finitas. Frações de área paramétrica, não física ou P95 amostrado. Inconclusivos não aprovados; nenhum gate antigo substituído.
- Reuse: Envolver produto vetorial e escalar sobre caixas de subtriângulos, testar sinal e desigualdade tangente quadrada com limites externos; separar PASS/FAIL/UNKNOWN e face/suave. Manter violações pequenas e verificar regularidade.

## FORGE-38 — Limite racional de variação da normal interpolada
Status: SCOPED
- Evidence: Gradiente afim da normal nativa não normalizada em cada triângulo computado racionalmente; menor z positivo limita derivada de normalização. Identidade das normais nos vértices comuns verificada. Para normal ideal usar M/sigma_min, com limites de Hessiana anteriores e projeção horizontal regular A sigma>=1/3, E>=4/5. Limites de Lipschitz do erro A REV3/REV83 96,821836/96,942183; E REV3/REV82/REV83 34,294100/34,312777/34,306509. Quatro testes constante, afim, descontinuidade e z inválido.
- Limits: Limite superior solto por unidade paramétrica, não valor real da derivada, variação RMS legada ou continuidade de normal geométrica descontínua. Condicionado à partição conformante e limites ideais; não certifica recuperação nem G2.
- Reuse: Preservar identidade de normais compartilhadas e rank do chart; calcular gradientes racionais de vetores interpolados e limitar normalização por norma inferior. Refinar derivadas locais antes de tentar limites úteis do erro.

## FORGE-39 — Conflito de quadratura de conectividade e robustez de três grades
Status: NEGATIVE_CONTROL
- Evidence: E 14 variantes: 25/39 flips orientados por quadratura integral/máximo angular pioraram objetivo conjunto; 12 polls restritos, raio15,625/7,8125µm. Minimax de nove razões em 65/64/63 melhora 1,081103861→1,080432443, mas soma e P95 geométrico pioram; 0/14 gates originais completos, todos distância PASS. A congelado, dois novos grids 61/67 reservados apresentam regressão geométrica em A/E. 132 testes dirigidos,19 auditorias anteriores e benchmark 25350 consultas sem diferença não temporal. Certificados posicionais ideais 40400 células zero inconclusivas; 169351 pares exatos zero inválidos e dois imports estáticos por motor.
- Limits: Quadratura quatro pontos não é objetivo contínuo certificado, reserva63 anterior agora explicitamente desenvolvimento; 61/67 novos são mesmo fixture, não avaliação independente. Não inferir ótimo, impossibilidade, equivalência visual ou segurança. Histórico nativo completo ainda bloqueado.
- Reuse: Comparar alternativas de conectividade sob os gates e limites de deslocamento originais; registrar cada métrica conflitante, congelar candidato aprovado e testar novas reservas antes de promoção. Recertificar posição e não substituir gates por novos limites.

Preserve all FORGE prior records, original REV3 and passing A REV81/82, all legacy gates, DV26/DV29 and independent visual review. No FORGE 0.2.
