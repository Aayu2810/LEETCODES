func minDeletion(s string, k int) int {
	cnt := make([]int, 26)
	for _, c := range s {
		cnt[c-'a']++
	}
	sort.Ints(cnt)
	sum := 0
	for i := 0; i < 26-k; i++ {
		sum += cnt[i]
	}
	return sum
}