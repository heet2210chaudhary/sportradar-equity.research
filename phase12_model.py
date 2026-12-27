"""SRAD Phase 12: conditional research only, not a validated price target.
EUR millions, USD per share. Approximate year-end time zero, 2027-36 explicit.
"""
from math import isfinite, isclose
from statistics import mean
import json

FX, PRICE, G = 1.0695, 13.67, .025
GUIDANCE, ATRIUM = 1525.5, 42.084
GROWTH = (.12,.11,.10,.09,.08,.07,.06,.05,.04,.035)
RAW_VT_BETA = 1.9881302074608553  # 60 monthly EUR returns; see source audit
RATE = .033 + .0462*(2*RAW_VT_BETA/3+1/3)
IMG_PV = 44.750043686111404


def regression(x, y):
    if len(x) != len(y) or len(x) < 3:
        raise ValueError('matched observations required')
    dx, dy = [v-mean(x) for v in x], [v-mean(y) for v in y]
    xx, yy = sum(v*v for v in dx), sum(v*v for v in dy)
    if min(xx, yy) <= 0:
        raise ValueError('degenerate regression')
    xy = sum(a*b for a,b in zip(dx,dy))
    return xy/xx, xy*xy/(xx*yy)


def bridge(sale, receipt, ordinary, buyback, reserve):
    cash = 190.143+(170*sale+50*receipt-buyback)/FX+ordinary
    return .001+reserve-cash-IMG_PV, 296.1041-buyback/PRICE


def forecast(brazil_loss, initial_growth, cash_anchor, margin, g=G):
    revenue = GUIDANCE-ATRIUM-brazil_loss
    if revenue <= 0 or g <= -1 or initial_growth <= -1 or cash_anchor < 0:
        raise ValueError('invalid forecast input')
    initial_margin = cash_anchor/(revenue*(1+initial_growth))
    rows=[]
    for i, growth in enumerate((*GROWTH,g)):
        w=min(i,9)/9
        if i<10:
            growth += (initial_growth-GROWTH[0])*(1-w)
        if growth <= -1:
            raise ValueError('invalid growth')
        revenue *= 1+growth
        fcff = revenue*(initial_margin+(margin-initial_margin)*w-(.04-.01*w)-.01-.005)
        rows.append((revenue,fcff))
    return rows


def valuation(rows, rate, claims, shares, g=G):
    if len(rows)!=11 or not all(isfinite(x) for x in (rate,claims,shares,g)) or rate<=g or shares<=0:
        raise ValueError('invalid discount rate, shares or forecast horizon')
    if not all(isfinite(r) and isfinite(f) and r>0 for r,f in rows):
        raise ValueError('invalid cash flows')
    ev = sum(f/(1+rate)**i for i,(_,f) in enumerate(rows[:10],1)) + rows[-1][1]/(rate-g)/(1+rate)**10
    remaining = sum(f/(1+rate)**i for i,(_,f) in enumerate(rows[1:10],1)) + rows[-1][1]/(rate-g)/(1+rate)**9
    uplift = 50/FX-IMG_PV  # assume second receipt is collected by year-end; reclassify, not double-count
    ex = (remaining-claims+uplift)*FX/shares
    return dict(ev=ev,current=(ev-claims)*FX/shares,ex_payout=ex,wealth=ex+rows[0][1]*FX/shares,terminal_share=(rows[-1][1]/(rate-g)/(1+rate)**10)/ev,remaining_ev=remaining)


def scenario(brazil,growth,cash,margin,rate,bridge_args):
    claims,shares=bridge(*bridge_args)
    rows=forecast(brazil,growth,cash,margin)
    return valuation(rows,rate,claims,shares),rows,claims,shares


SETTINGS={
    'downside':(60,.10,180,.12,.12,(.8,0,-75,50,100)),
    'working':(45,.12,204,.17,RATE,(.9,1,-35,25,75)),
    'upside':(15,.13,220,.20,.09,(1,1,0,0,50)),
}


def reverse_margin():
    base,rows,claims,shares=scenario(*SETTINGS['working'])
    coeff=sum(r*(i-1)/9/(1+RATE)**i for i,(r,_) in enumerate(rows[:10],1)) + rows[-1][0]/(RATE-G)/(1+RATE)**10
    return .17+(PRICE*shares/FX+claims-base['ev'])/coeff


def checks():
    expected={'downside':(5.895601968522949,6.205480258958216,6.548819087922373),'working':(11.429381095132694,12.154246735741173,12.573627625497101),'upside':(19.564493988765445,20.740564267422137,21.20555354929699)}
    for name,args in SETTINGS.items():
        v,rows,claims,shares=scenario(*args)
        for key,target in zip(('current','ex_payout','wealth'),expected[name]):
            assert isclose(v[key],target,abs_tol=1e-8), (name,key,v[key],target)
        assert isclose(rows[-1][1],rows[-2][1]*(1+G),abs_tol=1e-8)
        assert isclose(v['remaining_ev'],v['ev']*(1+args[4])-rows[0][1],abs_tol=1e-8)
        assert isclose(v['wealth']-v['ex_payout'],rows[0][1]*FX/shares,abs_tol=1e-8)
        assert isclose(rows[0][1]+rows[0][0]*.055,args[2],abs_tol=1e-8)
    v,rows,claims,shares=scenario(*SETTINGS['working'])
    assert isclose(valuation(forecast(45,.12,204,reverse_margin()),RATE,claims,shares)['current'],PRICE,abs_tol=1e-8)
    assert valuation(rows,.12,claims,shares)['current']<v['current']<valuation(rows,.09,claims,shares)['current']
    assert valuation(forecast(45,.12,204,.12),RATE,claims,shares)['current']<v['current']
    assert valuation(rows,RATE,claims+100,shares)['current']<v['current']
    assert valuation(rows,RATE,claims,shares+10)['current']<v['current']
    assert regression([1,2,3],[3,5,7])==(2.0,1.0)
    for rate,sh in [(G,shares),(RATE,0)]:
        try: valuation(rows,rate,claims,sh)
        except ValueError: pass
        else: raise AssertionError('invalid input was accepted')
    return 'PASS: 27 assertion checks plus 2 invalid-input guards (arithmetic only)'


if __name__=='__main__':
    print(checks())
    print(json.dumps({k:scenario(*v)[0] for k,v in SETTINGS.items()},indent=2))
    print('Market implied margin',reverse_margin())
