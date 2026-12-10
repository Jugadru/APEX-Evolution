# FORGE REV7 — differential optimization and continuous certificates
2026-12-10. Original synthetic fixtures, Python 3.13.5, Blender 5.3 RC f78a5e153839, Godot 4.7.2. 97 prior +12 new directed tests, 109 distinct; prior three independent intersection oracles rerun without disagreement. 0/6 full reduction gates pass, source retained. No private code, models or binaries published, no production, merge or weights.

## FORGE-24 — Troca de diagonais e correção interna reversível
Status: NEGATIVE_CONTROL
- Evidence: 76/90 trocas de diagonais em duas peles sintéticas, somente pares de triângulos convexos orientados; deslocamento vertical restrito com chave adicional, máximo nativo .062503 mm e 673 vértices protegidos por variante. Seis variantes, todas dentro dos 2 mm amostrados; A flip/híbrido recuperam P95 suave .638655/.651461° contra .654400° original, mas 0/6 passam todos os gates. Seis verificações nativas de reabertura confirmam controles existentes e reversibilidade.
- Limits: Objetivos locais de normal geométrica e média não são as métricas globais do motor; falha não prova inviabilidade. Nenhuma equivalência visual ou aprovação. Não generalizar preservação de atributos/drivers.
- Reuse: Proteger limites e landmarks, testar convexidade e orientação antes de trocar diagonal, usar chave aditiva limitada em vez de alterar controles antigos; avaliar normais reais, variação diferencial e todos os gates.

## FORGE-25 — Certificação racional por sobreposição de triangulações
Status: SCOPED
- Evidence: Em domínio comum conhecido e partições conformantes, recortar triângulos com racionais, checar áreas de cobertura de ambos os lados e comparar diferença afim em cada vértice da sobreposição. Seis candidatos: máximos correspondentes <=.401916 mm em relação à malha de referência; controle negativo de quatro vértices não coplanares com diagonal diferente possui distância máxima .5 em unidades do fixture.
- Limits: Não é distância de Hausdorff mínima exata, superfície analítica, prova de cobertura de UV arbitrárias ou colisão. Requer partições já válidas e correspondência conhecida.
- Reuse: Preservar IDs do domínio e coordenadas representadas; medir diferenças continuamente entre amostras, não inferir geometria igual de vértices iguais. Usar limite de correspondência como limite superior bidirecional.

## FORGE-26 — Limite contínuo de erro via Hessiana e intervalos racionais
Status: SCOPED
- Evidence: Para duas receitas compactas ideais conhecidas, limites de Hessiana vetorial/Lipschitz de jacobiano 34811/1200 e 136228800/5764801 no chart. Envolver valores nos vértices com intervalos racionais e raiz inteira; resto de interpolação M diam²/6; subdividir adaptativamente. 77384 subtriângulos certificados em quatro malhas nativas (duas referências e dois candidatos), zero inconclusivos, limites máximos 1.994234/1.333943/1.980699 mm, todos <=2mm.
- Limits: Para fórmulas ideais e coordenadas nativas armazenadas; normal de offset exata difere de implementação histórica por diferenças finitas, cujo gate amostrado foi mantido. Não certifica G2, curvatura de malha, folga global ou superfícies arbitrárias.
- Reuse: Derivar limite de derivada com hipóteses, usar aritmética intervalar externa para discrepância nos vértices e resto de Taylor sobre cada triângulo; separar prova contínua da métrica amostrada, rejeitar inconclusivos.

## FORGE-27 — Isolamento explícito de cena no exportador GLB
Status: SCOPED
- Evidence: Duas tentativas de exportação de candidatos estáticos selecionados incluíram um objeto de outra cena (12 triângulos extras), mesmo após criar cena descartável. Restringir seleção e cena ativa eliminou a regressão. 2/2 GLBs importados em Blender e Godot 4.7.2, 9180/4376 triângulos e zero índices inválidos/posições não finitas no teste Godot.
- Limits: Verificação estática de contagem/índices/posições finitas; não preservação de morphs, PBR/UV/LOD, equivalência visual ou regressão nativa histórica integral.
- Reuse: Isolar cena, configurar escopo explícito do exportador, validar todos os meshes e contagens após reimportação. Falha do manifesto de entrada deve encerrar o teste explicitamente.

Continuous bound derivation: for a compact radial quintic w(t), |w''|, |w'/t|<=6, |w'''|<=60 and |w''-w'/t|/t<=60; hence radial Hessian norm <=6/r^2, third tensor <=240/r^3 a.e. For the two known ideal recipes, use the amplitude/radius sums and the first/second derivative bounds of normalization of a vector of norm >=1. With valid Lipschitz-Jacobian bound M, barycentric Taylor remainder is <=M/2 sum_i lambda_i||u_i-u||² <=M diam²/6. Enclose vertex discrepancy, subdivide with exact rational parameter/PL coordinates, report unresolved rather than promote. Proof scope depends on recipe/partition and cannot be applied blindly. Retain DV26/DV29, legacy normal metrics, historical full native regression and all prior negative controls.
