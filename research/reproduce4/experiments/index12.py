from pathlib import Path
import re
rows="""AC study | All indexed scalar rounds. Actual constant bytes checked on little-endian host only.
E study | Single M byte slice over the stated field. No multi-round trail bound.
AE study | Uniform 16-bit pair with fixed nonzero XOR. No intercell independence inferred for messages.
AE study | One round, low byte of lane zero before chi via inverse prefix. Unrestricted base.
E study | Zero-base 256-value sweep, same 32-bit projection only.
A rate | Common incoming state and final remainders below 160. Independent earlier states excluded.
AE rate adjacent | Common-state rate and union of padded domains. Separate minima may require different directions.
AE rate | Specific four-cell difference and Q. Later spans disprove only affine continuation on that sweep.
AE rate | Five prescribed S inputs on the stated message family. Later failure is a counterexample.
AC two03 continue03 | K02-04 family with first 160 output bytes. Transformed and raw tests overlap.
E continue03 | Fixed difference and five-target family only. K04-04 sharpens first-round interval.
AE two03 | Two unrestricted permutation inputs. Capacity changes preclude a common-state rate pair.
AE field04 | Given byte basis and S table. Multiplier commutation is with D only.
AC domain04 | Final blocks sharing state, using K02-02 completeness. Padding tests finite.
E check04 | Same K03-02 family. Finite spanning sets suffice for exclusion.
AE check04 carry04 | Same conditioned family, one round. Projections at 32 and 160 bytes.
E domain04 | Selected unrestricted pair. Constraints from relaxed support, no global optimality.
AE algebra05 | Byte field with zero inverted to zero. Component differential counts only.
E algebra05 | Commutator kernel over binary slices. No closure implication.
E domain05 | Nonzero rate directions through five cells. See independent K06-03.
AE domain05 | Common-state final lengths, cells only. Earlier gaps closed later.
AE count05 | Uniform free bases for each full-rank direction. Conditional fraction excludes direction selection cost.
AE carry05 | Fixed masks over all pressure bases before rotation. K06-02 extends the range.
E stability06 | K05-02 kernel and linear prefix. Does not classify all invariant spaces.
AE pressure06 | Universal over unrotated base pairs. Shift-free formula and constant-XOR criterion differ.
E review06 | Transposed enumeration of the same support restriction. No larger supports.
AE short06 three06 | Common-state remainders. Also unequal m=1–7,8–15,16–23,24–31,40–47,48–63 give 39,16,17,18,14,15 cells respectively.
AE prob07 witness07 | Uniform full state, fixed nonzero difference, one round. Maximizer uses capacity.
AC arith07 | Restricted second operand. No independence assumption across additions.
AE domain07 bound07 | Common-state unequal remainders. Counts cells, not S calls.
E ops07 | Initial zero and 40 particular directions. Failure does not exclude competing directions.
E composition07 | Binary L and B products only. Omits nonlinear layers.
AE rank08 | Uniform free bases on the listed directions. Six-cell examples are selective.
AE rank08 | Listed equal-length directions with uniform base only. No joint independence from marginals.
AE linear08 | Common binary invariant spaces of L and B separately. No nonlinear transfer.
AE orders08 | Orders of linear products only. See order and primality certificates.
AE linear08 | Commutation with each specified layer separately. Composition could behave differently.
AE dom08 sparse08 witness08 | Unequal common-state final blocks. Exact for displayed ranges only.
AE single08 upper08 wrap08 | Historical bounds including corrected incoming bit at 71. Superseded by K09-01.
AE extend09 slice09 | Remaining unequal cell cases with prescribed last byte. All six slice searches and alternates needed.
AE global09 controls09 | Full F, linear maps fixing zero. Affine maps moving zero outside proof.
AE global09 controls09 | Indexed rounds sharing nonlinear part. Translation group refers to relative maps.
E global09 controls09 | Full graph and fixed 159-byte domain. Excludes exact affine equations only.
E global09 controls09 | Q after first round on padded short messages. Two-byte example refutes extension.
AC sponge09 | Full-state equality after free first block and specified final length. Truncation changes criterion.
AE oneword10 parity10 pair10 opt10 attain10 | Zero initial for 1–8, arbitrary common for 9–32. S calls at first chi.
AE min10 unequal10 attain10 | Common state. Shorter unequal n below eight only lower bounded.
AE verify10 | Full scalar and 159-byte stream graphs. Inverse checks finite. Quotient scope enlarged later.
A verify10 | Independent uniform fresh full blocks for collision law, unrestricted uniform initial state for squeeze dependence.
E degree10 | All two-byte messages and indicated prefix widths. No unrestricted degree conclusion.
E degree11 | Complete one- and two-byte domains, through 3840 bits. Zero-function masks separated.
E decoder11 assurance11 | All 256 single-byte messages, least bits first. No large-domain recovery inference.
AE degree11 extend11 assurance11 | Zero-fixed coordinate restrictions give lower bounds only on unrestricted degree.
A assurance11 | Counting unconditional. Entropy update assumes independent uniform new rate and squeeze bound assumes uniform state.
AE two11 shift11 | Common state equal lengths. Uses K10 row exclusions. Remaining intervals are bounds.
C assurance11 | Specific model, endian and sanitizer checks only. No all-platform assurance.
AE cubes12 | Full F and inverse via restricted cubes. No exact global minimum or general nonlinear partition exclusion.
E quad12 dual12 fast12 | All affine coordinates plus specified 128-bit quadratic window. Other products and biases unresolved.
AE replay12 | Orbit, graph and constant rank replay. No classification of affine centralizers moving zero.
AE rows12 ends12 residual12 triples12 unions12 finalpair12 witness12 | Equal lengths 65–88, every common state, first chi only. Depends on K10-02 and K11-05.""".splitlines()
ledger=Path('RESEARCH_LEDGER.md').read_text()
entries=re.findall(r'^\* (K\d\d-\d\d) — (.+)$',ledger,re.M)
assert len(entries)==len(rows)==60 and len(set(k for k,s in entries))==60
ev={'study':'results','adjacent':'@adjacent','domain04':'domain04 dual04','domain05':'domain05 list05','slice09':' '.join(f'slice09-{s}-{r}' for s in [3,4,5] for r in [3,131])}
statuses={'K09-02':'Rank replay','K09-03':'Constant rank replay, sign reviewed','K09-04':'Ranks replayed','K10-03':'verify10 replayed','K11-02':'Column replay','K11-03':'Forward cube independently recomputed, other bounds strengthened'}
for code in 'K01-01 K01-02 K01-03 K01-04 K01-05 K04-01 K05-01 K05-02 K05-06 K06-02 K07-02 K07-05'.split():
 statuses[code]='Program output replayed, reasoning reviewed'
def link(p):
 f=Path(p)
 assert not f.is_symlink() and f.is_file() and f.stat().st_size,p
 return f'[{f.name}]({p})'
with open('THEOREM_INDEX.md','w') as out:
 print('''# Permanent finding audit

A denotes analytical argument, E exact finite certificate and C finite implementation check. Combined codes distinguish supporting calculations from general arguments. Historical review means ledger and report scope review with artifact presence checks, without rerunning the computation this iteration. Replay means the named result was recomputed, sometimes with a different program. Each ID links to its numbered proof in the indicated report by identifier lookup. For analytical findings programs illustrate or check premises. They do not replace the proof. The ledger wording is preserved and the scope column supplies qualifications. L is the linear prefix, B the butterfly, Q the K01-04 projection and F all eight rounds. All scalar certificates use the campaign's little-endian convention.

|ID and proof report|Recorded claim|Class and status|Domain, assumptions and limits|Programs and evidence|
|---|---|---|---|---|''',file=out)
 for (k,s),row in zip(entries,rows):
  n=k[1:3];head,scope=row.split(' | ');code,*names=head.split()
  report=f'iterations/ITERATION_{n}.md'
  assert k in Path(report).read_text(),k
  links=[]
  for name in names:
   ext='cpp' if name in ['two11','slice09','triples12','unions12','finalpair12'] else 'c' if name in ['three06','bound07','oneword10','parity10'] else 'py'
   links.append(link('experiments/'+name+'.'+ext))
   for e in ev.get(name,name).split():
    links.append(link(('logs/'+e[1:] if e.startswith('@') else 'evidence/'+e)+'.txt'))
  status=statuses.get(k,'New calculation' if n=='12' else 'Historical review')
  print(f'|[{k}]({report})|{s}|{code} · {status}|{scope}|{" ".join(links)}|',file=out)
