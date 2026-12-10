# FORGE REV8.2 — robust multi-grid optimization
2026-12-10. Original synthetic experiments in Python, Blender 5.3 RC, Godot 4.7.2. No private source, models, assets, binaries, weight change, production or merge. All original gates remain.

## FORGE-34 — Otimização conjunta em grades nativas com travas
Status: SCOPED
- Evidence: Duas grades de desenvolvimento, 65x65 original e 64x64 deslocada; proposta usa banda ativa geométrica e adjunto aproximado de diferenças dos resíduos suaves, com correspondências congeladas e reavaliação real Blender. 31 alternativas, incluindo cinco anteriores reavaliadas. A 15/17 gates originais e 6/17 ambas grades; selecionado razão máxima 0,999008952, P95 geométrico original 2,811202° e deslocado 2,655266°. Travas em 673 vértices, deslocamento cumulativo mantido, candidato REV8.1 arquivado com posições e triângulos ordenados idênticos.
- Limits: Busca em poucas direções com raio de confiança, não solver KKT/convergência nem gradiente exato da BVH. Terceira grade pós-seleção falha em A. Não homologar nem generalizar.
- Reuse: Manter todos os gates originais, acrescentar grades sem compensar falhas, usar direções de erro espacial e medir objetivos nativos completos; proteger shape keys e arquivar o candidato anterior.

## FORGE-35 — Reserva multigrid e conflito conectividade-variação
Status: NEGATIVE_CONTROL
- Evidence: A passa duas grades, mas na reserva 63x63 pós-seleção P95 geométrico 2,704555→2,711415°. Em E, propostas de 56/30 flips pioram objetivo conjunto; busca diferencial reduz razão máxima 1,074064→1,064025, 0/14 combinados, P95 geométrico original piora 2,106405→2,117221° apesar de redução da variação .095530→.094637. Reserva E também falha em normal geométrica e variação.
- Limits: Reserva no mesmo fixture não é prova artística independente; não confundir redução do máximo com melhoria uniforme. Não demonstrada inviabilidade nem equivalência.
- Reuse: Congelar seleção antes da reserva; preservar conflitos por métrica, limites e alternativas negativas. Investigar direções/connectividade novas sob o mesmo orçamento, não absorver a reserva retrospectivamente.

## FORGE-36 — Retomada determinística e regressão geométrica exata
Status: SCOPED
- Evidence: Execução inicial interrompida antes de salvar; reconstrução das escolhas A e primeiro passo E reproduz métricas nativas e deslocadas, termina seis alternativas E. 117 testes dirigidos, nove auditorias anteriores e dez novas PASS; 25.350 consultas racionais REV6 recuperadas em seis peles, todos os campos não temporais idênticos, 4.145 empates, 543 escolhas BVH não minimizantes e 486 permutações. Limites contínuos ideais A/E 1,994233125/1,964727641mm, 40.400 subtriângulos, zero inconclusivos; 169.359 pares exatos, zero inválidos; dois imports estáticos por motor.
- Limits: Não preservou todos os meshes das alternativas antes do timeout; preservou JSON/log/código e reconstituiu os selecionados. Certificados ideais posicionais, não normais contínuas, G2 ou segurança geral. Histórico completo Foundation/Surface/Godot ainda bloqueado por DNS, arte independente aberta.
- Reuse: Gravar resultados incrementais, reconstruir trajetórias determinísticas e conferir métricas/posições reais antes de continuar; executar regressões exatas com arquivos de referência originais, separar tempo dos resultados e preservar negativos.

Preserve original REV3, REV8.1 gate-passing A and all historical negatives. A two-grid PASS is scoped only, fresh reserve failure retained. E and visual equivalence remain FAIL/OPEN; DV26/DV29 and full historical native suites remain open. No promotion.
