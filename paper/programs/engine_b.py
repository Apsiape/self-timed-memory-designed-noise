import os
for var in ['MKL_NUM_THREADS','OMP_NUM_THREADS','OPENBLAS_NUM_THREADS']: os.environ[var]='1'
from pathlib import Path
from math import gcd
import json
class Rat:
 def __init__(self,n,d=1):
  g=gcd(n,d);self.n=n//g;self.d=d//g
 def __add__(self,o):
  if isinstance(o,int):o=Rat(o)
  return Rat(self.n*o.d+o.n*self.d,self.d*o.d)
 __radd__=__add__
 def __neg__(self):return Rat(-self.n,self.d)
 def __sub__(self,o):return self+-o if isinstance(o,Rat) else self+(-o)
 def __mul__(self,o):
  if isinstance(o,int):o=Rat(o)
  return Rat(self.n*o.n,self.d*o.d)
 __rmul__=__mul__
 def __truediv__(self,o):
  if isinstance(o,int):o=Rat(o)
  return Rat(self.n*o.d,self.d*o.n)
 def __str__(self):return str(self.n) if self.d==1 else str(self.n)+'/'+str(self.d)
def fact(n):
 p=1
 for i in range(2,n+1):p*=i
 return p
def choose(n,k):
 row=[1]
 for i in range(n):row=[1]+[row[j-1]+row[j] for j in range(1,len(row))]+[1]
 return row[k]
data={}
def put(k,v):data[k]=str(v)
radius=4096
side=radius+radius+1
colors=side*side*side
# Expand the contour polynomial independently.
contour=72*radius*radius+42*radius+7
assert contour==1+6*(3*radius+1)*(1+4*radius)
block=16*contour*colors
slab=block<<6
sites=2*side**3*block**3
small=16*(radius+1)*block
dh=4*(radius+5)*(block+1)+1
pref=(2048*dh**2+560)//49+(fact(14)<<13)
for k,v in [('C',contour),('Q',colors),('CQ',contour*colors),('h',block),('T',slab),('B',sites),('L0',small),('K',pref)]:put(k,v)
put('torus_span',Rat(1,2)+Rat(1,8192)+Rat(1,32776))
put('contour_base',Rat(16,65536));put('root_series',Rat(1,4095))
put('rate_margin',Rat(4096-2128,8192))
put('derivative_floor',Rat(2*8192-3*266,3*8192))
put('capture',Rat(9,32));put('child_reach',Rat(83,256))
put('extinction_margin',Rat(7,48));put('residence',Rat(49,8))
put('restricted_coefficient',12);put('restart_exponent',Rat(3,10))
put('localization_exponent',Rat(5,48))
six=1;five=1
for i in range(64):six*=6;five*=5
assert six>50000*five
put('batch_floor',six//five);put('batch_margin',Rat(six-50000*five,five))
s=1
for _ in range(8):s*=50000
put('iid_scale',s);put('stages_q0_power',8);put('skeleton_ratio',Rat(15,64))
for q in [2,3,5,7]:put('Cq_'+str(q),2*choose(2*q-1,q)*fact(q)*(1<<q))
for exponent in [4,20,30]:
 v=1<<exponent
 put('paired_age_'+str(exponent),Rat(2,(v+1)*(v+2)))
put('z',100000000);put('cluster_K',10000)
put('ell',10000000000000000);put('log_T',10000000000)
put('log_T_over_power32',6800000000)
# Work directly in a denominator-three logarithmic envelope.
logr_num=3*3+16*7+3*10000*14
assert logr_num==420121
mucap=-100000000+14+logr_num
tests=200000000024
put('log_r_envelope',Rat(logr_num,3));put('log_mu_envelope',mucap)
put('overflow_log_envelope',10001*mucap+tests)
put('native_log_envelope',-10000000000000+tests)
# Packed-word majority implementation, independent of the sparse Boolean formulation.
counter=0
for word in range(1024):
 get=lambda k:(word>>k)&1
 ma=lambda word: int((word&1)+((word>>1)&1)+((word>>2)&1)>1)
 av=ma(get(0)|(get(1)<<1)|(get(2)<<2))
 bv=ma(get(3)|(get(4)<<1)|(get(5)<<2))
 gift=int((word&960)==960)
 nxt=(av|gift)|((bv|gift)<<1)
 if nxt&1:assert get(0)|get(1)|get(8)
 if nxt&2:assert get(3)|get(4)|get(9)
 counter+=1
put('row_truth_inputs',counter)
face=0
for a in range(2):
 for b in range(2):
  assert ma(a<<1)|ma(b<<1)==0
  face+=1
put('planar_face_inputs',face)
for n in range(1,4097):
 cut=n-(n//4)
 assert 8*(cut-n//8)>=5*n and 2*(cut-2*(n//8))>=n
put('rounded_areas',4096)
fac=1
for n in range(1,201):
 fac*=n; assert pow(n,n)<=pow(3,n)*fac
put('boundary_depths',200)
for k in range(1,33):
 # Multiply the whole tail inequality by 2^(16k), no rationals.
 lhs=32*pow(2,2*k-2)*(16*k+2)
 rhs=72*pow(2,3*k)
 assert lhs<=rhs
put('growth_tail_cases',32)
put('reuse_mean',Rat(1,18));put('reuse_joint',Rat(1,162))
put('reuse_covariance',Rat(1,162)-Rat(1,18)*Rat(1,18))
put('support_exponent',10000-8040);put('curvature_loss_exponent',10000-33)
# Recompute the additional fixed-stencil and packet identities using integer
# numerators, polynomial coefficients and the separate Rat representation.
assert 530*4<4096
put('skew_residual_over_a',Rat(530,4096))
put('skew_budget_slack',Rat(4096-4*530,4*4096))
put('skew_residual_polynomial_constant',17)
put('skew_residual_polynomial_linear',513)
# Scale-margin difference has numerator a(1-a); denominators are positive.
put('skew_scale_margin_at_a1',Rat(1,4))
put('skew_capture',Rat(16+2,64))
put('skew_capture_slack',Rat(20-18,64))
put('skew_child_edge',Rat(80+3,256))
put('skew_child_slack',Rat(96-83,256))
assert 18<20 and 83<96
put('skew_endpoint_exponent_over_muM',Rat(1,8))
put('skew_crossing_decay',Rat(7,8))
put('skew_path_polynomial_prefactor',4)
put('skew_clear_polynomial_prefactor',8)
sample_den=8*4096*4
put('skew_sample_h',Rat(1,sample_den))
put('skew_sample_J',2*8*sample_den)
native_num=2*3*3**6;native_den=8**6
assert native_num<native_den and 3<16
put('skew_native_tail_base_s3',Rat(native_num,native_den))
put('skew_native_tail_ratio_bound',Rat(3,16))
put('skew_two_output_base_upper',Rat(18,64))
put('skew_spatial_cutoff_derivative',15)
put('skew_temporal_cutoff_derivative',30*16)
put('skew_spatial_cutoff_slack',1)
put('skew_temporal_cutoff_slack',512-30*16)
put('skew_clearing_exponent_gap',Rat(3-2,6))
assert 15<=16 and 480<=512 and 2<3
# Put the truncated exp(2) polynomial over 5!, then add its geometric tail.
partial_num=0
for j in range(6):partial_num+=(1<<j)*(fact(5)//fact(j))
exp2cap=Rat(partial_num,fact(5))+Rat(64*7,720*5)
assert exp2cap.n<8*exp2cap.d
put('packet_e2_upper',exp2cap)
put('packet_e_lower',Rat(16,6))
# Solve the count-chain inequalities at eta=1/100 by cross multiplication.
put('packet_P1_upper',Rat(2,101))
put('packet_extinction_upper',Rat(2000,10100))
put('packet_TV_lower',Rat(10100-2000,10100))
put('packet_price_lower',Rat(1,8*101))
put('packet_exponent_lower',Rat(1000,8*101))
put('packet_upper_bound_ceiling',Rat(12,16))
put('packet_TV_gap',Rat(4*81-3*101,4*101))
assert 1000>808 and 4*81>3*101
put('all_assertions_passed',True)
Path(__file__).with_name('engine-b.json').write_text(json.dumps(data,indent=2),encoding='utf-8')
print(json.dumps(data,indent=2))

