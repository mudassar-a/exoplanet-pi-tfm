"""Review-only adapter for approved D data. It is not an execution permission.
API reference https://github.com/PriorLabs/TabPFN/blob/main/examples/tabpfn_for_regression.py
Independent glue, no downloaded weights, automatic model selection or example data.
"""
import hashlib
from pathlib import Path
import math
GRID=tuple(i/100 for i in range(1,100))
def pfn_quantiles(X_fit, residual, X_query, trend_query, locked_weights, approved_sha):
    """Inputs are fold-local matrices after the signed, access-controlled pipeline.
    Expects quantile-major return from the pinned version. Reject incompatible APIs.
    Only call offline after group disjointness, data provenance and approval checks.
    """
    import numpy as np
    import torch
    from tabpfn import TabPFNRegressor
    path=Path(locked_weights).resolve(strict=True)
    if path.name!='tabpfn-v2.5-regressor-v2.5_default.ckpt':
        raise ValueError('Unexpected checkpoint')
    with path.open('rb') as h:
        if hashlib.file_digest(h,'sha256').hexdigest()!=approved_sha:
            raise ValueError('Checkpoint mismatch')
    if not torch.cuda.is_available():raise RuntimeError('GPU unavailable. Stop.')
    if len(X_fit)!=len(residual) or not len(X_query) or not len(X_fit):
        raise ValueError('Missing paired rows')
    baseline=np.asarray(trend_query,dtype=float)
    if baseline.shape!=(len(X_query),) or not np.isfinite(baseline).all():
        raise ValueError('Invalid trend')
    reg=TabPFNRegressor(model_path=path,device='cuda',n_estimators=8,random_state=20261213)
    reg.fit(X_fit,residual)
    # Keep the quantile axis unambiguous even if exactly 99 planets are queried.
    parts=[]
    for start in range(0,len(X_query),98):
        batch=X_query[start:start+98]
        arr=np.asarray(reg.predict(batch,output_type='quantiles',quantiles=list(GRID)),dtype=float)
        if arr.shape!=(len(GRID),len(batch)) or not np.isfinite(arr).all():
            raise RuntimeError('Quantile contract failed. No fallback.')
        parts.append(arr.T)
    predictions=np.concatenate(parts,axis=0)+baseline[:,None]
    if not np.isfinite(predictions).all():raise ValueError('Invalid predictions')
    crossed=(np.diff(predictions,axis=1)<0).any(axis=1)
    return np.sort(predictions,axis=1),crossed
def loss(y,ordered):
    if not math.isfinite(y) or len(ordered)!=99 or not all(map(math.isfinite,ordered)):
        raise ValueError('Invalid score inputs')
    if any(a>b for a,b in zip(ordered,ordered[1:])):raise ValueError('Crossed quantiles')
    return math.fsum(2*(t-int(y<q))*(y-q) for t,q in zip(GRID,ordered))/99
def tsm_probability(radius,teq,jmag,rstar,ordered):
    """H sub-Neptune decision only. Log10 Earth-mass quantiles, solar stellar radius."""
    if not (1.6<=radius<4 and teq>0 and rstar>0 and all(map(math.isfinite,[teq,jmag,rstar]))):
        raise ValueError('Outside observing rule')
    if len(ordered)!=99 or not all(map(math.isfinite,ordered)):
        raise ValueError('Invalid mass grid')
    scale=1.26 if radius<2.75 else 1.28
    log_threshold=math.log10(scale*radius**3*teq/(90*rstar**2))-jmag/5
    return sum(q<log_threshold for q in ordered)/99
