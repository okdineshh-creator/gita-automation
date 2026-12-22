// signed-distance sculpting: prims are 24 floats: type,op,k, a3, b3, ra, rb, R9, h3, round
#include <math.h>
#include <stddef.h>
static inline float mx(float a,float b){return a>b?a:b;} static inline float mn(float a,float b){return a<b?a:b;}
static inline float cl(float x){return x<0?0:(x>1?1:x);}
static float rcone(const float*p,const float*a,const float*b,float r1,float r2){
  float ba[3]={b[0]-a[0],b[1]-a[1],b[2]-a[2]},pa[3]={p[0]-a[0],p[1]-a[1],p[2]-a[2]};
  float l2=ba[0]*ba[0]+ba[1]*ba[1]+ba[2]*ba[2],rr=r1-r2,a2=l2-rr*rr,il2=1.f/(l2+1e-12f);
  float y=pa[0]*ba[0]+pa[1]*ba[1]+pa[2]*ba[2],z=y-l2;
  float v[3]={pa[0]*l2-ba[0]*y,pa[1]*l2-ba[1]*y,pa[2]*l2-ba[2]*y};
  float x2=v[0]*v[0]+v[1]*v[1]+v[2]*v[2],y2=y*y*l2,z2=z*z*l2;
  float k=(rr>0?1.f:(rr<0?-1.f:0.f))*rr*rr*x2;
  if((z>0?1.f:(z<0?-1.f:0.f))*a2*z2>k) return sqrtf(x2+z2)*il2-r2;
  if((y>0?1.f:(y<0?-1.f:0.f))*a2*y2<k) return sqrtf(x2+y2)*il2-r1;
  return (sqrtf(mx(0,x2*a2*il2))+y*rr)*il2-r1;
}
static inline float prim(const float*q,const float*p){
  int t=(int)q[0]; const float*a=q+3,*b=q+6,*R=q+11,*h=q+20;
  if(t==1) return rcone(p,a,b,q[9],q[10]);
  float d[3]={p[0]-a[0],p[1]-a[1],p[2]-a[2]},l[3];
  for(int i=0;i<3;i++) l[i]=R[3*i]*d[0]+R[3*i+1]*d[1]+R[3*i+2]*d[2];
  if(t==0){ float u=l[0]/h[0],v=l[1]/h[1],w=l[2]/h[2],k0=sqrtf(u*u+v*v+w*w); u/=h[0];v/=h[1];w/=h[2]; float k1=sqrtf(u*u+v*v+w*w); return k0*(k0-1.f)/(k1+1e-9f); }
  if(t==2){ float r=q[23],x=fabsf(l[0])-h[0]+r,y=fabsf(l[1])-h[1]+r,z=fabsf(l[2])-h[2]+r,m=mn(mx(x,mx(y,z)),0); x=mx(x,0);y=mx(y,0);z=mx(z,0); return sqrtf(x*x+y*y+z*z)+m-r; }
  if(t==3) return l[2]; // half space below
  return 1e9f;
}
void sdf(const float*P,int n,const float*o,float s,const int*N,float*out){
  int nx=N[0],ny=N[1],nz=N[2];
  #pragma omp parallel for schedule(dynamic,2)
  for(int i=0;i<nx;i++) for(int j=0;j<ny;j++) for(int k=0;k<nz;k++){
    float p[3]={o[0]+i*s,o[1]+j*s,o[2]+k*s},d=1e9f;
    for(int m=0;m<n;m++){ const float*q=P+24*m; float e=prim(q,p),kk=q[2]; int op=(int)q[1];
      if(op==0){ if(kk<=0) d=mn(d,e); else { float h=mx(kk-fabsf(d-e),0)/kk; d=mn(d,e)-h*h*kk*.25f; } }
      else if(op==1){ e=-e; if(kk<=0) d=mx(d,e); else { float h=mx(kk-fabsf(d-e),0)/kk; d=mx(d,e)+h*h*kk*.25f; } }
      else { if(kk<=0) d=mx(d,e); else { float h=mx(kk-fabsf(d-e),0)/kk; d=mx(d,e)+h*h*kk*.25f; } } }
    out[((size_t)i*ny+j)*nz+k]=d; }
}
