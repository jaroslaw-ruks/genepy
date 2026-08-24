def is_anagram(left, right):
    left_letters = sorted(left)
    right_letters = sorted(right)
    if left_letters == right_letters:
        return True
    else:
        return False