def fizzbuzz(n:int)-> None:
    for i in range(1, n+1):
        mot = ""
        if i % 3 == 0:
            mot = "Fizz"
        if i % 4 == 0:
            mot += "Buzz"
        print(i if mot == "" else mot)

fizzbuzz(12)

print('----------')

def fizzbuzzBis(n:int)-> str:
    mot = ""
    for i in range(1, n+1):
        ligne_vide = True
        if i % 3 == 0:
            mot += "Fizz"
            ligne_vide = False
        if i % 4 == 0:
            mot += "Buzz"
            ligne_vide = False
        if(ligne_vide):
            mot += str(i)
        mot += "\n"

        
    return(mot)

print(fizzbuzzBis(13))