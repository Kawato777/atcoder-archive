// https://atcoder.jp/contests/abc486/tasks/abc486_d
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

// pair<int, ll> battle(int level, ll hp, int battleNum, vector<pair<int, ll>> battles) {
//     if (hp < 0) {
//         return make_pair(level, -1);
//     } else {
//         if (battleNum == 0) {
//             return make_pair(level, hp);
//         } else {
//             auto noBattle = battle(level, hp, battleNum - 1, battles);
//             auto okBattle = battle(level - 1)
//             auto enemy = battles[battleNum - 1];
//             if (noBattle.first >= enemy.first) {
//                 if (noBattle.second - enemy.second >= 0) {
//                 } else {
//                     return make_pair(level, hp);
//                 }
//             } else {
//                 return make_pair(level, hp);
//             }
//         }
//     }
// }

pair<bool, ll> battle(int level, ll hp, int battleNum, vector<pair<int, ll>> battles) {
    pair<bool, ll> output;
    // n+1試合目
    if (battleNum > battles.size()) {
        if (hp >= 0) {
            output.first = true;
            output.second = hp;
        } else {
            output.first = false;
            output.second = -1;
        }

    } else {  // 1~n試合目
        if (hp < 0) {
            output.first = false;
            output.second = -1;
        } else {
            pair<int, ll> enemy = battles[battleNum - 1];
            if (level >= enemy.first) {
                auto noBattle = battle(level, hp, battleNum + 1, battles);
                auto okBattle = battle(level + 1, hp - enemy.second, battleNum + 1, battles);
                if (battleNum == battles.size()) {  // n試合目
                    output = okBattle;
                } else {
                    if (noBattle.first || okBattle.first) output.first = true;
                    if (noBattle.second < 0 && okBattle.second < 0)
                        output.second = -1;
                    else if (noBattle.second > 0 && okBattle.second > 0)
                        output.second = min(noBattle.second, okBattle.second);
                    else
                        output.second = max(noBattle.second, okBattle.second);
                }
            } else {
                if (battleNum == battles.size()) {  // n試合目
                    output.first = false;
                    output.second = -1;
                } else {
                    output = battle(level, hp, battleNum + 1, battles);
                }
            }
        }
    }
    return output;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;
    vector<pair<int, ll>> battles(n);
    cin >> battles;
    ll sum = 0;
    for (auto&& b : battles) sum += b.second;
    rep(i, battles[n - 1].second, sum) {
        auto result = battle(1, i, 1, battles);
        if (result.first) {
            cout << i;
            return 0;
        }
    }

    cout << -1;
    return 0;
}
