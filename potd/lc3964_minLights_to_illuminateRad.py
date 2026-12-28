class Solution:
    def minLights(self, lights: list[int]) -> int:
        
        n = len(lights)
        diff = [0] * (n + 1)

        # 1. Record coverage boundaries without building a visible array
        for i, power in enumerate(lights):
            if power:
                start = i - power if i > power else 0
                end = i + power if i + power < n else n - 1
                diff[start] += 1
                diff[end + 1] -= 1

        # 2. Single-pass greedy scan without inner while-loops or slicing
        count = 0
        active = 0
        covered_until = -1

        for i in range(n):
            active += diff[i]
            if active > 0 or i <= covered_until:
                continue

            # Greedily place a light of radius 1 at i + 1 (clamped to n - 1)
            # This covers i, i + 1, and i + 2 in O(1) time
            place = i + 1 if i + 1 < n else n - 1
            covered_until = place + 1
            count += 1

        return count


        # n = len(lights)
        # visible = [0] * n
        # diff = [0] * (n + 1)
        # rem = set()

        # #Mark all initialvisible pos's O(n)
        # for i in range(n):
        #     if lights[i] != 0:
        #         start = max(0, i - lights[i])
        #         end = min(n - 1, i + lights[i])
        #         diff[start] += 1
        #         diff[end + 1] -= 1
        #     else:
        #         rem.add(i)

        # curr = 0
        # for i in range(n):
        #     curr += diff[i]
        #     if curr > 0:
        #         visible[i] = 1

        # # Scanning Road
        # count = 0
        # for i in range(n):
        #     if visible[i] == 0:
        #         j = i
        #         max_index = -1
        #         while j < n:
        #             # Check if a light of power 1 placed at j can reach i
        #             if max(0, j - 1) <= i <= min(n - 1, j + 1):
        #                 max_index = max(max_index, j)
        #             else:
        #                 break
        #             j += 1

        #         if max_index != -1:
        #             start = max(0, max_index - 1)
        #             end = min(n - 1, max_index + 1) + 1
        #             visible[start:end] = [1] * (end - start)
        #             rem.discard(max_index)
        #             count += 1

        # return count