class Solution {
    public int minimumBuckets(String hamsters) {
        
        int n = hamsters.length();


        for (int i = 0; i < n; i++)
        {
            
        }
        
        int[] fitstLeft = new int[n];
        int[] fitstRight = new int[n];
        int left = 0;
        int right = 0;
        int i = 0;
        while (i < n)
        {
            if (hamsters.charAt(i) == 'H')
            {
                if (
                    i != 0 &&
                    hamsters.charAt(i - 1) == '.'
                    )
                    {
                        fitstLeft[i - 1] = 1;
                        left = 1;
                    }
                break;
            }
            i++;
        }
        
        for (; i < n; i++)
        {

            if (hamsters.charAt(i) == 'H')
            {
                if ( left != -1 )
                {
                    if (
                        i == 0 || fitstLeft[i - 1] == 0
                    )
                    {
                        if (
                            i + 1 != n &&
                            hamsters.charAt(i + 1) != 'H'
                        )
                        {
                            fitstLeft[i + 1] = 1;
                            left += 1;
                        }
                        else if (
                            i != 0 && 
                            hamsters.charAt(i - 1) == '.'
                        )
                        {
                            left += 1;
                        }
                        else {
                            // 왼쪽이 찬적 없고 
                            left = -1;
                        }
                    }


                }
                
                if (
                    right != -1 &&
                    (i == 0 || fitstRight[i - 1] == 0)
                )
                {
                    if (
                        i + 1 != n && right != -1 &&
                        hamsters.charAt(i + 1) != 'H'
                    )
                    {
                        fitstRight[i + 1] = 1;
                        right += 1;
                    }
                    else if (
                        i != 0 && 
                        hamsters.charAt(i - 1) == '.'
                    )
                    {
                        right += 1;
                    }
                    else {
                        // 왼쪽이 찬적 없고 
                        right = -1;
                    }
                }
                
            }

        }
        // System.out.println(Arrays.toString(fitstLeft));
        // System.out.println(Arrays.toString(fitstRight));
        return Math.min(left, right);
        
    }
}