
#include <iostream>
#include <vector>
#include <climits>
using namespace std;

int N, M;
vector<vector<int>> g;
int s1, s2, town;
vector<int> res1, res2;

void dfs1(int u, int target, int visited){
    if(u == target){
        res1.push_back(visited);
        return;
    }
    for(int v : g[u]){
        if(visited & (1 << (v - 1))) continue;
        dfs1(v, target, visited | (1 << (v - 1)));
    }
}

void dfs2(int u, int target, int visited){
    if(u == target){
        res2.push_back(visited);
        return;
    }
    for(int v : g[u]){
        if(visited & (1 << (v - 1))) continue;
        dfs2(v, target, visited | (1 << (v - 1)));
    }
}

int main(){
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    if(!(cin >> N >> M)) return 0;
    g.assign(N + 1, {});
    for(int i = 0; i < M; ++i){
        int a, b; cin >> a >> b;
        g[a].push_back(b);
        g[b].push_back(a);
    }

    cin >> s1 >> s2;
    cin >> town;

    res1.clear(); res2.clear();
    dfs1(s1, town, 1 << (s1 - 1));
    dfs2(s2, town, 1 << (s2 - 1));

    int best = INT_MAX;
    int tbit = 1 << (town - 1);

    for(int m1 : res1){
        if(!(m1 & tbit)) continue;
        for(int m2 : res2){
            if(!(m2 & tbit)) continue;
            if((m1 & m2) == tbit){
                int cnt = __builtin_popcount(m1) + __builtin_popcount(m2) - 1;
                if(cnt < best) best = cnt;
            }
        }
    }

    if(best == INT_MAX) cout << "Impossible\n";
    else cout << best << "\n";
    return 0;
}
