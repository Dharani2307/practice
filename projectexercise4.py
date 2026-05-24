alpha=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']

def encrypt(text,shift):
    cipher_txt=""
    for position in text:
        if position in alpha:
            chara=alpha.index(position)
            new=(chara+shift)%26
            cipher_txt+=alpha[new]
        else:
            cipher_txt+=position
    print(f"Here is the decrypt message:{cipher_txt}")

def decrypt(text,shift):
    ciphr_txt=""
    for position in text:
        if position in alpha:
            chara=alpha.index(position)
            new=(chara-shift)%26
            ciphr_txt+=alpha[new]
        else:
            ciphr_txt+=position
    print(f"Here is the decrypt message:{ciphr_txt}")



end=False

while not end:
        
    select=input("select the thing need to do whether encrypt or decrypt:")
    message=input("Enter the message need to encrypt or decrypt:").lower()
    shift_position=int(input("Enter the number of position need to shift:"))
    if select=="encrypt":
        encrypt(message,shift_position)
    elif select =="decrypt":
        decrypt(message,shift_position)
    play=input("Do you need to continue yes or no:").lower()
    if play=='no':
        end=True
        print("Done")

