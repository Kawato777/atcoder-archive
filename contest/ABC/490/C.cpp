// template: https://github.com/Kawato777/atcoder-archive/blob/main/base.cpp
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

// ---- ループ: rep(i, n) で [0, n)、rep(i, l, r) で [l, r) ----
#define REP2(i, n) for (ll i = 0; i < (ll)(n); ++i)
#define REP3(i, l, r) for (ll i = (ll)(l); i < (ll)(r); ++i)
#define REP_SELECT(_1, _2, _3, NAME, ...) NAME
#define rep(...) REP_SELECT(__VA_ARGS__, REP3, REP2)(__VA_ARGS__)

// ---- デバッグ: dbg(x, v) は LOCAL のときだけ標準エラーに出す（提出時は何もしない）----
#ifdef LOCAL
#include "debug.hpp"
#else
#define dbg(...) ((void)0)
#endif

// ---- 定数 ----
constexpr int inf = 1073741823;  // int 用の大きな値（2^30 - 1）。inf + inf でも int に収まる
constexpr ll infl = 1LL << 60;   // long long 用の大きな値。infl + infl でも long long に収まる
constexpr int dx[4] = {1, 0, -1, 0};
constexpr int dy[4] = {0, 1, 0, -1};

// ---- 入力: cin >> v で vector を、cin >> p で pair をまとめて読む ----
template <class T, class U>
istream& operator>>(istream& is, pair<T, U>& p);
template <class T>
istream& operator>>(istream& is, vector<T>& v);
template <class T, class U>
istream& operator>>(istream& is, pair<T, U>& p) { return is >> p.first >> p.second; }
template <class T>
istream& operator>>(istream& is, vector<T>& v) {
    for (auto& x : v) is >> x;
    return is;
}

// ---- 更新: 小さく（大きく）なったときだけ代入し、代入したかを返す ----
template <class T>
bool chmin(T& a, const T& b) { return b < a ? (a = b, true) : false; }
template <class T>
bool chmax(T& a, const T& b) { return a < b ? (a = b, true) : false; }

// ---- 整数の割り算: 負の数でも数学的な floor / ceil を返す（b != 0）----
ll floor_div(ll a, ll b) { return a / b - (a % b != 0 && ((a < 0) != (b < 0))); }
ll ceil_div(ll a, ll b) { return a / b + (a % b != 0 && ((a < 0) == (b < 0))); }

// ---- グリッド: (i, j) が H×W の内側か ----
bool is_in_grid(ll i, ll j, ll h, ll w) { return 0 <= i && i < h && 0 <= j && j < w; }

// ---- 出力: yes_no は Yes / No、YES_NO は YES / NO ----
void yes_no(bool ok) { cout << (ok ? "Yes" : "No") << '\n'; }
void YES_NO(bool ok) { cout << (ok ? "YES" : "NO") << '\n'; }

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    ll w;
    cin >> w;

    vector<string> S(2);
    cin >> S[0] >> S[1];
    vector<vector<bool>> isChecked(2, vector<bool>(w, false));

    ll ans = 0;

    rep(i, 2) {
        rep(j, w) {
            if (isChecked[i][j] == true) continue;
            isChecked[i][j] = true;
            if (S[i][j] == '#')
                continue;
            else {
                vector<ll> countlist(2, 0);
                if ((i + j) % 2 == 0)
                    countlist[0]++;
                else
                    countlist[1]++;
                queue<pair<ll, ll>> que;
                rep(k, 4) {
                    if (is_in_grid(i + dx[k], j + dy[k], 2, w) && !isChecked[i + dx[k]][j + dy[k]]) que.push({i + dx[k], j + dy[k]});
                }
                while (!que.empty()) {
                    pair<ll, ll> p = que.front();
                    que.pop();
                    ll f = p.first, s = p.second;
                    if (isChecked[f][s] == true) continue;
                    isChecked[f][s] = true;
                    if (S[f][s] == '#') continue;
                    if ((f + s) % 2 == 0)
                        countlist[0]++;
                    else
                        countlist[1]++;
                    rep(k, 4) {
                        if (is_in_grid(f + dx[k], s + dy[k], 2, w) && !isChecked[f + dx[k]][s + dy[k]]) que.push({f + dx[k], s + dy[k]});
                    }
                }
                ans += max(countlist[0], countlist[1]);
            }
        }
    }

    cout << ans << "\n";

    return 0;
}
