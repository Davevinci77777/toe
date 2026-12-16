"""EXPLORATORY diagnostic only (after frozen run; changes no verdict).
Why do baryon-tied models fail so hard here? Table2 columns: Name Dist Rad Vobs e_Vobs Vgas Vdisk SBdisk -- no bulge column, sample is Type<5 (early, bulge-heavy)."""
import json, numpy as np
o=json.load(open('results.json')); P=o['per_galaxy_params']; R=o['per_galaxy_chi2']
ups_m=[P[g]['mond_fixed'][0] for g in P]; ups_o=[P[g]['orig'][2] for g in P]
print('mond Ups: median',round(float(np.median(ups_m)),3),'at upper bound 2.0:',sum(u>1.99 for u in ups_m),'/44  at lower:',sum(u<0.11 for u in ups_m))
print('orig Ups: median',round(float(np.median(ups_o)),3),'at upper:',sum(u>1.99 for u in ups_o),'at lower:',sum(u<0.11 for u in ups_o))
print('orig r_s at lower bound 0.5:',sum(P[g]['orig'][1]<0.51 for g in P),' at upper 100:',sum(P[g]['orig'][1]>99 for g in P))
print('yukawa r_s at upper 100:',sum(P[g]['yukawa'][1]>99 for g in P),'/44 (massless limit preferred)')
print('universal r_s profile (kpc,total chi2) first 10:',[(round(v,2),round(c)) for v,c in o['rs_profile_curve'][:10]])
print('universal r_s profile at larger rs:',[(round(v,1),round(c)) for v,c in o['rs_profile_curve'][::8]])
print('a0 profile:',[(round(v),round(c)) for v,c in o['a0_profile_curve'][::4]])
for m in ['mond_fixed','yukawa','burk','orig']:
    tot=sum(R[g][m] for g in R); worst=sorted(R,key=lambda g:-R[g][m])[:5]
    print(m,'top5 galaxies share of total chi2',round(sum(R[g][m] for g in worst)/tot,3),worst)
print('median points/gal',float(np.median([R[g]['n'] for g in R])),'max',max(R[g]['n'] for g in R))
