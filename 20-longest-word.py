def longest_word(text):
	max_index=0
	max_leng=0
	for index, word  in enumerate(text.split()):
		if len(word) > max_leng:
			max_index = index
			max_leng = len(word)
	return text.split()[max_index]