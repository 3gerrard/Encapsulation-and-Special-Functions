def reverse_words(sentence):
  """
  Reverses the order of words in a given sentence.

  Args:
    sentence: The input string containing words.

  Returns:
    A string with the words reversed in order.
  """
  words = sentence.split()  # Split the sentence into a list of words
  reversed_words = words[::-1]  # Reverse the order of words in the list
  reversed_sentence = ' '.join(reversed_words)  # Join the reversed words back into a string
  return reversed_sentence

# Get input from the user
user_input = input("Enter a sentence: ")

# Reverse the words and print the result
result = reverse_words(user_input)
print("Reversed sentence:", result)