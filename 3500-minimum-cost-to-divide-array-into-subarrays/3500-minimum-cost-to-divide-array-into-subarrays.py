class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        s = [0] * (n + 1)
        c = [0] * (n + 1)
        for i in range(n):
            s[i + 1] = s[i] + nums[i]
            c[i + 1] = c[i] + cost[i]

        f = [0] * (n + 1)
        q = [0] * (n + 1)
        head = 0
        tail = 1

        for i in range(1, n + 1):
            slope = s[i] + k
            while tail - head >= 2:
                a, b = q[head], q[head + 1]
                if f[b] - f[a] <= slope * (c[b] - c[a]):
                    head += 1
                else:
                    break

            j = q[head]
            f[i] = f[j] + s[i] * (c[i] - c[j]) + k * (c[n] - c[j])

            while tail - head >= 2:
                a, b = q[tail - 2], q[tail - 1]
                if (f[b] - f[a]) * (c[i] - c[b]) >= (f[i] - f[b]) * (
                    c[b] - c[a]
                ):
                    tail -= 1
                else:
                    break
            q[tail] = i
            tail += 1

        return f[n]