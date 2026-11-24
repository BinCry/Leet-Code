class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        """
        LeetCode 22: Generate Parentheses (Medium)

        Backtrack through only valid prefixes: an opening parenthesis is
        available until n have been used, and a closing parenthesis is valid
        only when it cannot outnumber openings.

        Complexity:
        - Time: O(C_n * n), where C_n is the nth Catalan number
        - Extra space: O(n), excluding the output
        """
        combinations: list[str] = []

        def backtrack(current: list[str], opened: int, closed: int) -> None:
            if len(current) == 2 * n:
                combinations.append("".join(current))
                return

            if opened < n:
                current.append("(")
                backtrack(current, opened + 1, closed)
                current.pop()

            if closed < opened:
                current.append(")")
                backtrack(current, opened, closed + 1)
                current.pop()

        backtrack([], 0, 0)
        return combinations


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (1, ["()"]),
        (2, ["(())", "()()"]),
        (3, ["((()))", "(()())", "(())()", "()(())", "()()()"]),
    ]

    for index, (n, expected) in enumerate(test_cases, start=1):
        result = solution.generateParenthesis(n)
        assert result == expected, (
            f"Test {index} failed: expected {expected}, got {result}"
        )
        print(f"Test {index:02d}: PASSED")

    print("All tests passed successfully!")
