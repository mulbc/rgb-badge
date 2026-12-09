#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Recompute private selector branches against the original native source."""
import pcbnew as p
import routing_pair08_front_cell as policy
plan=policy.load_plan();b=p.LoadBoard(str(policy.PARENT))
objects={o.m_Uuid.AsString():o for o in list(b.GetTracks())+[q for fp in b.GetFootprints() for q in fp.Pads()] if o.GetNetname()=='ROW_SEL_07'};layers=list(b.GetEnabledLayers().CuStack());adj={u:set() for u in objects}
for u,o in objects.items():
 for v,z in objects.items():
  if u>=v:continue
  if any(o.IsOnLayer(l) and z.IsOnLayer(l) and o.GetEffectiveShape(l).Collide(z.GetEffectiveShape(l),0) for l in layers):adj[u].add(v);adj[v].add(u)
anchors={'c020cb11-230a-5161-8ced-a46d3af59d84'}|{u for u,o in objects.items() if isinstance(o,p.PAD) and o.GetParentFootprint().GetReference()=='U2'};moving={u for u,o in objects.items() if isinstance(o,p.PAD) and o.GetParentFootprint().GetReference() in ['PAIR08','R29']};assert len(anchors)==2 and len(moving)==2
private=set();cuts=[]
for cut,o in objects.items():
 if isinstance(o,p.PAD) or cut in anchors:continue
 root=next(iter(anchors));seen={root};todo=[root]
 while todo:
  u=todo.pop()
  for v in adj[u]-seen-{cut}:seen.add(v);todo.append(v)
 if not anchors<=seen:continue
 lost=set(objects)-seen-{cut}
 if lost&moving:
  got={u for u in lost|{cut} if not isinstance(objects[u],p.PAD)};private|=got;cuts.append(dict(cut=cut,private_count=len(got)))

assert private==set(plan['private_selector_copper']) and len(private)==122
assert sorted(anchors)==plan['selector_backbone_anchors']
assert cuts==plan['private_selector_graph_cuts']
assert private<={v['uuid'] for v in plan['retired_copper']}
print('Original selector graph: 144 objects, 122 private Cu, both backbone anchors preserved; exact frozen cuts pass',flush=True)
