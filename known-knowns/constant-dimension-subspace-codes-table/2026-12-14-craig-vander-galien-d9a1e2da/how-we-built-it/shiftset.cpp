// Independent translates of a fixed Singer line in a cyclic group.
// Tabu swaps at fixed cardinality, lifted from possible cyclic quotients.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
using List=vector<int>;
struct Graph{
    int n;List D;
    vector<List> adj;
    Graph(int m,List d):n(m),D(d){
        set<int> diff;
        for(int x:D)for(int y:D)if(x!=y)diff.insert((x+n-y%n)%n);
        assert(!diff.count(0));adj.resize(n);
        for(int i=0;i<n;i++)for(int z:diff)adj[i].push_back((i+z)%n);
    }
    void check(List C){
        vector<int> a(n);
        for(int i:C)for(int d:D)assert(!a[(i+d)%n]++);
    }
};
struct Search{
    Graph&g;int n;
    mt19937 rng;
    vector<uint8_t> inner,touch;
    List S,best,tabu;int err=0,step=0;
    Search(Graph&g,int seed,List s):g(g),n(g.n),rng(seed),inner(n),touch(n),best(s),tabu(n){g.check(s);}
    void put(int x){
        S.push_back(x);inner[x]=1;err+=touch[x];
        for(int y:g.adj[x])++touch[y];
    }
    void take(int j){
        int x=S[j];S[j]=S.back();S.pop_back();err-=touch[x];inner[x]=0;
        for(int y:g.adj[x])--touch[y];
        tabu[x]=step+1+rng()%max(2,n/18);
    }
    void clear(){
        while(S.size())take(0);
        fill(tabu.begin(),tabu.end(),0);
    }
    int choose(bool forbid){
        int low=100,k=0;int cand[840];
        for(int i=0;i<n;i++)if(!inner[i]&&(!forbid||step>=tabu[i]||touch[i]+err==0)){
            if(touch[i]<low)low=touch[i],k=0;
            if(touch[i]==low)cand[k++]=i;
        }
        if(k==0)return choose(false);
        return cand[rng()%k];
    }
    void run(int budget){
        while(step<budget&&int(best.size())<n/int(g.D.size())){
            clear();
            if(!best.empty()&&rng()%4!=0){
                for(int x:best)put(x);
                int t=1+rng()%max(1,int(S.size()/4));
                while(t--)take(rng()%S.size());
            }
            while(S.size()<=best.size()&&int(S.size())<n){
                put(choose(false));if(!err&&S.size()>best.size())best=S;
            }
            int last=step,record=err;
            int patience=50+rng()%max(10,n*2);
            while(step<budget&&step-last<patience){
                ++step;
                if(!err){
                    best=S;if(int(best.size())>=n/int(g.D.size()))break;
                    put(choose(false));last=step;record=err;
                    continue;
                }
                int v[840],k=0,high=0;bool steep=rng()%4;
                for(int i=0;i<int(S.size());++i)if(touch[S[i]]){
                    if(!steep||touch[S[i]]>=high){
                        if(steep&&touch[S[i]]>high)high=touch[S[i]],k=0;
                        v[k++]=i;
                    }
                }
                assert(k);take(v[rng()%k]);put(choose(true));
                if(err<record)record=err,last=step;
            }
        }
        g.check(best);
    }
};
int main(int argc,char**argv){
    assert(argc==5);
    int q,n,k,reps=atoi(argv[1]),steps=atoi(argv[2]),seed=atoi(argv[3]);
    assert(cin>>q>>n>>k);
    vector<List> D(k),best(k);
    vector<array<int,3>> todo;
    for(int i=0;i<k;i++){
        D[i].resize(q+1);for(int&x:D[i])assert(cin>>x);
        int l;assert(cin>>l);best[i].resize(l);for(int&x:best[i])assert(cin>>x);
        for(int m=q+1;m<=n;m++)if(n%m==0){
            set<int> t;for(int x:D[i])t.insert(x%m);if(int(t.size())!=q+1)continue;
            if((m/(q+1))*(n/m)<=l)continue;
            for(int trial=0;trial<(m==n?reps:max(1,reps/2));trial++)todo.push_back({i,m,trial});
        }
    }
    vector<List> found(todo.size());
    #pragma omp parallel for schedule(dynamic)
    for(int j=0;j<int(todo.size());j++){
        auto [i,m,t]=todo[j];
        Graph g(m,D[i]);Search s(g,seed+j,m==n?best[i]:List{});
        s.run(min(steps,max(500,int(1LL*steps*m/n))));
        for(int v:s.best)for(int a=0;a<n;a+=m)found[j].push_back(a+v);
    }
    for(int j=0;j<int(todo.size());j++){
        int i=todo[j][0];
        if(found[j].size()>best[i].size())best[i]=found[j];
    }
    ofstream out(argv[4]);assert(out);
    for(int i=0;i<k;i++){
        Graph(n,D[i]).check(best[i]);cout<<" "<<best[i].size();out<<best[i].size();
        sort(best[i].begin(),best[i].end());for(int x:best[i])out<<" "<<x;out<<"\n";
    }
    out.close();assert(out);cout<<endl;
}
