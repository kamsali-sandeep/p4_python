alphabets =['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']



def encryption(plain_text,shiift_key):
    cipher_text = ""
    for i in plain_text:
        if i in alphabets:
            position = alphabets.index(i)
        # print(position)
            new_postion1 = (position + shiift_key) % 26
            cipher_text +=alphabets[new_postion1]
        else:
            cipher_text +=i
    print(f"Here's is the text after encryption {cipher_text}")


def decryption(cipher_text,shiift_key ):
    plain_text =""
    for j in cipher_text:
        if j in alphabets:
            position = alphabets.index(j)
            new_position = (position -shiift_key) % 26
            plain_text +=alphabets[new_position]
        else:
            plain_text+=j
    print(f"Here is text before decryption:{plain_text}")

wanna_end = False

while not wanna_end:

    what_to_do = input('Type "encrypt" for encryption, Type "decrypt for decryption : \n')
    text = input("Enter your message : \n")
    shift =int(input("Enter key : \n"))
    if what_to_do =="encrypt":
        encryption(plain_text=text,shiift_key=shift)
    elif what_to_do == "decrypt":
        decryption(cipher_text=text,shiift_key=shift)
    play_again = input("Type 'yes' to continue, type no to exit !!!\n").lower()
    if play_again == "no":
        print("Have a nice Day!BYe")
    
