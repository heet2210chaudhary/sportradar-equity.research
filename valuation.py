"""Frozen 28 Dec 2026 SRAD valuation reproduction (EUR m, USD/share).
Source: existing model, live Sheets readback; no live market data or independent audit.
Rights and leases are operating obligations: do not subtract those liabilities again.
"""
from math import isclose
from statistics import median
import json

RISK_FREE, ERP, RAW_BETA = .032568, .0484, 1.6868400883157524
BETA = 2/3*RAW_BETA+1/3
WACC = RISK_FREE+BETA*ERP
G, ROIIC, TAX, FX, REFERENCE = .025, .12, .25, 1.0677, 13.67
BASE_REVENUE = 1523.6296803652967
CONTINUING_BASE = 1437.8333333333333
HISTORICAL = [(2023,877.621,166.799,50.383,41.177,2.596,7.677),
              (2024,1106.556,222.418,117.526,39.187,2.483,9.333),
              (2025,1289.965,296.787,167.181,54.877,2.451,8.833)]

def historical_fcff():
    return [dict(year=y,revenue=r,ebitda=e,issuer_fcf=f,sbc=s,fcff=f-s+(i-c)*(1-TAX))
            for y,r,e,f,s,i,c in HISTORICAL]

def forecast():
    rows=[]; prev=CONTINUING_BASE
    for n in range(5):
        growth=(.11,.10,.09,.08,.07)[n]; r=prev*(1+growth)
        margin=(.245,.255,.265,.275,.28)[n]; e=r*margin
        sbc=r*(.04,.04,.039,.038,.038)[n]; reserve=r*(.012,.01,.009,.008,.008)[n]
        other_da=r*(.052,.05,.049,.048,.047)[n]
        rights_amort=(345,355,365,380,395)[n]; da=other_da+rights_amort
        rights_interest=(100,102,104,106,108)[n]; lease_interest=(4,4,4.2,4.4,4.6)[n]
        ebit=e-sbc-reserve-other_da; nopat=(ebit-rights_interest-lease_interest)*(1-TAX)
        wc=.04*(r-prev); rights_principal=(275,300,330,360,390)[n]; intangible=rights_principal+.03*r
        capex=.005*r; lease=(8,8.5,9,9.5,10)[n]; licensor=.005*r
        reinvest=wc+intangible+capex+lease+licensor-da
        fcff=nopat-reinvest
        rows.append(dict(year=2027+n,revenue=r,ebitda=e,margin=margin,sbc=sbc,reserve=reserve,ebit=ebit,nopat=nopat,da=da,working_capital=wc,rights_principal=rights_principal,rights_interest=rights_interest,lease_interest=lease_interest,intangible=intangible,capex=capex,lease_principal=lease,licensor=licensor,reinvestment=reinvest,fcff=fcff))
        prev=r
    return rows

def equity_bridge():
    # These are original model estimates, not actual FY26 balances.
    repurchase=(408/FX)-352.224
    cash=190.143-1.2852522831049953+170*.95/FX+50/FX-repurchase
    reserve=.05*BASE_REVENUE; img=50/FX/(1+WACC)
    shares=217.737+783.671/10-repurchase*FX/12.75
    net=cash-reserve+img-.001
    return dict(cash=cash,reserve=reserve,excess=cash-reserve,img=img,debt=0,nci=.001,net=net,shares=shares)

def value(wacc=WACC,g=G,roiic=ROIIC):
    if not 0<=g<wacc or roiic<=g or not wacc>0: raise ValueError('Require WACC > g >= 0 and ROIIC > g')
    f=forecast(); b=equity_bridge(); pv=sum(x['fcff']/(1+wacc)**(i+1) for i,x in enumerate(f))
    terminal_nopat=f[-1]['nopat']*(1+g); terminal_fcff=terminal_nopat*(1-g/roiic)
    tv=terminal_fcff/(wacc-g); pvtv=tv/(1+wacc)**5; ev=pv+pvtv; eq=ev+b['net']
    price=eq/b['shares']*FX; target=price*(1+WACC) # fixed base cost-of-equity roll convention
    implied=((REFERENCE/FX*b['shares']-b['net'])-pv)*(1+wacc)**5*(wacc-g)
    return dict(wacc=wacc,g=g,roiic=roiic,reinvestment_rate=g/roiic,pv_explicit=pv,terminal_fcff=terminal_fcff,tv=tv,pv_tv=pvtv,ev=ev,equity=eq,price=price,target=target,return_to_target=target/REFERENCE-1,tv_share=pvtv/ev,implied_terminal_fcff=implied,reverse_uplift=implied/terminal_fcff-1)

def comparables():
    b=equity_bridge(); peer_rev=median([3.0547488102795324,2.039987811253635]); peer_ebitda=median([12.875629817597074,5.8512172134087965]);
    return dict(revenue_multiple=peer_rev,ebitda_multiple=peer_ebitda,revenue_price=(peer_rev*1455.738+b['net'])/b['shares']*FX,ebitda_price=(peer_ebitda*333.884+b['net'])/b['shares']*FX)

def validate():
    v=value(); b=equity_bridge(); c=comparables(); f=forecast()
    checks=[(WACC,.10313004018298828),(b['cash'],357.04128691329845),(b['net'],323.31040160636564),(b['shares'],293.5997521411765),(v['pv_explicit'],735.2416718119517),(v['terminal_fcff'],183.1399609827665),(v['pv_tv'],1434.9326346979387),(v['ev'],2170.1743065098904),(v['equity'],2493.484708116256),(v['price'],9.067765226094508),(v['target'],10.002924218231538),(v['return_to_target'],-.26825718959535205),(v['implied_terminal_fcff'],344.66015065055655),(v['reverse_uplift'],.8819494598614068),(historical_fcff()[-1]['fcff'],107.5175),(c['revenue_price'],14.661290760380382),(c['ebitda_price'],12.544786271088427),(value(.08)['price'],12.26590435052917),(value(.12)['price'],7.710141520561166)]
    checks += [(row['fcff'],expected) for row,expected in zip(f,[165.60194458333325,182.25982562500013,196.86559047500003,218.66257666025012,230.38513471949065])]
    for actual,expected in checks: assert isclose(actual,expected,rel_tol=1e-10,abs_tol=1e-8),(actual,expected)
    for invalid in [(.025,.025,.12),(.10,.025,.02)]:
        try: value(*invalid)
        except ValueError: pass
        else: raise AssertionError('invalid terminal inputs accepted')
    return len(checks)+2

if __name__=='__main__':
    print(json.dumps(dict(vintage='2026-12-28',reference=REFERENCE,valuation=value(),bridge=equity_bridge(),peers=comparables(),historical=historical_fcff(),forecast=forecast(),checks_passed=validate()),indent=2))
