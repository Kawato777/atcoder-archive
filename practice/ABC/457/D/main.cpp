// https://atcoder.jp/contests/abc457/tasks/abc457_d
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

struct comp1 {
    bool operator()(const pair<ll, ll>& p1, const pair<ll, ll>& p2) const {
        if (p1.first == p2.first) {
            return p1.second > p2.second;
        } else {
            return p1.first > p2.first;
        }
    }
};

bool isOk(ll x, int n, ll k, vector<ll> A) {
    // ans を x以上にすることはできるか
    ll nk = 0;
    rep(i, 1, n + 1) {
        if (A[i] < x) {
            nk += (x - A[i] + i - 1) / i;
            if (nk > k) {
                return false;
            }
        }
    }
    return true;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    /* 解説 */
    int n;
    ll k;
    cin >> n >> k;

    vector<ll> A(n + 1, -1);
    A[0] = 0;
    rep(i, n) {
        ll a;
        cin >> a;
        A[i + 1] = a;
    }

    // 二分探索
    ll ok = 1, ng = A[1] + k + 1;

    while (ng - ok > 1) {
        ll m = ok + (ng - ok) / 2;
        if (isOk(m, n, k, A))
            ok = m;
        else
            ng = m;
    }

    cout << ok << "\n";

    /* 自力 */
    // int n;
    // ll k;
    // cin >> n >> k;
    // priority_queue<pair<ll, ll>, vector<pair<ll, ll>>, comp1> pq;
    // rep(i, n) {
    //     ll a;
    //     cin >> a;
    //     pq.push(make_pair(a, i + 1));
    // }

    // rep(i, k) {
    //     auto minpair = pq.top();
    //     pq.pop();
    //     minpair.first += minpair.second;
    //     pq.push(minpair);
    // }

    // cout << pq.top().first << "\n";

    return 0;
}
