'''
44 Wildcard Matching
https://leetcode.com/problems/wildcard-matching/description/

Solution:
1. Recursion w/ memoization:
We use recursion with memoization to check wildcard match. It tries all possible paths for * (match 0 or more characters). It saves overlapping results in a 2D matrix to avoid recomputation.
https://youtu.be/kgKcuTIv6wk?t=315
https://youtu.be/ZmlQ3vgAOMo?t=898 (most important step (expand or collapse *), 14:58-26:00)
Time: O(MN), Space: O(MN)

2. DP (bottom-up):
We use a 2D DP table to check if pattern p matches string s using wildcard rules - * can match zero or more characters, and ? can match any single character. We fill the table by checking all combinations of s and p, and return if the last cell is true.
https://youtu.be/kgKcuTIv6wk?t=471 (dry run 1)
https://youtu.be/kgKcuTIv6wk?t=1444 (dry run 2)
Time: O(MN), Space: O(MN)

3. Greedy: (this is mostly coding intensive, no difference in logic)
Define 4 pointers
• sp (String Pointer): Tracks the current index being evaluated in the input string s.
• pp (Pattern Pointer): Tracks the current index being evaluated in the wildcard pattern p.
• pStar (Pattern Star Index): Records the index of the most recently encountered * in p. It is initialized to -1 to indicate that no * has been seen yet.
• sStar (String Star Index): Records the index in s that corresponds to the start of the substring currently being matched by the * at pStar.

At first, we initialize two pointers sp and pp to the beginning of the string and the pattern respectively. We also initialize two variables sstar=-1 and pstar=-1.

We then loop through the string until we reach the end or find a character in the pattern that doesn't match the corresponding character in the string. While looping through the string, we have 4 possibilities:

a) Characters match case:
If the current characters match, we simply advance to the next character in both the pattern and the string by incrementing sp and pp by 1.

Or, even if the pattern has a '?', we can match '?' with any character in the string. Thereafter, we follow the same process of incrmenting sp and pp by 1.

b) * expands to empty char case:
If the pattern has a '*' character, then we mark the current position in the pattern and the string as a proper match by setting pstar to the current pp (pointing to '*') in the pattern and sstar to the current sp. sstar marks the start of the substring currently being matched by the * pointed to by pstar. Then, we incrment pp by 1.

Eg. Assume s = ac, p = a*c, sp = 1, pp = 1
Then, p[pp] is *.
Hence, pstar = 1, sstar = 1
pp = pp + 1 -> pp = 2 (which points to 'c' in p)

Thus, sp = 1, pp = 2. This means we are trying to match string "ac"
with the pattern "a*c" by letting * as empty character.


c) Characters mismatch case:
If there is no match beween the current char of string and pattern (s[sp] != p[pp]) AND we haven't encountered a * before (i.e., pstar is still -1), then it means we cannot fallback on a previously encountered * to match s[sp]. Hence, it is not possible for the pattern to match the string and we return False.

d) * expands to multiple characters case:
This is the Fallback step and the most confusing step. If there was no match beween the current char of string and pattern (s[sp] != p[pp]) AND the pattern p[pp] is not a '*' character, then we understand we need to go through a different route. Hence, we fallback/backtrack to the previously encountered '*' character position (pstar) and try to establish a different match by setting pp to pstar + 1, sstar to sstar + 1, and sp to sstar.

Once we have looped over the string, we consume any remaining '*' characters in the pattern, and if we have reached the end of both the pattern and the string, the pattern matches the string.

Time: O(MN), Space: O(1)

Note: The true worst-case time complexity of this specific greedy implementation is actually slightly tighter at O(M log N) (ref. Carl Barton's paper https://arxiv.org/pdf/1407.0950) and the average case is O(M + N). However, writing O(MN) is completely fine and expected in most coding interviews.

https://youtu.be/kgKcuTIv6wk?t=2736 (dry run 1)
https://youtu.be/kgKcuTIv6wk?t=3082 (most confusing step of dry run 1, expansion of *)
https://youtu.be/kgKcuTIv6wk?t=3293 (dry run 2)
https://youtu.be/kgKcuTIv6wk?t=3369 (most confusing step of dry run 2, expansion of *)
'''
from pprint import pprint

def isMatchWC(s: str, p: str) -> bool:
        def recurse(i: int, j: int, depth) -> bool:
            if i == m and j == n:
                return True
            if j == n:
                return False
            if i == m:
                for k in range(j, n):
                    if p[k] != '*':
                        return False
                return True
            if memo[i][j] is not None:
                return memo[i][j]

            result = False
            # Uncomment the print statements for debugging
            # 'depth' used only for checking recursion depth
            # print(f"\ndepth = {depth}")
            # print(f"i = {i}, s[0:i] = {s[0:i+1]}")
            # print(f"j = {j}, p[0:j] = {p[0:j+1]}")
            if s[i] == p[j] or p[j] == '?':
                result = recurse(i + 1, j + 1, depth + 1)
            elif p[j] == '*':
                case_1 = recurse(i + 1, j, depth + 1) # expand * by 1 char
                case_0 = recurse(i, j + 1, depth + 1) # collapse *
                result = case_0 or case_1


            memo[i][j] = result
            return result

        m, n = len(s), len(p)
        memo = [[None for _ in range(n)] for _ in range(m)]
        return recurse(0, 0, 0)


def isMatchWC_dp(s: str, p: str) -> bool:
    N = len(s)
    M = len(p)
    if s == p:
        return True

    # Create DP matrix with an extra row and col
    # extra row and col since we add an empty char "-"
    # to the front of pattrn and string
    dp = [ [False]*(N+1) for _ in range(M+1)]

    # Match '-' with '-'
    dp[0][0] = True

    # 1st row: Match '-' with anything else not '-'
    for j in range(1, N):
        dp[0][j] = False

    # 1st column: If pattern contains *, use dp value from up
    # If pattern contains char or ?, set False
    for i in range(1, M+1):
        pchar = p[i-1]
        if pchar == '*':
            dp[i][0] = dp[i-1][0]
        else:
            dp[i][0] = False

    # For all the remaining rows and columns
    for i in range(1, M+1):
        for j in range(1, N+1):

            # current pattern char and string char
            pchar, schar = p[i-1], s[j-1]
            if pchar == '*':
                # If pchar == *, then dp[i][j] = dp[top] or dp[left]
                dp[i][j] = dp[i-1][j] or dp[i][j-1]
            else:
                if pchar == schar or pchar == '?':
                    # If phar == schar, then dp[i][j] = dp[diagonal]
                    dp[i][j] = dp[i-1][j-1]
                else:
                    # If pchar != schar, then dp[i][j] = False
                    dp[i][j] = False

    return dp

def isMatchWC_greedy(s: str, p: str) -> bool:
    '''
        Time: O(M*N), Space: O(1)
        It is M times N because of the fallback step.
        The fallback step makes us traverse the pattern (of len N)
        all over again.

    '''
    if s == p:
        return True

    if not p:
        return False

    M = len(s)
    N = len(p)

    sp, pp = 0, 0
    sstar, pstar = -1, -1

    while sp < M:
        if (pp < N) and (s[sp] == p[pp] or p[pp] == '?'):
            sp += 1
            pp += 1
        elif (pp < N) and p[pp] == "*":
            sstar = sp
            pstar = pp
            # case 0: since * expands to nothing, we increment pp by 1 to
            # point to the character after *
            pp += 1
        elif pstar == -1:
            # hit this case when characters do not match
            # and we do not have * prior to pp to fallback upon
            return False
        else: # case 1: * expands to as many characters as possible
            # in string s from sstar before we encounter a match
            # between the char in p after the * and a char in s.
            # case 1: expand * to s[sstar] (meaning try to match
            # p[pstar] to s[sstar]) and increment sstar to
            # the next char in s

            # bring back (fallback) sp and pp to sstar and pstar
            sp = sstar
            pp = pstar

            # Increment pp and sp.
            pp += 1
            sp += 1

            # advance sstar to the current sp
            sstar = sp

    # If we have gone past the end of s, then we have no chars left in s to
    # match (meaning, we just have "" to match). But p might have some trailing
    # chars
    while pp < N:
        # if trailing char is a *, we collapse * (case 0) so that it can match
        # ""
        # if trailing char is not a *, we cannot match that to the """ and quit
        if p[pp] != "*":
            return False
        pp += 1
    return True

def run_tests():
    tests = [("adceb", "*a*b",
                [[True, False, False, False, False, False],
                [True, True, True, True, True, True],
                [False, True, False, False, False, False],
                [False, True, True, True, True, True],
                [False, False, False, False, False, True]],
                ),
                ("acdcb", "a*c?b",
                [[True, False, False, False, False, False],
                [False, True, False, False, False, False],
                [False, True, True, True, True, True],
                [False, False, True, False, True, False],
                [False, False, False, True, False, True],
                [False, False, False, False, False, False]],
                ),
                ("aa", "a",
                [[True, False, False],
                [False, True, False]],
                ),
                ("aa", "*",
                [[True, False, False],
                [True, True, True]],
                ),
                ("cb", "?a",
                [[True, False, False],
                [False, True, False],
                [False, False, False]],
                ),
    ]
    for test in tests:
        s, p, ans = test[0], test[1], test[2]
        print(f"\n ------- Test Case --------- ")
        print(f"string = {s}")
        print(f"pattern = {p}")
        for method in ['recursion', 'dp', 'greedy']:
            if method == 'recursion':
                result = isMatchWC(s,p)
                print(f"\nMethod {method}: match = {result}")
                passed = (ans[-1][-1] == result)
            elif method == 'dp':
                result = isMatchWC_dp(s,p)
                print(f"\nMethod {method}: match = {result[-1][-1]}")
                print(f"DP:")
                pprint(result)
                passed = (ans == result)
            elif method == 'greedy':
                result = isMatchWC_greedy(s,p)
                print(f"\nMethod {method}: Wildcard match = {result}")
                passed = (ans[-1][-1] == result)

            assert passed == True, f"Test case failed"
            print(f"Pass: {passed}")

    print(f"\nDONE")

run_tests()