// Pruebas de regresión de las calculadoras con casos didácticos comprobados.
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict');
const js=fs.readFileSync(path.join(__dirname,'../src/cursos/metodos-estadisticos/scripts/calculadoras.js'),'utf8');
const result=vm.runInNewContext(js+String.raw`
({
  f:pF(48,2,6),
  t:pT(7.180739740547781,2),
  chi:pChi(7.2,2),
  dca:oneWay('10 11 12\n14 15 16\n18 19 20').body,
  dbca:block('10 12 14\n11 14 15\n9 12 13').body,
  factorial:factorial('1 1 10\n1 1 12\n1 2 13\n1 2 15\n2 1 14\n2 1 16\n2 2 20\n2 2 22').body,
  kw:kruskal('1 2 3\n4 5 6\n7 8 9').body,
  fr:friedman('1 2 3\n2 3 4\n1 3 4\n4 5 6').body,
  sr:surface('30 4 2 -2 -1 0 0 0').body,
  invalid:(()=>{try{factorial('1 1 10\n1 2 13');return false}catch{return true}})()
})
`,{});
const close=(x,y,tol=1e-6)=>assert.ok(Math.abs(x-y)<tol,'Esperado '+y+', obtenido '+x);
close(result.f,0.0002035416242621616);
close(result.chi,0.02732372244729256);
assert.equal(result.dca[0][4],'48');
assert.equal(result.dbca[0][4],'112');
assert.equal(result.factorial[2][4],'2.25');
assert.equal(result.kw.find(r=>r[0]==='H corregido')[1],'7.2');
assert.equal(result.fr.find(r=>r[0]==='Q corregido')[1],'8');
assert.equal(result.sr.find(r=>r[0]==='Respuesta estacionaria')[1],'33');
assert.ok(result.invalid);
console.log('Pruebas estadísticas superadas.');
