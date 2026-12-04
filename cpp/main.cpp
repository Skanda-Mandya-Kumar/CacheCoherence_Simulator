#include <vector>
#include <iostream>
#include <algorithm>
class MESI{std::vector<char> s;public: explicit MESI(int n):s(n,'I'){} void access(unsigned c,bool write){if(write){std::fill(s.begin(),s.end(),'I');s.at(c)='M';}else if(s.at(c)=='I'){bool shared=false;for(auto &v:s)if(v!='I'){v='S';shared=true;}s[c]=shared?'S':'E';}for(char v:s)std::cout<<v<<' ';std::cout<<'\n';}};
int main(){MESI m(4);m.access(0,false);m.access(1,false);m.access(1,true);m.access(2,false);}
