sentence = input("Write the sentence  that you want to count the number of words: ")

choice = input("If you want to know the number of words hit 1, if number of letters hit 2: ")

if choice == "2":
    print(len(sentence))
elif choice == "1":
    print(len(sentence.split()))