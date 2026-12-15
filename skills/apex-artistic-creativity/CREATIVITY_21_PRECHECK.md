# CREATIVITY 21.0 — Artistic Anatomy & Functional Sculpture — checkpoint parcial
2026-12-14. Estado BLOCKED no runtime nativo; pesquisa matemática independente executada. Não é pacote integral, release, homologação, nem substituição do checkpoint C20.
Baseline histórico C20: 49b1de366a534735731b2a108d46db5d4b0e146eba45fb12e9114ac6ec6924a5 (367027951 bytes), commit C20 5e50578e6fbf24bbb55c5f24c693a4ea3fc8c507. AGENTS, SKILL, CHECKPOINT, LESSONS e CREATIVITY_20 consultados. Nenhum arquivo histórico alterado; não foi possível revalidar os bytes nesta sessão.
Terminal TransportError e retentativa ClientError; Python e rota alternativa TooManyActiveSessionsError antes de executar. I1; Python/Blender, hashes e CRC novos, malhas, renders e regressões geométricas NOT_RUN/BLOCKED. Sem Work, sem produção, sem veículo completo, sem publicação de assets. Não repetir indefinidamente.

## C21-ACTUATION — fixture analítico, não Aureus
Hipótese: atuação antagonista e retenção são propriedades distintas. Inspirado em https://www.ncbi.nlm.nih.gov/books/NBK538486/ e https://opensimconfluence.atlassian.net/wiki/spaces/OpenSim/pages/53088700/Tutorial+1+-+Intro+to+Musculoskeletal+Modeling . Referências textuais, não dados antropométricos/calibrados. ATM real combina rotação, translação e disco; não confundir dobradiça ideal com fisiologia.
Plano sagital x,z, pivô zero, inserção unitária R(t)(1,0), t=tan(theta/2) em [0,9/50]. Âncoras fixas (0,+2) e (0,-2), cabos ideais de tração, sem wrapping. Numerador de torque por tensão: N=Az(1-t²)-2Ax*t; denominador (1+t²)L positivo. Coeficientes Bernstein do numerador positivos/negativos em todo intervalo; comprimento L entre 1 e 3 pela desigualdade triangular. Braço de momento absoluto >=4838/7743 (~.6248224) unidade. Âncora negativa de controle (4,1) muda sinal, bloqueada. Retenção: mesmo com limites de comprimento 3, deslocamento axial unitário é viável para ambos os cabos em todo intervalo: L²<=19086/2581<9; logo torque antagonista não implica retenção. Batente axial |y|<=1/100 é somente restrição ideal proposta, não geometria certificada.
8/8 verificações analíticas e controles executados em JavaScript BigInt; 19 controles de raio e 57 comparações diretas de produto vetorial. Não testes Python/Blender, não dados da Aureus, não força muscular fisiológica, não nova certificação de folga.
Preservar a folga C20 como evidência histórica, sem extrapolar a translação condilar, cápsula, disco, retenção ou carga. Próximo caso dependente: recuperar arquivos e ancorar músculos em superfícies reais, certificar o caminho e colisões, validar retenção em graus de liberdade fora da rotação; não alterar o gate de folga .001.

## Evidência e reprodução JS
```json
{
  "runtime": "JavaScript BigInt, exact rational arithmetic, synthetic unit geometry; no native Python/Blender",
  "interval": "t in [0,9/50]",
  "results": [
    {
      "name": "opening sign",
      "pass": true,
      "details": [
        "2/1",
        "2/1",
        "2419/1250"
      ]
    },
    {
      "name": "closing sign",
      "pass": true,
      "details": [
        "-2/1",
        "-2/1",
        "-2419/1250"
      ]
    },
    {
      "name": "negative anchor sign reversal",
      "pass": true,
      "details": [
        "1/1",
        "7/25",
        "-1181/2500"
      ]
    },
    {
      "name": "rational unit radius at 19 controls",
      "pass": true,
      "details": 19
    },
    {
      "name": "cross product vs formula 57 controls",
      "pass": true,
      "details": 57
    },
    {
      "name": "moment arm lower bound > 0.6",
      "pass": true,
      "details": "4838/7743"
    },
    {
      "name": "axial escape remains feasible through whole angle with cable limits 3",
      "pass": true,
      "details": {
        "max_squared_length": "19086/2581",
        "limit_squared": "9/1",
        "axial_displacement": 1
      }
    },
    {
      "name": "ideal independent axial stop excludes escape",
      "pass": true,
      "details": {
        "stop": "1/100",
        "assumed_constraint_only": true
      }
    }
  ],
  "passed": 8,
  "total": 8
}
```
```javascript
function runC21(){
  const gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b);
  const q=(a,b=1n)=>{if(b<0n){a=-a;b=-b}const d=gcd(a,b);return [a/d,b/d]};
  const I=n=>q(BigInt(n)), add=([a,b],[c,d])=>q(a*d+b*c,b*d), neg=([a,b])=>[-a,b], sub=(a,b)=>add(a,neg(b)), mul=([a,b],[c,d])=>q(a*c,b*d), div=(a,[c,d])=>mul(a,q(d,c)), cmp=(a,b)=>{const x=sub(a,b)[0];return x<0n?-1:x>0n?1:0}, show=([a,b])=>`${a}/${b}`;
  const T=q(9n,50n), T2=mul(T,T), one=I(1), two=I(2), three=I(3);
  const results=[];const check=(name,ok,details)=>results.push({name,pass:!!ok,details});
  function bern(ax,az){const a=I(az),b=I(-2*ax),c=I(-az);return [a,add(a,div(mul(b,T),two)),add(add(a,mul(b,T)),mul(c,T2))]}
  const pos=bern(0,2),minus=bern(0,-2),bad=bern(4,1);
  check("opening sign",pos.every(x=>cmp(x,I(0))>0),pos.map(show));
  check("closing sign",minus.every(x=>cmp(x,I(0))<0),minus.map(show));
  check("negative anchor sign reversal",cmp(bad[0],I(0))>0&&cmp(bad[2],I(0))<0,bad.map(show));
  function at(t){const tt=mul(t,t),D=add(one,tt);return [div(sub(one,tt),D),div(mul(two,t),D)]}
  let direct=0,unit=0;
  for(let j=0;j<=18;j++){const t=q(BigInt(j),100n),[x,z]=at(t);if(cmp(add(mul(x,x),mul(z,z)),one)===0)unit++;
    for(const [ax,az] of [[0,2],[0,-2],[4,1]]){const cross=sub(mul(x,I(az)),mul(z,I(ax)));const numerator=sub(mul(I(az),sub(one,mul(t,t))),mul(I(2*ax),t));if(cmp(cross,div(numerator,add(one,mul(t,t))))===0)direct++}
  }
  check("rational unit radius at 19 controls",unit===19,unit);
  check("cross product vs formula 57 controls",direct===57,direct);
  const bound=div(pos[2],mul(three,add(one,T2)));
  check("moment arm lower bound > 0.6",cmp(bound,q(3n,5n))>0,show(bound));
  const sinMax=at(T)[1];const escapeMax=add(I(6),mul(I(4),sinMax));
  check("axial escape remains feasible through whole angle with cable limits 3",cmp(escapeMax,I(9))<0,{max_squared_length:show(escapeMax),limit_squared:"9/1",axial_displacement:1});
  check("ideal independent axial stop excludes escape",cmp(I(1),q(1n,100n))>0,{stop:"1/100",assumed_constraint_only:true});
  return {runtime:"JavaScript BigInt, exact rational arithmetic, synthetic unit geometry; no native Python/Blender",interval:"t in [0,9/50]",results,passed:results.filter(r=>r.pass).length,total:results.length};
}
console.log(JSON.stringify(runC21(),null,2));
```

## Decisão e dívida
I1 bloqueia os estudos artísticos nativos, fidelidade local Vesper, correção de slivers, CCD relativo denso, reconstrução estéreo, MDC/Gregory e remalhamento. NOT_RUN, não novos FAIL geométricos. M0 inventário do incremento e fixture analítico executável isolado, sem maturidade atribuída ao conjunto; M4/M5 não demonstrados. Nenhum gate relaxado. Retomar somente após preflight real, recomposição e SHA C20, em diretório descartável. Priorizar observação e arquitetura independente em vez de outra variação cosmética Aster; avaliação humana permanece necessária. Não numerar este registro como C21 concluída.
