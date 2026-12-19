#include <cstdint>
#include <iostream>
#include <set>
#include <vector>
#include <unordered_set>
#include <numeric>
int main(){
 using U=uint64_t; const U L=U(1)<<57;
 std::set<U> s{1};
 for(U b=2;b*b*b*b<L;++b){U v=b*b*b*b;while(v<L){s.insert(v);if(v>(L-1)/b)break;v*=b;}}
 std::vector<U> v(s.begin(),s.end());std::unordered_set<U> t(v.begin(),v.end());
 for(U b=1;b*b*b<L;++b)t.insert(b*b*b);
 U pairs=0,sum=0,diff=0,ps=0,pd=0;
 for(size_t i=0;i<v.size();++i)for(size_t j=i;j<v.size();++j){++pairs;U a=v[i],b=v[j];if(t.count(a+b)){++sum;ps+=(std::gcd(a,b)==1);}if(t.count(b-a)){++diff;pd+=(std::gcd(a,b)==1);}}
 std::cout<<"S "<<s.size()<<" T "<<t.size()<<" pairs "<<pairs<<" sum "<<sum<<" difference "<<diff<<" primitive "<<ps<<" "<<pd<<"\n";
}
