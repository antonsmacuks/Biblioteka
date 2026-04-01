import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Klase12!",
    database="biblioteka"
)

class Gramata:
    nosaukums = None
    autors = None
    izdosanasGads = None
    pieejamiba = None

    def printData(self):
        if self.pieejamiba == 1:
            p = "pieejama"
        else:
            p = "nav pieejama"
        print("Nosaukums - ",self.nosaukums, ", autors -", self.autors,"izdosanas gads -",self.izdosanasGads,p)
class Bilioteka:
    gramatasSaraksts = []

    def set_gramata(self, gramatasSaraksts):

        gr = {}
        gr['nosaukums'] = gramatasSaraksts.nosaukums
        gr['autors'] = gramatasSaraksts.autors
        gr['izdosanasGads'] = gramatasSaraksts.izdosanasGads
        gr['pieejamiba'] = gramatasSaraksts.pieejamiba

        self.gramatasSaraksts.append(gr)
        print(self.gramatasSaraksts)


    def del_gramata(self):
        #print(autors)
        autors = input("Ievadi gramatas autoru:")
        # print(self.gramatasSaraksts)
        for sar, g in enumerate(self.gramatasSaraksts):
            # print(g)
            if g['autors'] == autors:
                del self.gramatasSaraksts[sar]
                # self.gramatasSaraksts.remove(sar)
            # print(sar)
    def paradit_gramatas(self):
        for sar, g in enumerate(self.gramatasSaraksts):
            if g['pieejamiba'] == 1:
                p = "Pieejama"
            else:
                p = "Nav pieejama"
            print("Gramata:",g['nosaukums'])
            print("Autors:", g['autors'])
            print("Izdosanas gads:", g['izdosanasGads'])
            print("Statuss:", p)
    def status(self):
        nos = input("Ievadi gramatas nosaukumu:")
        pie = input("Ievadi gramatas pieejamibas statusu (True/False):")
        if pie == "False":
            p = 0
        elif pie == "True":
            p = 1
        for sar, g in enumerate(self.gramatasSaraksts):
            if g['nosaukums'] == nos:
                g['pieejamiba'] = p
gramata1 = Gramata()
gramata1.nosaukums = "Dienasgramata"
gramata1.autors = "Anna Liepina"
gramata1.izdosanasGads = 2025
gramata1.pieejamiba = 1

# gramata1.printData()

biblioteka1 = Bilioteka()
biblioteka1.set_gramata(gramata1)

# print(biblioteka1.gramatasSaraksts)

#biblioteka1.del_gramata(gramata1.autors)

#print(biblioteka1.gramatasSaraksts)

# biblioteka1.paradit_gramatas()
# biblioteka1.status()
# biblioteka1.paradit_gramatas()
command   = 0
while command !=6:
    print("1. Paradit gramatas informaciju")
    print("2. Mainit gramatas pieejamibu")
    print("3. Dzest gramatu")
    print("4. Paradit visu gramatas sarakstu")
    print("5. Pievinot datu bazei")
    print("6. Iziet no programmas")
    command = int(input("Izvelies darbibu"))

    match command:
        case 1:
            print("Starting...")
        case 2:
            biblioteka1.status()
        case 3:
            biblioteka1.del_gramata()
        case 4:
            biblioteka1.paradit_gramatas()
        case 5:
            cursor = db.cursor()

            sql = "INSERT INTO gramata (nosaukums, autors, izdosanasGads, pieejamiba) VALUES (%s, %s, %s, %s)"
            values = (gramata1.nosaukums, gramata1.autors, gramata1.izdosanasGads, 1)

            cursor.execute(sql,values)
            db.commit()
            cursor.close()
            db.close()

print("Darbiba ir pabeigta")