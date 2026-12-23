long long appealSum(char* s) {
    int last[26];
    for (int i = 0; i < 26; i++) {
        last[i] = -1;
    }
    int n = strlen(s);
    long long ans = 0;
    for (int i = 0; i < n; i++) {
        int c = s[i] - 'a';
        ans += (long long)(i - last[c]) * (n - i);
        last[c] = i;
    }
    return ans;
}