
class Solution:
    def findSubstring(self, s: str, words: list[str]) -> list[int]:

        word_len = len(words[0])
        total_words = len(words)

        word_count = {}

        for word in words:
            word_count[word] = word_count.get(word, 0) + 1

        result = []

        # Try different starting offsets
        for offset in range(word_len):

            left = offset
            right = offset
            temp_count = {}
            count = 0

            while right + word_len <= len(s):

                word = s[right:right + word_len]
                right += word_len

                if word not in word_count:
                    temp_count = {}
                    count = 0
                    left = right
                    continue

                temp_count[word] = temp_count.get(word, 0) + 1
                count += 1

                while temp_count[word] > word_count[word]:

                    left_word = s[left:left + word_len]
                    temp_count[left_word] -= 1
                    count -= 1
                    left += word_len

                if count == total_words:
                    result.append(left)

        return result
