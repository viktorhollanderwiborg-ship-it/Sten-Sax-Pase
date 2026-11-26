
import random
val=["sten", "sax", "påse"] # Här importerar jag random för att kunna slumpa datorns val. Jag skapar även en lista med möjliga val och två variabler för att hålla koll på poäng.
Spelarens_Poäng = 0
Datorns_Poäng = 0

print ("Nu ska vi spela Sten, Sax eller Påse!") #Här skriver jag ut spelets introduktion och frågar användaren vad den heter.
print ("Jag är en robot")
print ()
Spelar_namn = input("Vad ska jag kalla dig --> ")
while True: #Denna while-loop ser till att användaren anger ett giltigt heltal. Om inmatningen inte kan omvandlas till ett heltal hanteras felet med except och frågan ställs igen. 

    try:
        Antal_omgångar = int(input ("Hur många antal omgångar ska vi spela? -->"))
        if Antal_omgångar <= 0:
            print ("Okej då kör vi inte")
            continue
        break
    except ValueError:
        print("Ogiltig inmatning")
        continue

print ()

for i in range(Antal_omgångar): #Denna for-loop upprepas för varje spelomgång och skriver ut vilken omgång det är samt frågar användaren efter sitt val.
    print ("spelomgång" , i+1)
    print ("-------------------------")
    Användarens_val = (input("Välj Sten, Sax eller Påse -->")).strip().lower() 

    while (Användarens_val) not in val:
        print ("Ogiltig inmatning")
        (Användarens_val) = (input("Välj Sten, Sax eller Påse -->")).strip().lower()

    datorns_val=random.choice(val) #Här använder jag random.choice för att slumpmässigt välja ett av alternativen i listan val.
    print ()
    print ("Roboten spelar:",datorns_val)
    print (Spelar_namn,"spelar:",Användarens_val)
    print ()

    if (datorns_val) == (Användarens_val): #Här jämför jag datorns och användarens val för att avgöra vem som vinner och vem som får poäng.
        print ("Det blev oavgjort")
    elif (datorns_val) == "sten" and (Användarens_val) == "sax":
        print ("Du förlorade :(")
        (Datorns_Poäng)= (Datorns_Poäng)+1
    elif (datorns_val) == "sax" and (Användarens_val) == "påse":
        print ("Du förlorade")
        (Datorns_Poäng)= (Datorns_Poäng)+1
    elif (datorns_val) == "påse" and (Användarens_val) == "sten":
        print ("Du förlorade")
        (Datorns_Poäng)= (Datorns_Poäng)+1
    else:
        print ("Du vann!")
        (Spelarens_Poäng) = (Spelarens_Poäng) +1 
    print ()
    
    print (Spelar_namn,Spelarens_Poäng) #Här skriver jag ut båda spelarnas aktuella poäng efter varje spelomgång.
    print ("Roboten",Datorns_Poäng)
    print ()

if i == (Antal_omgångar-1): #Här jämför jag spelarnas slutpoäng efter alla spelomgångar för att avgöra vem som vunnit spelet.
    if Spelarens_Poäng > Datorns_Poäng: 
        print ("Du är vinnaren!")
        print ()
    elif Datorns_Poäng == Spelarens_Poäng:
        print ("Det blev oavgjort")
        print ()
    else:
        print ("Roboten vann")
