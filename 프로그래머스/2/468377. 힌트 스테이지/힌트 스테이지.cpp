#include <string>
#include <vector>
#include <climits>
using namespace std;
int solution(vector<vector<int>> cost, vector<vector<int>> hint) {
    int N = cost.size();
    int M = hint.size();
    int mask = 1 << M;
    long long rlt = LLONG_MAX;
    for (int m = 0; m < mask; ++m)
    {
        long long result = 0;
        vector<int> hint_cnt(N, 0);
        for (int i = 0; i < M; ++i)
        {
            if ((m >> i) & 1)
            {
                for (int j = 1; j < hint[i].size(); ++j)
                {
                    ++hint_cnt[hint[i][j] - 1];
                }
                result += hint[i][0];
            }
        }
        for (int i = 0; i < N; ++i)
        {
            result += cost[i][min(hint_cnt[i], N - 1)];
        }
        rlt = min(rlt, result);
    }
    return rlt;
}