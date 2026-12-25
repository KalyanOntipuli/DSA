class Solution {
    public boolean isPalindrome(String s) {
        int l = 0;
        int r = s.length() - 1;

        while (l < r) {

            char l_chr = s.charAt(l);
            char r_chr = s.charAt(r);

            while (l < r && !Character.isLetterOrDigit(l_chr)) {
                l++;
                l_chr = s.charAt(l);
            }

            while (l < r && !Character.isLetterOrDigit(r_chr)) {
                r--;
                r_chr = s.charAt(r);
            }

            l_chr = Character.toLowerCase(l_chr);
            r_chr = Character.toLowerCase(r_chr);

            if (l_chr != r_chr) {
                return false;
            }

            l++;
            r--;
        }

        return true;
    }
}