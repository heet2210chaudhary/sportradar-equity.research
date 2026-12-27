"""Historical Method A, replicated for audit only; not economically validated."""
from math import isclose
from validation_model import GROWTH, G, BASE_REVENUE, FX, BASE_SHARES
WACC=.094417156058
CLAIMS=1158.956216915


def archived_value(scenario='base'):
    shifts={'bear':(-.02,-.01,-.02,-.04,1.3,.01),'base':(0,0,0,0,1.1,0),'bull':(.02,.01,.01,.03,.8,0)}
    growth_start,growth_end,margin_start,margin_end,intensity,extra=shifts[scenario]
    prior=BASE_REVENUE
    cash=[]
    for i,growth in enumerate(GROWTH):
        w=min(i,9)/9
        if i<10:
            growth+=growth_start+(growth_end-growth_start)*w
        revenue=prior*(1+growth)
        margin=.25+.05*w+margin_start+(margin_end-margin_start)*w
        sbc=.04-.01*w
        da=.052-.012*w
        exceptions=.008-.003*w
        nopat=revenue*(margin-sbc-da-exceptions)*.845
        reinvestment=(revenue-prior)*(intensity+.12+.05)+revenue*extra
        cash.append(nopat-reinvestment)
        prior=revenue
    ev=sum(f/(1+WACC)**t for t,f in enumerate(cash[:-1],1))+cash[-1]/(WACC-G)/(1+WACC)**10
    return (ev-CLAIMS)*FX/BASE_SHARES,(ev*(1+WACC)-cash[0]-CLAIMS)*FX/BASE_SHARES


if __name__=='__main__':
    expected={'bear':3.636471273,'base':9.439474184,'bull':15.158667828}
    for scenario,target in expected.items():
        v,forward=archived_value(scenario)
        assert isclose(v,target,abs_tol=1e-6)
        print(scenario,round(v,6),round(forward,6))
    assert isclose(archived_value()[1],10.7801967155,abs_tol=1e-6)
    print('PASS: four archival arithmetic checks; assumptions remain withdrawn')
