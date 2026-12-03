class UF {
    public boolean isWritten = false;
    public char letter; 
    public int index; 
    public int[] charP = new int[26];

    public UF parent;

    public UF(char let, int index) {
        this.letter = let;
        this.index = index;
        this.parent = this;
        charP[let - 'a'] = 1;
    }
    public static void union(UF a, UF b)
    {
        a = a.find();
        b = b.find();
        if (a == b) return;
        if (a.letter < b.letter) {
            b.parent = a;
            for (int i = 0; i < 26; i++)
            {
                a.charP[i] += b.charP[i];
            }
        }
        else if (a.letter > b.letter)
        {
            a.parent = b;
            for (int i = 0; i < 26; i++)
            {
                b.charP[i] += a.charP[i];
            }
        }
        else
        {
            if (a.index < b.index)
            {
                b.parent = a;
                for (int i = 0; i < 26; i++)
                {
                    a.charP[i] += b.charP[i];
                }
            }
            else if (a.index > b.index)
            {
                a.parent = b;
                for (int i = 0; i < 26; i++)
                {
                    b.charP[i] += a.charP[i];
                }
            }
        }
    }
    public UF find() {
        if (this.parent == this)
        {
            return this;
        }
        parent = this.parent.find();
        return parent;
    }
}
class Solution {
    public String smallestStringWithSwaps(String s, List<List<Integer>> pairs) {
        int n = s.length();
        // char[][] arr = new char[n][];
        UF[] uFArr = new UF[n];
        for (int i = 0; i < n; i++)
        {
            uFArr[i] = new UF(s.charAt(i), i);
        }

        for (List<Integer> pair : pairs)
        {
            UF.union(uFArr[pair.get(0)], uFArr[pair.get(1)]);
        }
        StringBuffer answer = new StringBuffer();
        
        for (int i = 0; i < n; i++)
        {
            for (int j = 0; j < 26; j++)
            {
                if (uFArr[i].find().charP[j] != 0)
                {
                    uFArr[i].find().charP[j]--;
                    answer.append((char) ('a' + j));
                    break;
                }
            }
        }
        // 그냥 char순으로 정렬 
        return answer.toString();


    }
}