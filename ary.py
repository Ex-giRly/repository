decimal = float(input("Enter a decimal fraction like Alba jk(e.g. 0.67(get it like the meme)): "))

if decimal >= 1 or decimal <= 0:
    print("Please enter a number  between 0 and 1.IF u dont ur uglyyyy")
else:
    binary = "0."
    count = 0
    precision = 10   

    while decimal > 0 and count < precision:
        decimal *= 2
        bit = int(decimal)
        binary += str(bit)
        decimal -= bit
        count += 1

    print("Binary fraction:", binary)