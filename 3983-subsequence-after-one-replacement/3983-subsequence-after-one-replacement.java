class Solution {
    public boolean canMakeSubsequence(String s, String t) {
        int l1 = t.length();
        int l2 = s.length();

        if (l1 < l2) return false;

        int[][] dp = new int[l1 + 1][2];

        for (int i = 0; i < l1; i++)
        {
            if (dp[i][0] == l2) return true;
            if (dp[i][1] == l2) return true;
            dp[i + 1][0] = dp[i][0];
            dp[i + 1][1] = dp[i][1];

            if (s.charAt(dp[i][0]) == t.charAt(i))
            {
                dp[i + 1][0]++;
            }
            if (s.charAt(dp[i][1]) == t.charAt(i))
            {
                dp[i + 1][1]++;
            }
            dp[i + 1][1] = Math.max(
                dp[i][0] + 1,
                dp[i + 1][1]
            );


        }


        return dp[l1][0] == l2 || dp[l1][1] == l2;
    }
}