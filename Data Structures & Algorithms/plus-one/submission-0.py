class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        num_string = ""
        for i in range(len(digits)):
            num_string += str(digits[i])
        num = int("".join(num_string)) + 1
        final_list = [int(num) for num in str(num)]
        return final_list