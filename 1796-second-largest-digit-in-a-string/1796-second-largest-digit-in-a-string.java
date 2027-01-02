class Solution {
    public int secondHighest(String s) {
        int[] args = new int[26];

        for (char c : s.toCharArray())
        {
            if ('0' <= c && c <= '9')
            {
                args[c - '0']++;
            }
        }
        int chance = 1;

        for (int i = 9; i >= 0; i--)
        {
            if (args[i] != 0)
            {
                if (chance == 0)
                {
                    return i;
                }
                chance--;
            }
        }  
        
        return -1;
    }
}