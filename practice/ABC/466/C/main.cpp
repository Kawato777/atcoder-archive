// https://atcoder.jp/contests/abc466/tasks/abc466_c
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

/* 解説あり */
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;
    int l = 1, r = 2, ans = 0;
    string s;

    while (r <= n) {
        cout << "? " << l << " " << r << endl;
        cin >> s;
        if (s == "Yes") {
            r++;
        } else {
            ans += (r - l - 1);
            l++;
            if (l == r) r++;
        }
    }
    while (l < n) {
        ans += (r - l - 1);
        l++;
    }

    cout << "! " << ans << endl;

    return 0;
}

/* 自力（re,wa） */

// ll nCk(int n, int k) {
//     ll x = 1;  // n!の初期値
//     ll y = 1;  // (n-k)!の初期値
//     ll z = 1;  // k!の初期値

//     rep(i, n) x *= n - i;          // n!を計算
//     rep(i, n - k) y *= n - k - i;  // (n-k)!を計算
//     rep(i, k) z *= k - i;          // k!を計算

//     return (x / (y * z));  // 定義通りに計算
// }

// int main() {
//     ios::sync_with_stdio(false);
//     cin.tie(nullptr);

//     int n;
//     cin >> n;
//     // 1~x(x<=n)で1以下となる最大のxを探す（1個ずつ探すと2N回で終わらないから、二分探索？）
//     // 1~xまでは1以下が各組が1以下、2~yでyはx<y<=nで二分探索、そのようにminを1つずつあげてyがnになるまで再帰的に行う
//     // 回数は、元々出ていた組はカウントしないようにする、新しく増えたものと今までのやつ、新しく増えたもの同士の組み合わせの2つ
//     int countedNum = 0;
//     ll cnt = 0;
//     rep(k, 1, n) {
//         int ok = k, ng = n + 1;
//         while (ng - ok > 1) {
//             int i = k, j = min((ok + ng) / 2, n);
//             cout << "? " << i << " " << j << endl;
//             string result;
//             cin >> result;
//             if (result == "Yes") {
//                 ok = j;
//             } else {
//                 ng = j;
//             }
//         }
//         cnt += nCk(ok - countedNum, 2);
//         cnt += (ok - countedNum) * (countedNum - k + 1);
//         countedNum = ok;
//     }
//     cout << "! " << cnt << endl;
//     return 0;
// }
