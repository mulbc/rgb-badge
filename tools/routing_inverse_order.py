# SPDX-License-Identifier: Apache-2.0
"""Losslessly restore a native producer's declaration order for inverse refill."""
import hashlib,json,re,runpy

def producer_order(parent):
 import pcbnew as p
 plan=parent.load_plan();assert plan['poses']=={} and plan['retired_copper']==[],'This order proof requires an additive fixed-part parent'
 b=p.LoadBoard(str(parent.PARENT));add=runpy.run_path(str(parent.ROOT/'tools/generate-gauge-supply-routing.py'))['add']
 for row in plan['added_copper']:add(b,row)
 ids=[t.m_Uuid.AsString() for t in b.GetTracks()];assert len(ids)==len(set(ids))
 assert set(ids)==parent.serialized_copper(parent.OUTPUT).keys()
 return ids

def reorder(contents,ids):
 starts=[m.start() for m in re.finditer(r'\n\t\((?:segment|via)(?=\s)',contents)];blocks=[]
 for start in starts:
  depth=0;quoted=escaped=False
  for pos in range(start+2,len(contents)):
   c=contents[pos]
   if quoted:
    if escaped:escaped=False
    elif c=='\\':escaped=True
    elif c=='"':quoted=False
   elif c=='"':quoted=True
   elif c=='(':depth+=1
   elif c==')':
    depth-=1
    if depth==0:blocks.append((start,pos+1,contents[start:pos+1]));break
  else:raise AssertionError('Unclosed inverse conductor')
 byid={re.search(r'\(uuid "([0-9a-f-]{36})"\)',block).group(1):block for _,_,block in blocks}
 assert len(ids)==len(set(ids))==len(blocks)==len(byid) and set(ids)==byid.keys(),'Inverse order is not a complete ID permutation'
 result=contents[:blocks[0][0]]+''.join(byid[uid] for uid in ids)+contents[blocks[-1][1]:]
 assert len(result)==len(contents),'Inverse ordering changed byte inventory'
 return result,hashlib.sha256(json.dumps(ids,separators=(',',':')).encode()).hexdigest()
