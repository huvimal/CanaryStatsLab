import math
import numpy as np
from common import *

def alarms(differences,adjusted,alpha=.05):
    looks=[50,100,150,200,250]
    for n in looks:
        # Differences in [-1,1]; one-sided Hoeffding bound and predeclared union correction.
        p=alpha/len(looks) if adjusted else alpha;radius=math.sqrt(2*math.log(1/p)/n)
        if differences[:n].mean()>radius:return True
    return False
def run():
    r=rng(80);rows=[]
    for effect in [0,.2]:
        naive=0;corrected=0
        for _ in range(400):
            baseline=r.random(250)<.5;candidate=r.random(250)<(.5+effect);diff=candidate.astype(float)-baseline.astype(float)
            naive+=alarms(diff,False);corrected+=alarms(diff,True)
        rows.append({'injected_accuracy_gain':effect,'uncorrected_alarm_fraction':naive/400,'five_look_union_corrected_alarm_fraction':corrected/400})
    return {'simulation':rows,'interim_sample_sizes':[50,100,150,200,250],
            'checks':[check(not alarms(np.zeros(250),True),'Identical systems never trigger positive improvement'),check(alarms(np.ones(250),True),'Clear bounded improvement triggers')],
            'scope':'Predeclared sequential-look simulation using conservative Hoeffding bounds for independent bounded trials. No actual rollout, rollback automation or real-service decision guarantee.'}
