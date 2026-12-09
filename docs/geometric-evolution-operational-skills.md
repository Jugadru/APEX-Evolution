# Geometric Evolution Lab — memória operacional GE01–GE03D

2026-12-09. Recuperação de competências das sessões GE01–GE03D, não um novo experimento, treinamento de pesos ou aprovação de produção. Seis ZIPs reabertos, CRC integral PASS e SHA-256 de todas as 1481 entradas dos manifestos de nível superior conferido (contagem por arquivo/nível, não objetos únicos). READMEs e procedimentos recuperados. Os 82 testes Python e 52 verificações Blender são resultados históricos da GE03D; não reexecutados nesta catalogação. Não publicar arquivos de assets, dados de referência, malhas, renders ou binários privados. Os ZIPs originais permanecem no ambiente do projeto. Usar somente fontes autorizadas.

## Checkpoints
| Versão | Arquivo local | SHA-256 | Manifesto conferido |
|---|---|---|---:|
| GE01 0.1 | APEX_Geometric_Evolution_Lab_0.1.zip | 81cc2cbcf1974c138fb31f0327eba19813f9b660933c555c88bacad8002061c7 | 307/307 |
| GE02 0.2 | APEX_Geometric_Evolution_Lab_GE02_0.2.zip | 40cf8ba0d3d7b38292e5e08582a703dddd937d2259300d10c839f932f8b51714 | 692/692 |
| GE03 0.3 | APEX_Geometric_Evolution_Lab_GE03_0.3.zip | b7380a34ecd075b1d1b3fbae8c5146de9c821220bf5446abdeef4973ac73495b | 58/58 |
| GE03B 0.3B | APEX_Geometric_Evolution_Lab_GE03B_0.3B.zip | 6fb89ddf7890c98d90ad234cd970217f1a849a0fd02a14251cb38388f476b0f4 | 178/178 |
| GE03C 0.3C | APEX_Geometric_Evolution_Lab_GE03C_0.3C.zip | 074252ca51912e585fb8872644dda94eb6b2fb5ed1ff8b00c594871dca76402f | 170/170 |
| GE03D 0.3D | APEX_Geometric_Evolution_Lab_GE03D_0.3D.zip | ff3544ee466e947d19530fd79818f941ec0d5b664cc4136d28a61d7d3c910160 | 76/76 |

## Cartões recuperáveis
### GE-OPS-01 — Exploração geométrica Pareto
- Estado: SCOPED.
- Evidência histórica: GE01: 80 buscas, 5760 avaliações, 210/210 OBJ auditados; 561 candidatos rejeitados, 366 Pareto reprovados na validação reservada.
- Limite/contraexemplo: Fixtures sintéticos; arquivo inicial de diversidade passivo; intenção roteirizada, não humana. Não inferir criatividade de contagem de células.
- Reutilização: Manter objetivos separados de fidelidade, normais, regularidade, landmarks, erro de tesselação e custo; restrições físicas primeiro. GE01 lab.py, geometry.py, protocol.json.

### GE-OPS-02 — Seleção de arquitetura e inicialização
- Estado: NEGATIVE_CONTROL.
- Evidência histórica: GE02: 168 buscas, 12096 avaliações, 484 OBJ auditados. Com início aleatório, RMSE reservado mediano: reconstrução .004419342, NSGA-II .007685531, CMA .022052720, aleatório .023520057. NSGA-II melhora seed inicial de treino em 6/16 buscas warm.
- Limite/contraexemplo: Operadores adaptados, não conformidade canônica; CMA com orçamento pequeno; reconstrução acessa ajuste inverso; não é comparação pura de otimizadores.
- Reutilização: Começar por reconstrução inversa; avaliar contribuição além da população inicial. Fixar orçamento, seeds, splits, controles aleatórios; preservar alternativas. GE02 evolution.py, cold_start.py, analyze.py.

### GE-OPS-03 — Retomada verificável de evolução
- Estado: SCOPED.
- Evidência histórica: GE01/02: escrita atômica, checksum, fingerprint de código/configuração, RNG, população, genealogia e arquivo; testes de corrupção e retomada determinística.
- Limite/contraexemplo: Não protege contra falha física; tempo por invocação não é limite global entre sessões; alguns checkpoints posteriores usam assert e exigem Python sem -O.
- Reutilização: Recuperar última geração completa, validar fingerprint e orçamento, preservar dados falhos; nunca repetir busca completa sem verificar ledger. GE02 recover.py, test_evolution.py.

### GE-OPS-04 — Escolha de representação e orçamento de controles
- Estado: SCOPED.
- Evidência histórica: GE03B: 5 famílias com 36 controles XYZ independentes, 267 amostras. NURBS RMSE .010114 na elevação; híbrida .010936 na crista. Nenhuma vencedora universal.
- Limite/contraexemplo: Pesos fixos nesse ensaio; SubD regular e B-spline compartilham espaço funcional; não é malha irregular geral.
- Reutilização: Comparar complexidade efetiva, não só quantidade bruta de pontos. Preferir menor modelo adequado; preservar fronteiras e graus de liberdade. GE03 surface.py, GE03B network.py, hybrid.py.

### GE-OPS-05 — Junções com continuidade de curvatura
- Estado: SCOPED.
- Evidência histórica: GE03: 3/3 junções C2 em referência ruidosa passam; 0/3 nos modos independentes, C0 e C1. GE03B: 32 interfaces, máximo operador de forma 1.427e-14, 1152 genomas dentro de G2 amostrado.
- Limite/contraexemplo: C2 de charts regulares e compatíveis é suficiente; não garante injetividade nem G2 arbitrário. A restrição pode piorar fidelidade.
- Reutilização: Comparar posição, normais e operador de forma ambiente; impor jatos por espaço nulo ou construção compatível. Gates históricos G0 1e-6, G1 .05°, G2 .005 normalizados. GE03 seam_challenge.py, GE03B hybrid.py.

### GE-OPS-06 — Correspondência de costuras não lineares e B-rep
- Estado: SCOPED.
- Evidência histórica: GE03C: v=t+.35t(1-t), erro de pareamento ingênuo ~.089; corrigido G2 ~2.05e-16. GE03D: 2 patches com termos cúbicos distintos e jatos comuns, 1 aresta costurada, G2 1.579e-13 em 201 posições.
- Limite/contraexemplo: Correspondência conhecida, fronteiras compatíveis por construção; não é solver para redes arbitrárias independentes.
- Reutilização: Resolver correspondência de parâmetros antes de derivar, verificar jatos no espaço físico, contar arestas livres/compartilhadas. GE03C robust.py, GE03D brep_lab.py.

### GE-OPS-07 — Tesselação local conformante
- Estado: SCOPED.
- Evidência histórica: GE03B: 10 exercícios, 83417 vs 614400 triângulos do refinamento uniforme de controle; erro local máximo amostrado .00066138, 10/10 auditorias de domínio e importações.
- Limite/contraexemplo: Controle uniforme não ótimo; garantia amostrada; UV paramétrico não é UV2 de produção. GE03 por eixos venceu 10 e perdeu 10.
- Reutilização: Refinar arestas com IDs compartilhados e templates conformantes; auditar incidência, cobertura, sobreposição, winding, erro independente e custo; escolher uniforme se mais econômico. GE03B local_tess.py, audit.py.

### GE-OPS-08 — Recortes racionais e limite conservador
- Estado: SCOPED.
- Evidência histórica: GE03C: 152/152 avaliações racionais da elipse com resíduo zero. GE03D: 2 loops simples separados, 446 segmentos, 64321 triângulos, limite .000999196 <= .001. Primeira tentativa: limite .043036, inconclusiva.
- Limite/contraexemplo: Prova para curvas positivas e domínios específicos; não é booleano de curvas arbitrárias, nem certificação de arredondamento fim a fim. Caso matemático distinto da malha OCCT.
- Reutilização: Usar subdivisão homogênea de Bézier, fecho convexo, limite de distância ao segmento e Hessiana. Preservar falhas e orçamento 150k, 7 refinamentos. GE03C robust.py, GE03D trim_certificate.py.

### GE-OPS-09 — Certificação suficiente de injetividade
- Estado: SCOPED.
- Evidência histórica: GE03C: chart racional vetorial com limite ||DR||inf .0816<1; deformação forte 10.2 inconclusiva. GE03D: certificado 17/180<1 para chart específico.
- Limite/contraexemplo: Projeção F=I+R em domínio convexo, hipóteses de regularidade; condição suficiente, não necessária; não cobre toda superfície ou malha float.
- Reutilização: Verificar hipóteses e limites racionais de derivadas; classificar falha da condição como inconclusiva, não como prova de colisão. GE03C vector_certificate.py.

### GE-OPS-10 — Auditoria exata de triângulos
- Estado: SCOPED.
- Evidência histórica: GE03C: 14915 pares candidatos em duas malhas SubD de nível 2; GE03D: 44896 pares em cinco malhas selecionadas, zero contatos impróprios. Contraexemplos de cruzamento, coplanaridade, contato não indexado e degeneração.
- Limite/contraexemplo: Predicado exato para coordenadas armazenadas; não certifica superfície limite ou todos os candidatos, nem malhas densas não auditadas.
- Reutilização: AABB + predicados racionais, distinguir contato topológico legítimo; orçamento esgotado = INCONCLUSIVE. GE03C intersections.py, GE03D audit_d.py.

### GE-OPS-11 — Preenchimento C2 de polos locais
- Estado: SCOPED.
- Evidência histórica: GE03D: 24 reconstruções em valências 5/6, jatos iguais por construção, mediana RMSE global .00779752 vs setores .01797735. Limite triangular Bernstein reduz pior resolução exigida 1976856→114264; 4 malhas materializadas.
- Limite/contraexemplo: Charts de altura regulares sobre polígonos convexos, fronteiras externas livres, não Gregory canônico nem G2 geral de Catmull-Clark. Só 4/24 malhas densas materializadas.
- Reutilização: Usar jato comum e funções locais que anulam até segunda ordem nas fronteiras; testar polinômio global como baseline; derivar limite de Hessiana na base triangular. GE03D cap_lab.py, cap_cert_mesh.py.

### GE-OPS-12 — Construção CAD nativa e oráculos
- Estado: SCOPED.
- Evidência histórica: GE03D OCP 7.9.3.1: face racional com 2 recortes internos, 1129 triângulos, validade B-rep; 2 booleanos de furos com erro de volume <=3.34e-16 vs tolerância 1e-9.
- Limite/contraexemplo: BRepCheck é tolerância do kernel, não prova matemática universal. O certificado de recorte separado não certifica a triangulação OCCT.
- Reutilização: Construir curvas sobre superfície, checar validade e incidências, comparar volume/área com oráculos analíticos quando disponíveis; exportar B-rep separadamente da malha. GE03D brep_lab.py.

### GE-OPS-13 — Reflexos, normais e crítica de reconstrução
- Estado: NEGATIVE_CONTROL.
- Evidência histórica: GE03B: discrepância máxima normal interpolada/analítica 21.84° e 14.79°; normais analíticas melhoram parte dos reflexos. GE03D: supervisão extra de normais piorou RMSE de posição/reflexo nas duas regiões digitais.
- Limite/contraexemplo: Referências facetadas reamostradas, não verdade metrológica. Renders CPU e comparação visual não são aprovação humana. Pesos de supervisão específicos.
- Reutilização: Separar erro da forma, da tesselação e das normais; renderizar referência com tesselação própria e câmera/luz fixas, não premiar alisamento automaticamente. GE03B refit.py, GE03D reference_fit.py.

### GE-OPS-14 — Genomas geométricos com restrições
- Estado: INCONCLUSIVE.
- Evidência histórica: GE03C: 48 buscas, 3456 avaliações, 2304/2304 genomas de patches dentro de G2 amostrado; 564 Pareto passam gates reservados. Em gaiolas SubD a busca aleatória tem mediana .045197 vs CMA .046152.
- Limite/contraexemplo: 6 modos por família, topologia fixa; os alvos SubD são sintéticos e distintos dos charts; G2 não se estende aos polos. Superioridade não demonstrada.
- Reutilização: Evoluir pesos positivos, modos de espaço nulo e deformações de gaiola; controlar amplitude, regularidade e referência; incluir baseline inversa e aleatória; não escolher por volume de Pareto. GE03C evolution_c.py.

### GE-OPS-15 — Transferência entre regiões automotivas
- Estado: PRELIMINARY.
- Evidência histórica: GE03C e GE03D: duas regiões de cada um de dois assets digitais licenciados; 289 pontos de treino e 2000 reservados por região. GE03D 8 reconstruções e 8 renders; NURBS menor RMSE posicional/reflexo nas duas regiões por pequena margem.
- Limite/contraexemplo: Seleção de charts locais conhecidos, sem dimensão física certificada, sem referência industrial ou avaliação artística independente; NURBS com modo de peso adicional.
- Reutilização: Usar referências autorizadas, separar observações e vistas, não publicar dados derivados privados, controlar graus de liberdade e preservar identidade. GE03D reference_fit.py, README.md.

### GE-OPS-16 — Catmull-Clark extraordinário não garante G2
- Estado: NEGATIVE_CONTROL.
- Evidência histórica: GE03B: comparação Python/Blender de níveis 1–3, diferença máxima 1.416e-7; GE03C: estimativa de curvatura nos polos de valência 5/6 varia com nível 2–4.
- Limite/contraexemplo: Convergência de vértices e validade quad não provam curvatura da superfície limite. Estimativa discreta não é valor analítico.
- Reutilização: Não aumentar subdivisão para mascarar falha G2; selecionar outra representação quando exigir curvatura contínua; Gregory e SubD modificada ainda NOT_RUN. GE03B subd.py, GE03C README.md.


## Recuperação e execução
Descompactar cópia nova do checkpoint correspondente; comparar SHA-256 do ZIP e executar sha256sum -c SHA256SUMS.txt no diretório do manifesto. Ler README.md e requirements.txt da versão; não sobrescrever resultados originais. Para GE03D: Python 3.13.5, OCP 7.9.3.1, CadQuery 2.8.0, Blender 5.3 RC f78a5e153839; OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1. Executar restore_history.py, run_regressions.py, brep_lab.py, cap_lab.py, cap_cert_mesh.py, trim_certificate.py, audit_d.py e test_ge03d.py conforme README (auditoria após preparação de malhas; Blender e referência autorizada necessários para reprodução completa). Verificar contratos do destino e versões reais. Preservar logs iniciais falhos e resultados reservados separados; não reusar casos expostos como holdout cego. Não extrapolar tolerâncias normalizadas a milímetros industriais sem escala.

## Bloqueios
GE03E ainda não executada nesta linha; Gregory biquíntico e subdivisão modificada gerais, preenchimento G2 de fronteiras arbitrárias, interseção geral de superfícies, aritmética intervalar/outward rounding integral, evolução de B-rep/C2, DV26 referência industrial e DV29 avaliação artística independente continuam abertos. GE04, veículo completo, promoção de produção, merge e Class-A não autorizados. O registro DV30-U-REPL da PR #8 permanece uma replicação complementar, sem nova numeração ou duplicação de cartão. Aprendizado operacional externo, não alteração de pesos.
