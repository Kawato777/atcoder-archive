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

    int n;
    cin >> n;
    vector<int> A(n), B = {0};
    cin >> A;

    int q;
    cin >> q;
    ll ans = 0, sumx = 0;
    for (auto&& a : A) ans += a;
    sort(A.begin(), A.end());
    partial_sum(A.begin(), A.end(), back_inserter(B));
    map<ll, int> m;
    int min_pos = 0;
    rep(i, q) {
        ll x;
        cin >> x;
        sumx += x;
        if (x >= 0) {
            ans += x * n;
        } else {
            auto it = lower_bound(A.begin() + min_pos, A.end(), -sumx);
            ans = (B[n] - B[distance(A.begin() + min_pos, it)]) + (sumx * distance(it, A.end()));
            if (!m.empty()) {
                auto it2 = m.lower_bound(-sumx);
            }
            min_pos = distance(A.begin(), it);
        }

        cout << ans << "\n";
    }

    return 0;
}

/* 愚直解 */
// int main() {
//     ios::sync_with_stdio(false);
//     cin.tie(nullptr);

//     int n;
//     cin >> n;
//     vector<ll> A(n);
//     cin >> A;
//     int q;
//     cin >> q;
//     rep(i, q) {
//         ll x;
//         cin >> x;
//         for (auto&& a : A) a = max(a + x, (ll)0);
//         cout << reduce(A.begin(), A.end()) << "\n";
//     }

//     return 0;
// }
