import random
print("="*35)
print("        WELCOME TO HANGMAN!")
print("="*35)
print("\n[Guess the hidden word by entering one letter at a time.")
print("You have a maximum of 6 incorrect attempts before the game is over.")
print("Only alphabets are allowed. Numbers and symbols are not allowed!")
print("Please enter only one letter at a time.]")
print("\n        GOOD LUCK!\n")
print("\nLet's begin the game!\n")

while True:
   words = ["python", "java", "javascript", "hangman", "programming", "computer", "algorithm"]
   secret_word = random.choice(words)
   guessed_letters = []
   attempts = 0
   hangman_stages = [
      """
         _______
         |/      
         |       
         |       
         |       
         |       
      __|__
      """,
      """
         _______
         |/      |
         |       O
         |       
         |       
         |       
      __|__
      """,
      """
         _______
         |/      |
         |       O
         |       |
         |       |
         |       
      __|__
      """,
      """
         _______
         |/      |
         |       O
         |      /|
         |       |
         |       
      __|__
      """,
      """
         _______
         |/      |
         |       O
         |      /|\\
         |       |
         |       
      __|__
      """,
      """
         _______
         |/      |
         |       O
         |      /|\\
         |       |
         |      / 
      """,
      """
         _______
         |/      |
         |       O
         |      /|\\
         |       |
         |      / \\
      __|__
      """
   ]
   display_word = "_" * len(secret_word)
   print("Secret word:", display_word)

   while display_word != secret_word and attempts < 6:
      guess = input("Guess a letter: ").lower()
      if not guess:
            print("You didn't enter anything! Please enter a letter.")
            continue
      if not guess.isalpha():
         print("Numbers and symbols are not allowed! Enter a letter only.")
         continue
      
      if len(guess) != 1:
         print("Please enter only one letter!")
         continue
      
      if guess in guessed_letters:
         print("You already guessed that letter!")
         continue

      guessed_letters.append(guess)
      print("Guessed letters:", ", ".join(guessed_letters))

      if guess in secret_word:
         print("Correct guess!")
      else:
         print("Wrong guess!")
         attempts += 1
         print("Incorrect attempts:", attempts)
         print(hangman_stages[min(attempts, len(hangman_stages) - 1)])


      display_word = ""

      for letter in secret_word:
         if letter in guessed_letters:
            display_word += letter
         else:
            display_word += "_"

      print("Updated word:", display_word)
   if display_word == secret_word:
      print("\n🎉CONGRATULATIONS! YOU WON!🎉")
      print("The secret word was:", secret_word)
   else:
      print("\n💀GAME OVER!💀")
      print("The secret word was:", secret_word)
      print("Better luck next time!")
   play_again = input("Do you want to play again? (yes/no): ").lower()
   if play_again != "yes":
      print("Thank you for playing Hangman! Goodbye!")
      break
