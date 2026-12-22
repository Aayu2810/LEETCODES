impl Solution {
    pub fn min_deletion(s: String, k: i32) -> i32 {
        let mut cnt = [0; 26];
        for c in s.bytes() {
            cnt[(c - b'a') as usize] += 1;
        }
        cnt.sort_unstable();
        cnt[..cnt.len() - k as usize].iter().sum()
    }
}