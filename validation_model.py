"""Conditional SRAD research replication; EUR millions, USD/share, end-year DCF."""
from math import isclose, isfinite
import json

FX, PRICE, G = 1.0695, 13.67, .025
BASE_REVENUE = 1438.416
GROWTH = [.12,.11,.10,.09,.08,.07,.06,.05,.04,.035,G]
ANCHOR = 204/(BASE_REVENUE*(1+GROWTH[0]))
RATE = .033 + .0462*(2*1.715734014463793/3+1/3)
BASE_SHARES = 296.1041
IMG_PV = 44.750043686111404
RIGHTS_LEASES = 1583.6565822465136


def forecast(margin):
    revenue = BASE_REVENUE
    rows = []
    for i, growth in enumerate(GROWTH):
        revenue *= 1+growth
        w = min(i,9)/9
        pre_award = ANCHOR+(margin-ANCHOR)*w
        employee = .04-.01*w
        fcff = revenue*(pre_award-employee-.01-.005)
        rows.append({'year':2027+i,'revenue':revenue,'fcff':fcff})
    return rows


def bridge(net_sale, receipt, ordinary_fcf, buybacks, reserve):
    cash = 190.143+(170*net_sale+50*receipt-buybacks)/FX+ordinary_fcf
    excess = max(0,cash-reserve)
    shortfall = max(0,reserve-cash)
    claims = .001-excess-IMG_PV+shortfall
    shares = BASE_SHARES-buybacks/PRICE
    return {'cash':cash,'excess':excess,'claims':claims,'shares':shares}


def value(margin, rate, claims, shares):
    if not all(isfinite(x) for x in (margin,rate,claims,shares)) or rate<=G or shares<=0:
        raise ValueError('invalid model inputs')
    rows=forecast(margin)
    explicit=sum(x['fcff']/(1+rate)**t for t,x in enumerate(rows[:-1],1))
    terminal=rows[-1]['fcff']/(rate-G)/(1+rate)**10
    ev=explicit+terminal
    return {'ev':ev,'current':(ev-claims)*FX/shares,'conditional_12m':(ev*(1+rate)-rows[0]['fcff']-claims)*FX/shares,'terminal_share':terminal/ev,'rows':rows}


def results():
    settings=[('downside',.12,.12,(.8,0,-75,50,100)),('central',.17,RATE,(.9,1,-35,25,75)),('upside',.20,.09,(1,1,0,0,50))]
    out={}
    for name,margin,rate,inputs in settings:
        b=bridge(*inputs)
        out[name]={'margin':margin,'rate':rate,**b,**value(margin,rate,b['claims'],b['shares'])}
    return out


def equivalence(ev, claims, rate):
    factor=sum(1/(1+rate)**t for t in range(1,6))
    service=RIGHTS_LEASES/factor
    pv=sum(service/(1+rate)**t for t in range(1,6))
    return ev-claims, ev+pv-pv-claims


def check():
    out=results(); c=out['central']
    expected={'downside':(6.683385757331873,7.001816439628771),'central':(12.77387803780836,13.540587906279535),'upside':(18.302213743982303,19.405650799039798)}
    for key,(spot,forward) in expected.items():
        assert isclose(out[key]['current'],spot,abs_tol=1e-9)
        assert isclose(out[key]['conditional_12m'],forward,abs_tol=1e-9)
        rows=out[key]['rows']
        assert isclose(rows[-1]['fcff'],rows[-2]['fcff']*(1+G),abs_tol=1e-9)
    assert out['downside']['current']<c['current']<out['upside']['current']
    a,b=equivalence(c['ev'],c['claims'],RATE)
    assert isclose(a,b,abs_tol=1e-9)
    old=value(.18,.11226691146822723,-424.7003653317402,BASE_SHARES)
    assert isclose(old['current'],12.128286383023749,abs_tol=1e-9)
    assert isclose(old['conditional_12m'],12.900886039903694,abs_tol=1e-9)
    for row in [(258.645,185.493,14.786,7.983,50.383),(353.011,222.288,5.367,7.830,117.526),(403.015,223.377,4.902,7.555,167.181),(383.061,194.233,6.339,5.859,176.63)]:
        assert isclose(row[0]-sum(row[1:4]),row[4],abs_tol=1e-9)
    assert isclose(-67.869-51.721-16.600,-136.190,abs_tol=1e-9)
    assert isclose(48.420-20.367-2.893-4.007-.173,20.980,abs_tol=1e-9)
    try:
        value(.17,G,-1,300)
    except ValueError:
        pass
    else:
        raise AssertionError('terminal guard failed')
    return 'PASS: 19 arithmetic assertions plus invalid-discount guard; no economic assurance'


if __name__=='__main__':
    print(check())
    print(json.dumps({k:{x:v for x,v in d.items() if x!='rows'} for k,d in results().items()},indent=2))
