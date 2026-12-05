import os
for v in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'): os.environ[v]='1'
from fractions import Fraction as F
from math import comb,factorial
from itertools import product
from pathlib import Path
import json
out={}
def record(k,v): out[k]=str(v)
R=4096
Q=(2*R+1)**3
C=1+6*(3*R+1)*(1+4*R)
h=16*C*Q
T=64*h
B=2*((2*R+1)*h)**3
L0=16*(R+1)*h
A=(R+5)*(h+1);D=4*A+1
Kh=(2048*D*D+512+48)//49+8192*factorial(14)
for k,v in [('C',C),('Q',Q),('CQ',C*Q),('h',h),('T',T),('B',B),('L0',L0),('K',Kh)]: record(k,v)
assert F(5*3*128,4096)<F(1,2)
assert F(1,2)+F(1,8192)+F(1,32776)<1
record('torus_span',F(1,2)+F(1,8192)+F(1,32776))
record('contour_base',16*F(1,2)**16)
assert 16*F(1,2)**16==F(1,4096)
assert 96*65**3<=2**64
record('root_series',F(1,4095))
for k,v in [('rate_margin',F(1,2)-F(2128,8192)),('derivative_floor',F(2,3)-F(266,8192)),('capture',F(1,4)+F(1,32)),('child_reach',F(5,16)+F(3,256)),('extinction_margin',F(5,24)-F(1,16)),('residence',6+F(1,8)),('restricted_coefficient',F(3,1)/(F(1,2)-2*F(1,8))),('restart_exponent',F(9,5)-F(6,5)-F(3,10)),('localization_exponent',F(1,8)*F(5,6))]: record(k,v)
assert F(2,3)-F(266,8192)>F(1,2)
assert F(5,16)+F(3,256)<F(3,8)
assert F(6,5)**64>50000
record('batch_floor',(6**64)//(5**64))
record('batch_margin',F(6,5)**64-50000)
record('iid_scale',50000**8)
record('stages_q0_power',512//64)
record('skeleton_ratio',F(60,256))
for q in [2,3,5,7]:
 record('Cq_'+str(q),2*comb(2*q-1,q)*factorial(q)*2**q)
for power in [4,20,30]:
 eta=F(1,2**power)
 age=1-2/(1+eta)+1/(1+2*eta)
 assert age==2*eta*eta/((1+eta)*(1+2*eta))
 record('paired_age_'+str(power),age)
z=10**8
record('z',z);record('cluster_K',10000);record('ell',z*z)
record('log_T',10**10);record('log_T_over_power32',10**10-32*z)
record('overflow_log_envelope',-795898229841)
# Recompute the finite envelope using log(10)<7/3 and log(20)<3.
lr=F(420121,3)
lmu=14-z+3*lr
ln_tests=24+20*10**10
over=(10000+1)*lmu+ln_tests
native=-F(z*z,1000)+ln_tests
assert over==-795898229841 and native==-9799999999976
record('log_r_envelope',lr);record('log_mu_envelope',lmu)
record('native_log_envelope',native)
# Exact dual-track truth table: right ancestry and reflected left ancestry.
truth=0
maj=lambda a,b,c: int(a+b+c>=2)
for bits in product([0,1],repeat=10):
 ar1,ar2,b,bl1,bl2,a,sa,sb,sar,sbl=bits
 grant=sa*sb*sar*sbl
 na=maj(ar1,ar2,b)|grant
 nb=maj(bl1,bl2,a)|grant
 assert not na or ar1 or ar2 or sar
 assert not nb or bl1 or bl2 or sbl
 truth+=1
record('row_truth_inputs',truth)
# Planar protected coordinate faces for both sandwich endpoints.
n=0
for ext in product([0,1],repeat=2):
 u=(0,ext[0],0); w=(0,ext[1],0)
 assert (maj(*u)|maj(*w))==0
 n+=1
record('planar_face_inputs',n)
for area in range(1,4097):
 ceil3=(3*area+3)//4; floor8=area//8
 assert F(ceil3-floor8,area)>=F(5,8)
 assert F(ceil3-2*floor8,area)>=F(1,2)
record('rounded_areas',4096)
for H in range(1,201): assert H**H<=3**H*factorial(H)
record('boundary_depths',200)
for kval in range(1,33):
 bval=2**(kval-1)
 assert 16*kval+2<=18*2**(kval-1)
 assert 32*bval*bval*(16*kval+2)*F(1,2)**(16*kval)<=72*F(1,2)**(13*kval)
record('growth_tail_cases',32)
# Homogeneous pair p=0 or eta with equal weights: exact repeat-use covariance.
p=F(1,9)
record('reuse_mean',p/2);record('reuse_joint',p*p/2);record('reuse_covariance',p*p/4)
# Guard numerical towers by exponent arithmetic, without allocating the tower.
assert 4096**4>600
assert 10000-2*4020==1960
assert 10000-33==9967
record('support_exponent',1960);record('curvature_loss_exponent',9967)
# Fixed-stencil inverse design: all quantities are normalized by a, W or mu.
residual = F(530,4096)
assert residual < F(1,4)
record('skew_residual_over_a',residual)
record('skew_budget_slack',F(1,4)-residual)
# (530(1+R)-(513+17R)) = 17+513R, nonnegative for R>=1.
record('skew_residual_polynomial_constant',530-513)
record('skew_residual_polynomial_linear',530-17)
# a/[2(1+a)]-a/4 = a(1-a)/[4(1+a)] >= 0 on 0<a<=1.
record('skew_scale_margin_at_a1',F(1,4))
record('skew_capture',F(1,4)+2*F(1,64))
record('skew_capture_slack',F(5,16)-(F(1,4)+2*F(1,64)))
record('skew_child_edge',F(5,16)+F(3,4)*F(1,64))
record('skew_child_slack',F(3,8)-F(83,256))
assert F(9,32)<F(5,16) and F(83,256)<F(3,8)
record('skew_endpoint_exponent_over_muM',2*F(1,16))
record('skew_crossing_decay',1-F(1,8))
record('skew_path_polynomial_prefactor',4)
record('skew_clear_polynomial_prefactor',8)
sample_a=F(1,8);sample_h=sample_a/(4096*(1+1)**2)
record('skew_sample_h',sample_h)
record('skew_sample_J',(2/(sample_a*sample_h)).numerator)
# e>8/3: native slab tails have base <= 2s(3/8)^(2s).
tail_base=6*F(3,8)**6
tail_ratio=F(4,3)*F(3,8)**2
assert tail_base<1 and tail_ratio<1
record('skew_native_tail_base_s3',tail_base)
record('skew_native_tail_ratio_bound',tail_ratio)
record('skew_two_output_base_upper',2*F(3,8)**2)
record('skew_spatial_cutoff_derivative',F(15,8)*8)
record('skew_temporal_cutoff_derivative',F(15,8)*4/F(1,64))
record('skew_spatial_cutoff_slack',16-F(15,8)*8)
record('skew_temporal_cutoff_slack',512-F(15,8)*256)
record('skew_clearing_exponent_gap',F(1,2)-F(1,3))
assert F(15,8)*256<=512 and F(1,3)<F(1,2)
# Exact exponential certificates for the two-lane counterexample.
e2_upper=sum((F(2**j,factorial(j)) for j in range(6)),F(0))+F(2**6,factorial(6))/(1-F(2,7))
e_lower=sum((F(1,factorial(j)) for j in range(4)),F(0))
assert e2_upper<8 and e_lower==F(8,3)
record('packet_e2_upper',e2_upper)
record('packet_e_lower',e_lower)
eta=F(1,100);read=1000
occupation_bound=2*eta/(1+eta)
extinction_bound=eta*read*occupation_bound
tv_lower=1-extinction_bound
price_lower=F(1,8)*eta/(1+eta)
record('packet_P1_upper',occupation_bound)
record('packet_extinction_upper',extinction_bound)
record('packet_TV_lower',tv_lower)
record('packet_price_lower',price_lower)
record('packet_exponent_lower',read*price_lower)
record('packet_upper_bound_ceiling',2/e_lower)
record('packet_TV_gap',tv_lower-2/e_lower)
assert read*price_lower>1 and tv_lower>2/e_lower
record('all_assertions_passed',True)
Path(__file__).with_name('engine-a.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps(out,indent=2))

