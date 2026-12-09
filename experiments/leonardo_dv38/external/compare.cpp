#include <tight_inclusion/ccd.hpp>
#include <algorithm>
#include <array>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <limits>
using ticcd::Vector3; using ticcd::Scalar;
int main(){
 int id,z0,z1,b0,b1; int total=0,miss=0,over=0,late=0; double worst_early=0;
 const Scalar ms=.003010,tol=1e-6; const ticcd::Array3 err=ticcd::Array3::Constant(-1);
 std::cout<<std::setprecision(17);
 while(std::cin>>id>>z0>>z1>>b0>>b1){
  std::array<Vector3,6> p,q;
  for(int j=0;j<3;++j){double x=j==1?.04:0,y=j==2?.04:0;
   p[j]=Vector3(x,y,b0*1e-6);p[j+3]=Vector3(x,y,(b0+z0)*1e-6);
   q[j]=Vector3(x,y,b1*1e-6);q[j+3]=Vector3(x,y,(b1+z1)*1e-6);}
  bool hit=false;Scalar first=std::numeric_limits<Scalar>::infinity();
  auto keep=[&](bool h,Scalar t){if(h){hit=true;first=std::min(first,t);}};
  for(int side=0;side<2;++side)for(int j=0;j<3;++j){int a=3*side+j,b=3*(1-side);Scalar t=0,out=0;
   bool h=ticcd::vertexFaceCCD(p[a],p[b],p[b+1],p[b+2],q[a],q[b],q[b+1],q[b+2],err,ms,t,tol,1,-1,out);keep(h,t);}
  for(int a=0;a<3;++a)for(int b=0;b<3;++b){int c=(a+1)%3,d=b+3,e=(b+1)%3+3;Scalar t=0,out=0;
   bool h=ticcd::edgeEdgeCCD(p[a],p[c],p[d],p[e],q[a],q[c],q[d],q[e],err,ms,t,tol,1,-1,out);keep(h,t);}
  bool expected=z1<3010;double onset=expected?double(z0-3010)/(z0-z1):1.;
  miss+=expected&&!hit;over+=!expected&&hit;late+=expected&&hit&&(!std::isfinite(first)||first>onset+1e-12);if(expected&&hit)worst_early=std::max(worst_early,onset-first);++total;
  std::cout<<"CASE "<<id<<" expected="<<expected<<" hit="<<hit<<" toi="<<first<<" analytic="<<onset<<"\n";
 }
 std::cout<<"SUMMARY total="<<total<<" false_negative="<<miss<<" false_positive="<<over<<" late="<<late<<" worst_early="<<worst_early<<"\n";
 return total==60&&miss==0&&late==0?0:1;
}
