class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        result = []
        current_combination = []

        def backtrack(start_index, remaining_target):

            # DRY RUN: Initial call
            # backtrack(0, 7)
            # current_combination = []
            # remaining_target = 7

            # BASE CASE 1: Target complete
            if remaining_target == 0:

                # DRY RUN:
                # Example: current_combination = [2, 2, 3]
                # remaining_target = 0
                # Valid combination mil gaya!

                result.append(current_combination.copy())

                # result = [[2, 2, 3]]
                # Copy isliye use kiya because original list
                # aage pop() hone par change hogi.

                return

            # BASE CASE 2: Target cross ho gaya
            if remaining_target < 0:

                # DRY RUN:
                # Example: current_combination = [2, 2, 6]
                # remaining_target = -3
                # Target negative ho gaya, is path ko stop karo.

                return

            # Current index se last index tak loop chalega
            for i in range(start_index, len(nums)):

                # PICK:
                # DRY RUN:
                # nums = [2, 3, 6, 7]
                # i = 0
                # nums[i] = 2

                current_combination.append(nums[i])

                # Ab current_combination = [2]

                # EXPLORE:
                # Same index i pass kar rahe hain
                # because same number reuse kar sakte hain.
                #
                # DRY RUN:
                # backtrack(0, 7 - 2)
                # backtrack(0, 5)

                backtrack(i, remaining_target - nums[i])

                # IMPORTANT:
                # Recursive function return hone ke baad
                # execution yahin se continue hota hai.

                # UNDO:
                current_combination.pop()

                # DRY RUN:
                # Before pop: [2, 2, 3]
                # After pop:  [2, 2]
                #
                # Selected number remove kar diya.
                # Ab next candidate try kar sakte hain.

        # FIRST FUNCTION CALL
        # backtrack(0, 7)
        backtrack(0, target)

        # FINAL RESULT:
        # [[2, 2, 3], [7]]
        return result


            

