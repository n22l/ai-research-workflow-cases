"""Self-study only. Normalized fictional records, never a model clearance test."""
from pathlib import Path
import json
from math import isfinite, log
ROOT = Path(__file__).resolve().parent

def runs():
    return json.loads((ROOT/'runs.json').read_text(encoding='utf8'))

def describe(r):
    if not isinstance(r,dict) or not isinstance(r.get('id'),str) or not r['id'].strip():
        raise ValueError('Supply a normalized record with a run ID')
    tag = (r.get('reader'),r.get('version'))
    if tag == ('nlmixr','2.4.0'):
        return 'Check original log: flag and warnings are placeholders'
    if tag != ('NONMEM','2.4.0'):
        return 'Check source: reader or version outside this exercise'
    notes=[]
    for key in ('minimization_successful','covstep_successful'):
        val=r.get(key)
        if val is False:
            notes.append(key+' false')
        elif val is not True:
            notes.append(key+' unknown or not applicable')
    for key in ('warnings','warning_messages'):
        val=r.get(key)
        if not isinstance(val,(tuple,list)):
            notes.append(key+' unknown')
        elif val:
            notes.append(f'{key}: {len(val)}')
    return ', '.join(notes) or 'No flags in these fields; review source and applicability'

def auc(points,method='linear'):
    """Finite interval only. Each row is (hours, concentration, unit)."""
    pairs=[]
    for t,c,u in points:
        if u not in ('mg/L','ug/L') or any(type(x) not in (int,float) or not isfinite(x) or x<0 for x in (t,c)):
            raise ValueError('Use finite nonnegative numbers and mg/L or ug/L')
        pairs.append((t,c if u=='mg/L' else c/1000))
    pairs.sort()
    if len(pairs)<2 or len({t for t,c in pairs})!=len(pairs):
        raise ValueError('Need at least two distinct times and no duplicates')
    if method not in ('linear','lin_up_log_down'):
        raise ValueError('Choose linear or lin_up_log_down')
    area=0
    for (a,x),(b,y) in zip(pairs,pairs[1:]):
        mean=(x+y)/2
        if method=='lin_up_log_down' and x>y>0:
            mean=(x-y)/log(x/y)
        area+=(b-a)*mean
    return area

example=[(0,0,'mg/L'),(1,4,'mg/L'),(3,2,'mg/L')]
changed=[(3,2000,'ug/L'),(0,0,'ug/L'),(1,4000,'ug/L')]
if __name__=='__main__':
    for r in runs():
        print(r['id'],describe(r))
    print('AUC 0-3 h (mg h/L):',auc(example),auc(changed))

    print('Linear-up/log-down (mg h/L):',round(auc(example,'lin_up_log_down'),2))
