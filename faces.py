# define the main function
def main():
    # prompt user for input
    user_input = input("Enter input: ")
    # call convert on the input
    user_input = convert(user_input)
    # print the result
    print(user_input)

# implement a function called convert
def convert(str_input):
    ans = str_input.replace(":)","🙂").replace(":(","🙁")
    return ans

# call the main function
main()
