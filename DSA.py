def max_sum_subarray(arr,k):
    max_sum = 0
    current_sum = 0
    start = 0
    
    for end in range(len(arr)):
        current_sum += arr[end]
        
        if end - start + 1 > k:
            current_sum -= arr[start]
            start += 1
        
        max_sum = max(max_sum, current_sum)
    
    return max_sum

    def longest_substring_without_repeating_characters(s):
        char_index_map = {}
        max_length = 0
        start = 0
        
        for end in range(len(s)):
            if s[end] in char_index_map and char_index_map[s[end]] >= start:
                start = char_index_map[s[end]] + 1
            
            char_index_map[s[end]] = end
            max_length = max(max_length, end - start + 1)
        
        return max_length

 def longest_substring_with_atmost_k_distinct_characters(s, k):
        char_count = {}
        max_length = 0
        start = 0
        
        for end in range(len(s)):
            char_count[s[end]] = char_count.get(s[end], 0) + 1
            
            while len(char_count) > k:
                char_count[s[start]] -= 1
                if char_count[s[start]] == 0:
                    del char_count[s[start]]
                start += 1
            
            max_length = max(max_length, end - start + 1)
        
        return max_length   

 def fruits_into_baskets(fruits):
        fruit_count = {}
        max_length = 0
        start = 0
        
        for end in range(len(fruits)):
            fruit_count[fruits[end]] = fruit_count.get(fruits[end], 0) + 1
            
            while len(fruit_count) > 2:
                fruit_count[fruits[start]] -= 1
                if fruit_count[fruits[start]] == 0:
                    del fruit_count[fruits[start]]
                start += 1
            
            max_length = max(max_length, end - start + 1)
        
        return max_length       

def minimum_window_substring(s, t):
        char_count = {}
        for char in t:
            char_count[char] = char_count.get(char, 0) + 1
        
        required = len(char_count)
        formed = 0
        window_counts = {}
        left, right = 0, 0
        min_length = float('inf')
        min_window = ""
        
        while right < len(s):
            char = s[right]
            window_counts[char] = window_counts.get(char, 0) + 1
            
            if char in char_count and window_counts[char] == char_count[char]:
                formed += 1
            
            while left <= right and formed == required:
                char = s[left]
                
                if right - left + 1 < min_length:
                    min_length = right - left + 1
                    min_window = s[left:right+1]
                
                window_counts[char] -= 1
                if char in char_count and window_counts[char] < char_count[char]:
                    formed -= 1
                
                left += 1
            
            right += 1
        
        return min_window


