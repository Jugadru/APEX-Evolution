# EVOLUTION — competências operacionais recuperáveis

Fonte: relatórios técnicos e código das PRs #1–3. Esta atualização somente recupera e indexa evidências históricas; não executou novos experimentos. Os status SCOPED permitem considerar reutilização no domínio validado, não aprovação automática. A referência visual e os gates do projeto de destino prevalecem. Sem promoção de produção, alteração de pesos ou publicação de assets.

### EVO-E1-CAL — Persistent dimensional calibration
- Estado: SCOPED.
- Evidência histórica: PR #1: 6/6 novos elipsoides com viés sistemático corrigidos na primeira geração, baseline 0/6; QA externo 6/6 com 12 gerações. SQLite reaberto.
- Limite: Viés constante, alvo dimensional conhecido; não é escultura livre. E0: nenhuma política aprovou a família taper inédita.
- Aplicação: Recuperar apenas correções compatíveis com família e versão; validar novamente medidas e preservar baseline.
- [Fonte fixada, PR #1](https://github.com/Jugadru/APEX-Evolution/blob/eba5713cb51cc9ea5bbdbdd42dfa90c56e8be5d5/docs/foundation.md).

### EVO-E1-MEM — Versioned experience and quarantine
- Estado: SCOPED.
- Evidência histórica: PR #1: 12/12 testes reportados de persistência, duplicatas, validação, quarentena e transferência; promoção exige treino/validação separados.
- Limite: Rótulos de split confiáveis apenas dentro do protocolo; não é ledger assinado nem aprendizagem de pesos.
- Aplicação: Registrar apenas evidências permitidas; recuperar por versão/família; rejeitar lições inconsistentes e nunca usar holdout no treino.
- [Fonte fixada, PR #1](https://github.com/Jugadru/APEX-Evolution/blob/eba5713cb51cc9ea5bbdbdd42dfa90c56e8be5d5/docs/foundation.md).

### EVO-GEO-001 — Local cubic representation selection
- Estado: SCOPED.
- Evidência histórica: PR #2: Bézier global e B-spline cúbica com dois nós simples comparadas; memória 6/6 vs baseline 3/6; transferência local 3/3. 48 malhas e 144 renders reportados.
- Limite: Famílias conhecidas, superfícies de altura e observações analíticas; 0/2 OOD. Não é superioridade universal da spline.
- Aplicação: Usar Bézier para forma cúbica global quando suficiente; avaliar B-spline para alterações locais; comparar com mesma informação.
- [Fonte fixada, PR #2](https://github.com/Jugadru/APEX-Evolution/blob/68e906cbd241fe839c89241aba38f4a0eededc97/docs/academy-02.md).

### EVO-GEO-QA — Native mesh audit with independent reference
- Estado: SCOPED.
- Evidência histórica: PR #2: auditor lê buffers nativos e testa grade, base, finitude, incidência/orientação, degeneração, volume, folga e erro de altura; 24/24 testes locais reportados.
- Limite: Auditoria especializada em malhas fechadas parametrizadas; não detecta toda auto-interseção nem certifica Class-A.
- Aplicação: Inspecionar buffers avaliados/exportados, não só parâmetros; criar oráculos específicos de topologia e função para novos objetos.
- [Fonte fixada, PR #2](https://github.com/Jugadru/APEX-Evolution/blob/68e906cbd241fe839c89241aba38f4a0eededc97/docs/academy-02.md).

### EVO-VISION-MULTI — Multiview silhouette, depth and normals
- Estado: SCOPED.
- Evidência histórica: PR #2: candidato com IoU >=0,98 nas três vistas e erro de altura 0,0364065 reprovado. PR #3: seleção inicial 5/6 por silhueta e 6/6 multimodal; no lote pós-congelamento ambas 6/6.
- Limite: Comparação retrospectiva; normais BVH são de faces, não shading suave; sem garantia de superioridade multimodal em OOD.
- Aplicação: Fixar câmeras/escala, reservar vistas, comparar silhueta, profundidade, normais e geometria; não aprovar por imagem isolada.
- [Fonte fixada, PR #3](https://github.com/Jugadru/APEX-Evolution/blob/b3094e41816ee50c1f37df05c9a3af960d5ac97f/docs/discovery-021.md).

### EVO-ADAPT-POLY — Bivariate degree selection
- Estado: SCOPED.
- Evidência histórica: PR #3: seleção de grau em bases tensoriais; família polinomial bivariada 2/2 no lote pós-congelamento, grau 5 em U e 3 em V no estudo.
- Limite: Família conhecida, parametrização de altura; não resolve superfícies dobradas XYZ nem extrapolação arbitrária.
- Aplicação: Escolher menor grau que satisfaça validação; controlar posto, condicionamento e erro denso independente.
- [Fonte fixada, PR #3](https://github.com/Jugadru/APEX-Evolution/blob/b3094e41816ee50c1f37df05c9a3af960d5ac97f/docs/discovery-021.md).

### EVO-ADAPT-KNOT — Residual-guided spline knot insertion
- Estado: SCOPED.
- Evidência histórica: PR #3: busca gulosa de nós internos em U/V por resíduos de validação; família local 2/2 no lote pós-congelamento.
- Limite: Nós limitados à grade e base cúbica, sem prova de ótimo global; não resolve família gaussiana sob gates atuais.
- Aplicação: Refinar onde há erro local, preservar continuidade e validar interiores/fronteiras; comparar contra alternativa simples.
- [Fonte fixada, PR #3](https://github.com/Jugadru/APEX-Evolution/blob/b3094e41816ee50c1f37df05c9a3af960d5ac97f/docs/discovery-021.md).

### EVO-ADAPT-HARM — Harmonic tensor basis
- Estado: SCOPED.
- Evidência histórica: PR #3: base harmônica em V reproduziu família ondulada, 2/2 no lote pós-congelamento; base harmônica em U reconstruiu dois OOD históricos pelo novo QA.
- Limite: Dois OOD históricos continuam FAIL no estimador C2 antigo; frequência predefinida e parametrização conhecida.
- Aplicação: Considerar base harmônica quando observações indicarem ondulação; medir continuidade com oráculo apropriado sem trocar gate vigente.
- [Fonte fixada, PR #3](https://github.com/Jugadru/APEX-Evolution/blob/b3094e41816ee50c1f37df05c9a3af960d5ac97f/docs/discovery-021.md).

### EVO-ADAPT-TRANSFER — Read-only post-freeze skill transfer
- Estado: SCOPED.
- Evidência histórica: PR #3: 6/6 novas amostras de famílias conhecidas vs bicúbica 0/6, 184 ajustes sem memória vs 6 com memória; SHA256 SQLite inalterado. 24 malhas, 72 renders e 460800 raios no lote fresco.
- Limite: Primeiro lote foi exposto durante refinamento, agora regressão. Novos parâmetros, não topologias inéditas; custo não inclui treino/render/QA.
- Aplicação: Congelar implementação e memória antes de testar novas sementes; abrir SQLite somente leitura; não transformar economia de ajustes em speedup integral.
- [Fonte fixada, PR #3](https://github.com/Jugadru/APEX-Evolution/blob/b3094e41816ee50c1f37df05c9a3af960d5ac97f/docs/discovery-021.md).

### EVO-C2-ORACLE — Legacy cubic continuity estimator conflict
- Estado: NEGATIVE_CONTROL.
- Evidência histórica: PR #3: estimativa histórica da referência senoidal 8,1499466; variação máxima 3,6 com tolerância de altura 1e-4; limite inferior 4,5499466 > gate 0,003. Dois casos 0/2 legacy.
- Limite: Conflito para grade e fórmula específicas; estimador complementar de grau 5 não é substituição homologada nem prova global.
- Aplicação: Preservar teste antigo e contraexemplo; validar oráculos por derivadas analíticas/precisão e exigir decisão explícita para substituição.
- [Fonte fixada, PR #3](https://github.com/Jugadru/APEX-Evolution/blob/b3094e41816ee50c1f37df05c9a3af960d5ac97f/docs/discovery-021.md).

### EVO-OOD-GAUSS — Gaussian freeform reconstruction failure
- Estado: NEGATIVE_CONTROL.
- Evidência histórica: PR #3: gaussianas 0/2 no lote inicial e 0/2 no lote pós-congelamento; IoU >=0,98 pode coexistir com falha geométrica.
- Limite: Base candidata insuficiente neste protocolo; não prova impossibilidade matemática de RBF ou spline adaptativa mais rica.
- Aplicação: Abster-se de promover; investigar RBF e refinamento localizado com novos casos independentes; manter gates.
- [Fonte fixada, PR #3](https://github.com/Jugadru/APEX-Evolution/blob/b3094e41816ee50c1f37df05c9a3af960d5ac97f/docs/discovery-021.md).

### EVO-REG-NOISE — Curvature regularization under noise
- Estado: PRELIMINARY.
- Evidência histórica: PR #3: penalização lambda=1e-4 reduziu média do erro máximo de 0,01937414 a 0,01637361 em seis casos de validação.
- Limite: Nenhum lambda atingiu 1e-4; não é reconstrução robusta homologada. Escolha depende de escala e ruído.
- Aplicação: Comparar regularização com baseline e validação separada; não suavizar detalhes intencionais nem reduzir critério.
- [Fonte fixada, PR #3](https://github.com/Jugadru/APEX-Evolution/blob/b3094e41816ee50c1f37df05c9a3af960d5ac97f/docs/discovery-021.md).
