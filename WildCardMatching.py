class Solution:
    def isMatch(self, s: str, p: str) -> bool:

        m, n = len(s), len(p)

        # dp[i][j] indicates whether the first i characters
        # of s match the first j characters of p
        dp = [[False] * (n + 1) for _ in range(m + 1)]

        # Empty string matches an empty pattern
        dp[0][0] = True

        # An empty string can only match a pattern
        # consisting entirely of stars
        for j in range(1, n + 1):
            if p[j - 1] == "*":
                dp[0][j] = dp[0][j - 1]

        # Process every string and pattern prefix
        for i in range(1, m + 1):
            for j in range(1, n + 1):

                # Exact character match or wildcard '?'
                if (
                    s[i - 1] == p[j - 1]
                    or p[j - 1] == "?"
                ):
                    dp[i][j] = dp[i - 1][j - 1]

                # Wildcard '*' has two possibilities
                elif p[j - 1] == "*":

                    # dp[i][j - 1]: match zero characters
                    # dp[i - 1][j]: match one more character
                    dp[i][j] = (
                        dp[i][j - 1] or dp[i - 1][j]
                    )

                # Characters do not match
                else:
                    dp[i][j] = False

        # Check whether the entire string matches
        # the entire pattern
        return dp[m][n]


# Time Complexity: O(m * n)
# m is the length of the input string.
# n is the length of the pattern.
# We process every cell of the DP matrix once.
# Each cell requires O(1) computation.
# Overall: O(m * n).

# Auxiliary Space Complexity: O(m * n)
# The DP matrix contains (m + 1) * (n + 1) cells.
# Overall: O(m * n).