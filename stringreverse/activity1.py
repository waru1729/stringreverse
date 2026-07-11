class StringReverse:
    # Encapsulation: we make the string private
    def __init__(self, text):
        self.__text = text  # __ makes it private
    
    # Special function __str__ to print the object nicely
    def __str__(self):
        return f"Original: {self.__text}"
    
    # Method to reverse the string word by word
    def reverse_words(self):
        words = self.__text.split()  # split into words
        reversed_words = words[::-1] # reverse the list of words
        return " ".join(reversed_words) # join them back
    
    # Getter method to access private variable - good OOP practice
    def get_text(self):
        return self.__text
    
    # Setter method to change private variable
    def set_text(self, new_text):
        self.__text = new_text


# Testing the class
sentence = "basketball is my favourite sport"
obj = StringReverse(sentence)

print(obj)  # uses __str__
print("Reversed:", obj.reverse_words())

# Try another one
obj.set_text("Python is fun to learn")
print("\nNew sentence:", obj.get_text())
print("Reversed:", obj.reverse_words())