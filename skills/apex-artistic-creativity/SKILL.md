---
name: apex-artistic-creativity
description: Método experimental para concepção, modelagem, crítica e validação de formas 3D livres ou reconstruções fiéis no APEX. Use antes de modelar componentes, superfícies ou estudos esculturais.
---

# APEX Artistic Creativity — habilidade operacional 6.0

## 1. Escolha do modo
**Exploração**: estabeleça intenção, linguagem, hierarquia, espaços negativos, ritmo, tensão, silhueta e função sugerida. Faça alternativas independentes que mudem arquitetura, não só parâmetros. Inspire-se em anatomia, escultura, arquitetura e desenho industrial sem copiar indevidamente.
**Reconstrução fiel**: use referências autorizadas, calibração, escala, landmarks, vistas reservadas, incertezas e erro de projeção. Não introduza criatividade que altere a fidelidade.
**Produção**: somente quando autorizada, preserve dimensões, interfaces, articulação, folgas, geometria física, UV/PBR/LOD e contratos do projeto. Experimentos isolados não são aprovação de produção.

## 2. Ciclo artístico
1. Escreva uma ficha de intenção (papéis de volumes, contraste, direção, silhueta, vazios, função e referências/licença).
2. Explore pelo menos duas arquiteturas realmente diferentes. Faça sketches de curvas 3D, blockouts, vistas ortográficas e 3/4 antes de detalhar. Não imponha uma representação única por seções, extrusão, cápsula, anel ou membrana.
3. Escolha técnica a partir do problema: curvas e patches para fronteiras e reflexos; SubD para massa e vincos; campos implícitos para fusões e escavações; construção explícita para estruturas vazadas e arestas; composições independentes quando o espaço entre peças é intencional.
4. Conserve a fonte editável, render clay neutro em múltiplas vistas, wireframe e zebra em duas orientações. Faça crítica por região: observação, hipótese, alteração e reteste. Avalie proporções e identidade, não apenas complexidade.
5. Execute QA, compare ao baseline e ao acervo; classifique falha sem apagar a experiência. Se não houver melhoria, mude a hipótese em vez de repetir a mesma receita.
6. Registre cartão de lição: ID, versão, intenção, licença, sintoma, causa, alternativa, critério, medição/unidade, evidência, contraexemplo, escopo e limite. Estado: hipótese, confirmado no caso, refutado ou pendente.

## 3. Biblioteca de estratégias
| Problema | Estratégia candidata | Cuidado |
|---|---|---|
| Fusão orgânica | SDF smooth min, escultura volumétrica | altera volume, medir discretização |
| Cavidades/aberturas | booleanas Exact ou campo implícito | classificar contatos e espessura |
| Escultura local | pincel suporte compacto C2, Multires editável | preservar exterior, testar cruzamentos |
| Massa angular suave | Catmull-Clark + creases seletivos | não perder linha de caráter |
| Rede de curvas | Coons, Hermite, NURBS, Gregory | compatibilidade de fronteiras e cantos |
| Rede multilateral | coordenadas generalizadas, setores compatíveis | não generalizar G2 de caso construído |
| Estrutura celular | fronteiras compartilhadas e anéis explícitos | testar espessura, Euler, links e contatos |
| Implícitas adaptativas | octree esparsa, dados Hermite, QEF controlado | topologia e erro geométrico independentes |
| Linha de caráter | densidade por curvatura e característica | erro global, anisotropia, UV |
| Diversidade | gramática semântica, variantes, descritor e alinhamento | distância não equivale a originalidade |

## 4. Gates mínimos experimentais (não substituem gates do projeto)
- Preflight: versões, execução real, integridade, dependências. Uma repetição controlada em caso de falha de ambiente; se persistir, relatar bloqueio.
- Malha: finitude, orientação, faces com área < 1e-10 nas unidades originais, incidência de arestas, links de vértices, componentes, Euler, fronteiras intencionais, volume quando fechado. Conservar tolerância histórica; não reduzir para PASS.
- Contatos: fase ampla conservadora KD-tree/AABB, SAT incluindo controles coplanares; normalização pelo maior lado da caixa. SAT eps=1e-9, AABB eps=1e-10, eixo válido >1e-14. Exclui pares com vértices compartilhados; não certifica todas as interseções/contensão. Classifique contatos e não declare prova universal.
- Comparação de revisão: componentes/Euler/links, deslocamento bidirecional amostrado para triângulos, volume e detalhes funcionais. Erro amostrado não é Hausdorff certificado. Topologia preservada não garante qualidade.
- Superfícies: G0 posição, G1 plano tangente, G2 compatibilidade geométrica de segunda ordem; C2 é condição paramétrica mais forte em parametrizações regulares. Verifique derivadas, regularidade, extremos, normais e curvaturas principais, fronteiras e zebra. Não declare Class-A sem critérios próprios e avaliação apropriada.
- Diversidade: descritor determinístico ponderado por área, topologia e alinhamento incluindo reflexões. Comparar controle idêntico, transformação, reordenação, refinamento e deformação. Não usar limiar universal de originalidade; topologia/descritor não injetivos.
- Arte: contraste, proporções, hierarquia, continuidade de reflexos, identidade, funcionalidade e possibilidade de refinamento. Render não substitui QA. Crítica própria não é avaliação humana independente.

## 5. Reutilização de código
Os módulos em code/ são cópias de protótipos C6 (não bibliotecas certificadas). Em diretório de trabalho descartável, instale numpy, scipy e trimesh, crie sketches/ e evidence/ e execute os scripts conforme CHECKPOINT.md. Preserve falhas, não trabalhe sobre arquivos originais. A gramática é uma reescrita por rótulos, não reconhecimento emergente de subformas. O descritor não é injetivo e requer área positiva. A auditoria presume malhas trianguladas não vazias, extensão positiva e dados válidos; trate entrada degenerada antes de chamar. Leia LESSONS.md para bloqueios ativos.

Não utilizar Work quando vedado. Não construir veículo completo ou integrar produção sem autorização.
