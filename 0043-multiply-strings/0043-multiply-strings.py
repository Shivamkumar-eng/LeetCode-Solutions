class Solution:

  def multiply(self, num1: str, num2: str) -> str:
    # Edge case: anything multiplied by "0" is "0"
    if num1 == '0' or num2 == '0':
      return '0'

    n1, n2 = len(num1), len(num2)
    # The maximum possible length of the product is len(num1) + len(num2)
    res = [0] * (n1 + n2)

    # Reverse-iterate through both strings (right to left)
    for i in range(n1 - 1, -1, -1):
      digit1 = ord(num1[i]) - 48
      for j in range(n2 - 1, -1, -1):
        digit2 = ord(num2[j]) - 48

        # Multiply digits and add any existing value at the current position
        product = digit1 * digit2
        pos_low = i + j + 1
        pos_high = i + j

        total = product + res[pos_low]

        # Update current digit and add carry to the left position
        res[pos_low] = total % 10
        res[pos_high] += total // 10

    # Convert the array of digits back to a string, skipping any leading zero
    start_idx = 0
    while start_idx < len(res) and res[start_idx] == 0:
      start_idx += 1

    # Map integers back to characters using chr(d + 48)
    return ''.join(chr(d + 48) for d in res[start_idx:])
