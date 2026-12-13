"""Generate planned fit identities only. Never call a model, access data or spend credits."""
import csv,itertools,sys
def fits():
    outers=['outer'+str(i) for i in range(1,6)]
    for split in outers+['final']:
        final=split=='final'
        for m in ['power','hingeFlux']:
            for part in ['resid1','resid2','resid3','refit']:
                yield ('E09' if final else 'E04',m,split,part)
        for feat in ['R','F','P','H','directF']:
            yield ('E09' if final else ('E05' if feat in ['R','F'] else 'E08'),'PFN_'+feat,split,'fit')
        for m in ['Cat_R','Cat_F','LightGBM_F','RealMLP_F']:
            stage='E09' if final else 'E07'
            for trial,inner in itertools.product(range(9),range(1,4)):
                yield (stage,m,split,('default' if not trial else 'trial'+str(trial))+'_inner'+str(inner))
            for refit in ['defaultRefit','selectedRefit']:
                yield (stage,m,split,refit)
    for feat in ['R','F']:
        yield ('E05','PFN_'+feat,'time','fit')
if __name__=='__main__':
    rows=sorted(fits())
    if len(set(rows))!=len(rows):raise ValueError('duplicate fit')
    w=csv.writer(sys.stdout,lineterminator='\n')
    w.writerow(['stage','model','split','part','child_id','status'])
    for r in rows:w.writerow([*r,'_'.join(r),'PLANNED_ONLY'])
